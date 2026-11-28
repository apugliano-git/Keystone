"""Disposable loopback demo using the real Cypher and Ratchet JARs."""
import argparse
from contextlib import ExitStack
from functools import partial
import hashlib
import http.client
from http.server import SimpleHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import secrets
import signal
import socket
import subprocess
import tempfile
import time

from metrics import summarize_metrics
from uuid import UUID

HOST = "127.0.0.1"
HERE = Path(__file__).resolve().parent


def port():
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        return sock.getsockname()[1]


def command(*args, stdin=None, env=None):
    subprocess.run(args, input=stdin, text=True, env=env, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL, check=True, timeout=60)


def request(port_number, path, body=None, headers=None):
    conn = http.client.HTTPConnection(HOST, port_number, timeout=8)
    try:
        conn.request("GET" if body is None else "POST", path,
                     None if body is None else json.dumps(body),
                     {"Content-Type": "application/json", **(headers or {})})
        response = conn.getresponse()
        data = response.read(32769)
        if len(data) > 32768:
            raise ValueError("Unexpected response size")
        return response.status, json.loads(data) if data and path != "/health" else {}
    finally:
        conn.close()


def require(status, expected, operation):
    if status != expected:
        raise RuntimeError(f"{operation}: expected HTTP {expected}, received {status}")


def ready(number, path, process):
    until = time.monotonic() + 75
    while time.monotonic() < until and process.poll() is None:
        try:
            if request(number, path)[0] == 200:
                return
        except (OSError, ValueError, http.client.HTTPException):
            pass
        time.sleep(.4)
    raise RuntimeError(f"Service did not become ready: {path}")


def stop(process):
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(8)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


class Lab:
    def __init__(self, cypher, ratchet, secret):
        self.cypher, self.ratchet, self.secret = cypher, ratchet, secret
        self.users = {}
        self.tokens = {}
        self.resource = self.hold = None
        self.uncertain = False
        self.bridge = None
        self.aux_at = 0
        for actor in ("A", "B"):
            credentials = {"email": f"keystone-{actor.lower()}@example.invalid",
                           "password": "Synthetic-" + secrets.token_urlsafe(18)}
            require(request(cypher, "/auth/register", credentials)[0], 201, "Register")
            self.users[actor] = credentials
        self.reset()

    def authenticate(self, actor):
        cached = self.tokens.get(actor)
        if cached and time.monotonic() < cached["until"] and time.time() < cached["wall_until"]:
            return 200, {"access_token": cached["token"]}
        status, data = request(self.cypher, "/auth/login", self.users[actor])
        if status == 200:
            token = data.get("access_token") if isinstance(data, dict) else None
            lifetime = data.get("expires_in") if isinstance(data, dict) else None
            if not isinstance(token, str) or not token:
                raise ValueError("Invalid authentication response")
            # Respect the issuer's lifetime; refuse missing or invalid expiry metadata.
            if type(lifetime) is not int or lifetime <= 30:
                raise ValueError("Missing or insufficient token lifetime")
            duration = min(lifetime - 30, 600)
            self.tokens[actor] = {"token": token, "until": time.monotonic() + duration,
                                  "wall_until": time.time() + duration}
        return status, data

    def reset(self):
        status, data = request(self.ratchet, "/internal/resources", {"availableUnits": 1},
                               {"X-Ratchet-Service-Token": self.secret})
        require(status, 200, "Prepare resource")
        self.resource = str(UUID(data["id"]))
        self.hold = None
        self.uncertain = False
        self.started_at = time.monotonic()
        self.expected = dict(created_count=0, rejected_count=0, released_count=0,
                             confirmed_count=0, expired_count=0, attempt_count=0)
        if self.bridge:
            tmp = self.bridge / "target.tmp"
            tmp.write_text(json.dumps({"resource_id": self.resource}))
            tmp.replace(self.bridge / "target.json")

    def metrics(self):
        if self.uncertain:
            return {"state": "unknown", "message": "An operation had an unknown outcome. Prepare a fresh resource."}
        if time.monotonic() - self.started_at >= 900:
            return {"state": "timeout", "message": "The 15-minute observation budget ended. No complete result is asserted."}
        if not self.bridge:
            return {"state": "unavailable", "message": "Start the lab with --nexa to connect the pipeline."}
        if (self.bridge / "error.json").exists():
            return {"state": "error", "message": "Nexa stopped. Inspect the launcher log."}
        # Real auxiliary operations advance event time only while the lab is being observed.
        if time.monotonic() - self.started_at < 900 and time.monotonic() - self.aux_at >= 30:
            self.aux_at = time.monotonic()
            status, resource = request(self.ratchet, "/internal/resources", {"availableUnits": 1},
                                      {"X-Ratchet-Service-Token": self.secret})
            require(status, 200, "Prepare auxiliary resource")
            status, token = self.authenticate("A")
            require(status, 200, "Auxiliary authentication")
            headers = {"Authorization": "Bearer " + token["access_token"]}
            status, held = request(self.ratchet, "/holds",
                                   {"resourceId": resource["id"], "ttlMinutes": 15}, headers)
            require(status, 200, "Auxiliary reservation")
            require(request(self.ratchet, f"/holds/{held['holdId']}/release", {}, headers)[0],
                    200, "Auxiliary release")
        path = self.bridge / "metrics.json"
        return summarize_metrics(json.loads(path.read_text()) if path.exists() else None, self.resource, self.expected)

    def operate(self, action, actor):
        if action == "reset":
            self.reset()
            return {"ready": True, "resource_id": self.resource, "message": "A fresh resource with one unit is ready. Previous resources are no longer observed."}
        if self.uncertain:
            return {"uncertain": True, "message": "The last outcome is unknown. Prepare a fresh resource."}
        if action == "release" and self.hold is None:
            return {"message": "No hold to release. Reserve a unit first."}
        try:
            status, data = self.authenticate(actor)
        except (OSError, ValueError, TypeError, KeyError, http.client.HTTPException):
            return {"service": "Cypher", "message": "Authentication unavailable. No reservation request was sent; try again after recovery."}
        if status != 200:
            return {"service": "Cypher", "status": status, "message": "Authentication did not succeed."}
        headers = {"Authorization": "Bearer " + data["access_token"]}
        try:
            if action == "reserve":
                status, data = request(self.ratchet, "/holds",
                                       {"resourceId": self.resource, "ttlMinutes": 15}, headers)
                if status == 200:
                    if not isinstance(data, dict) or not isinstance(data.get("holdId"), str):
                        raise ValueError("Invalid hold identifier")
                    self.hold = str(UUID(data["holdId"]))
            else:
                status, data = request(self.ratchet, f"/holds/{self.hold}/release", {}, headers)
                if status == 200:
                    self.hold = None
        except (OSError, ValueError, TypeError, KeyError, http.client.HTTPException):
            self.uncertain = True
            return {"uncertain": True, "message": "Ratchet did not return a usable response. Outcome unknown; no retry was sent."}
        if not isinstance(data, dict):
            self.uncertain = True
            return {"uncertain": True, "message": "Unusable Ratchet response. Outcome unknown; prepare a fresh resource."}
        if status == 200 and action == "reserve":
            self.expected["created_count"] += 1
            self.expected["attempt_count"] += 1
        elif status == 200 and action == "release":
            self.expected["released_count"] += 1
        elif status == 409 and data.get("code") == "INSUFFICIENT_AVAILABILITY":
            self.expected["rejected_count"] += 1
            self.expected["attempt_count"] += 1
        result = {"service": "Ratchet", "status": status, "actor": actor}
        if status == 403 and action == "release":
            result["message"] = "Ratchet denied release. Only the owner can release this hold."
        if status == 409 and data.get("code") == "INSUFFICIENT_AVAILABILITY":
            result["message"] = "Ratchet protected capacity. The requested unit was unavailable."
        if status == 401:
            self.tokens.pop(actor, None)
            result["message"] = "Authentication was rejected. The next explicit action will sign in again; no retry was sent."
        if isinstance(data.get("code"), str) and data["code"] in {"INSUFFICIENT_AVAILABILITY", "CONTENTION_EXHAUSTED", "INVALID_HOLD_STATE"}:
            result["code"] = data["code"]
        if status >= 500:
            self.uncertain = True
            result["uncertain"] = True
            result["message"] = "Outcome unknown; prepare a fresh resource."
        return result


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, lab, **kwargs):
        self.lab = lab
        super().__init__(*args, directory=HERE / "dist", **kwargs)

    def do_GET(self):
        if self.path in ("/lab/metrics", "/lab/state"):
            if (self.headers.get("Host") != f"{HOST}:{self.server.server_port}"
                    or self.headers.get("X-Keystone-Read") != "1"):
                self.send_error(403)
                return
            if self.path == "/lab/state":
                self.json_response({"live": True, "resource_id": self.lab.resource,
                                    "uncertain": self.lab.uncertain})
                return
            try:
                result = self.lab.metrics()
            except (OSError, ValueError, TypeError, KeyError, RuntimeError, http.client.HTTPException):
                result = {"state": "error", "message": "The pipeline could not be read. No result was invented."}
            self.json_response(result)
        else:
            super().do_GET()

    def json_response(self, result):
        body = json.dumps(result).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        authority = f"{HOST}:{self.server.server_port}"
        if (self.path != "/lab/operation" or self.headers.get("Host") != authority
                or self.headers.get("Origin") != f"http://{authority}"
                or self.headers.get_content_type() != "application/json"):
            self.send_error(403)
            return
        self.connection.settimeout(3)
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 256:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            action, actor = data["action"], data["actor"]
            if action not in ("reserve", "release", "reset") or actor not in ("A", "B"):
                raise ValueError
        except (ValueError, TypeError, KeyError, OSError):
            self.send_error(400)
            return
        try:
            result = self.lab.operate(action, actor)
        except (RuntimeError, OSError, ValueError, TypeError, KeyError, http.client.HTTPException):
            result = {"message": "The local services could not complete this operation."}
        self.json_response(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cypher-jar", "ratchet-jar", "migration"):
        parser.add_argument(f"--{name}", required=True, type=Path)
    parser.add_argument("--java", default="java")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--nexa", type=Path, help="Read-only Nexa checkout; runs Spark in Docker (Linux)")
    parser.add_argument("--check", action="store_true", help="Run the live smoke and clean up")
    args = parser.parse_args()
    paths = [args.cypher_jar.resolve(strict=True), args.ratchet_jar.resolve(strict=True)]
    migration = args.migration.read_text()
    for path in paths:
        with path.open("rb") as jar:
            print(path.name, hashlib.file_digest(jar, "sha256").hexdigest(), flush=True)

    with ExitStack() as stack:
        work = Path(stack.enter_context(tempfile.TemporaryDirectory(prefix="keystone-live-")))
        prefix = "keystone-live-" + secrets.token_hex(5)
        dbpass, secret = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
        pg, redis, kafka, cypher, ratchet = [port() for _ in range(5)]

        def container(suffix, image, local, remote, options=(), tail=(), env=None):
            name = prefix + "-" + suffix
            stack.callback(subprocess.run, ["docker", "rm", "-fv", name],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
            command("docker", "run", "-d", "--pull=never", "--name", name,
                    "-p", f"{HOST}:{local}:{remote}", *options, image, *tail, env=env)
            return name

        postgres = container("db", "postgres:16", pg, 5432, ("-e", "POSTGRES_PASSWORD"),
                             env={**os.environ, "POSTGRES_PASSWORD": dbpass})
        container("redis", "redis:7", redis, 6379,
                  tail=("redis-server", "--notify-keyspace-events", "Ex"))
        container("broker", "docker.redpanda.com/redpandadata/redpanda:v24.2.7", kafka, 9092,
                  tail=("redpanda", "start", "--smp", "1", "--memory", "512M", "--reserve-memory", "0M",
                        "--overprovisioned", "--kafka-addr", "PLAINTEXT://0.0.0.0:9092",
                        "--advertise-kafka-addr", f"PLAINTEXT://{HOST}:{kafka}"))
        for _ in range(60):
            try:
                command("docker", "exec", postgres, "pg_isready", "-U", "postgres")
                break
            except subprocess.CalledProcessError:
                time.sleep(.5)
        else:
            raise RuntimeError("Disposable PostgreSQL did not become ready")

        def sql(db, statement):
            command("docker", "exec", "-i", postgres, "psql", "-X", "-v", "ON_ERROR_STOP=1",
                    "-U", "postgres", "-d", db, stdin=statement)

        for database in ("cypher", "reservation"):
            sql("postgres", f"CREATE DATABASE {database};")
        sql("reservation", migration)
        env = {**os.environ, "DB_PASSWORD": dbpass, "KEYSTORE_PASSWORD": dbpass,
               "RATCHET_INTERNAL_SECRET": secret, "ANTHROPIC_ENABLED": "false",
               "SPRING_SECURITY_USER_PASSWORD": secrets.token_urlsafe(32)}
        keystore = work / "synthetic.p12"
        keytool = str(Path(args.java).with_name("keytool"))
        command(keytool, "-genkeypair", "-alias", "cypher-key", "-keyalg", "RSA",
                "-keysize", "2048", "-validity", "2", "-storetype", "PKCS12",
                "-keystore", str(keystore), "-storepass:env", "KEYSTORE_PASSWORD",
                "-keypass:env", "KEYSTORE_PASSWORD", "-dname", "CN=keystone-local", env=env)
        issuer = f"http://{HOST}:{cypher}"

        def launch(jar, db, number, path, *options):
            log = stack.enter_context((work / f"{db}.log").open("w+"))
            process = subprocess.Popen([args.java, "-Xmx256m", "-XX:ActiveProcessorCount=2", "-jar", str(jar),
                f"--server.address={HOST}", f"--server.port={number}", "--spring.config.import=",
                f"--spring.datasource.url=jdbc:postgresql://{HOST}:{pg}/{db}",
                "--spring.datasource.username=postgres", "--spring.jpa.show-sql=false",
                f"--spring.data.redis.host={HOST}", f"--spring.data.redis.port={redis}",
                *options], cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT)
            stack.callback(stop, process)
            ready(number, path, process)

        launch(paths[0], "cypher", cypher, "/.well-known/jwks.json",
               f"--cypher.jwt.keystore.location=file:{keystore}", f"--cypher.jwt.issuer={issuer}",
               f"--cypher.geoip.db-path={work / 'absent.mmdb'}", "--spring.sql.init.mode=always")
        launch(paths[1], "reservation", ratchet, "/health", "--spring.profiles.active=demo",
               f"--ratchet.identity.issuer={issuer}", f"--spring.kafka.bootstrap-servers={HOST}:{kafka}",
               f"--spring.security.oauth2.resourceserver.jwt.jwk-set-uri={issuer}/.well-known/jwks.json")
        broker_name = prefix + "-broker"
        for _ in range(60):
            try:
                command("docker", "run", "--rm", "--pull=never", "--network", "host",
                        "--entrypoint", "rpk", "docker.redpanda.com/redpandadata/redpanda:v24.2.7",
                        "topic", "create", "reservation.events.v1", "--brokers", f"{HOST}:{kafka}")
                break
            except subprocess.CalledProcessError:
                time.sleep(.5)
        else:
            raise RuntimeError("Disposable broker did not become ready")
        bridge = None
        if args.nexa:
            nexa = args.nexa.resolve(strict=True)
            bridge = work / "bridge"
            bridge.mkdir(mode=0o777)
            bridge.chmod(0o777)
            work.chmod(0o711)
            bridge_name = prefix + "-spark"
            cache = prefix + "-ivy"
            stack.callback(subprocess.run, ["docker", "volume", "rm", cache],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
            command("docker", "volume", "create", cache)
            image = "apache/spark:3.5.8-scala2.12-java17-python3-ubuntu"
            command("docker", "run", "--rm", "--pull=never", "--user", "0", "--network", "none",
                    "-v", f"{cache}:/cache", image, "chown", "185:185", "/cache")
            stream = stack.enter_context((work / "nexa.log").open("w"))
            process = subprocess.Popen(["docker", "run", "--rm", "--pull=never", "--name", bridge_name,
                "--network", "host", "--cpus", "2", "--memory", "3g",
                "-v", f"{nexa}:/nexa:ro", "-v", f"{HERE}:/showcase:ro",
                "-v", f"{bridge}:/bridge", "-v", f"{cache}:/tmp/.ivy2", image,
                "/opt/spark/bin/spark-submit", "--master", "local[2]",
                "--py-files", "/nexa/streaming/bronze_ingest.py,/nexa/streaming/silver_ingest.py,/nexa/streaming/window_metrics.py,/nexa/streaming/gold_report.py",
                "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.8,io.delta:delta-spark_2.12:3.3.0",
                "--conf", "spark.jars.ivy=/tmp/.ivy2", "--conf", "spark.ui.enabled=false",
                "--conf", "spark.driver.bindAddress=127.0.0.1", "--conf", "spark.driver.host=127.0.0.1",
                "--conf", "spark.databricks.delta.snapshotPartitions=2",
                "--conf", "spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension",
                "--conf", "spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog",
                "/showcase/nexa_bridge.py", f"{HOST}:{kafka}"], stdout=stream, stderr=subprocess.STDOUT)
            stack.callback(stop, process)
            stack.callback(subprocess.run, ["docker", "rm", "-f", bridge_name],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
            until = time.monotonic() + 240
            while not (bridge / "ready.json").exists():
                if process.poll() is not None or time.monotonic() > until:
                    raise RuntimeError("Nexa startup failed; no pipeline readiness was asserted")
                time.sleep(1)
            print("Nexa boundary persisted; pipeline ready for target events", flush=True)
        lab = Lab(cypher, ratchet, secret)
        lab.bridge = bridge
        lab.reset()
        for action, actor, expected in (("reserve","A",200), ("reserve","B",409),
                                          ("release","B",403), ("release","A",200)):
            result = lab.operate(action, actor)
            require(result.get("status"), expected, f"{actor} {action}")
            if expected == 409 and result.get("code") != "INSUFFICIENT_AVAILABILITY":
                raise RuntimeError("Wrong rejection code")
            print(f"Cypher → Ratchet: {actor} {action} → {expected}", flush=True)
        if not args.check:
            lab.reset()
            with HTTPServer((HOST, args.port), partial(Handler, lab=lab)) as server:
                print(f"Open http://{HOST}:{args.port}/live.html", flush=True)
                server.serve_forever()


if __name__ == "__main__":
    def terminate(*_):
        raise SystemExit(143)
    signal.signal(signal.SIGTERM, terminate)
    try:
        main()
    except (RuntimeError, OSError, subprocess.SubprocessError) as error:
        raise SystemExit(f"Lab could not start: {error if isinstance(error, RuntimeError) else type(error).__name__}")
