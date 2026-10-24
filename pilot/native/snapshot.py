def summarize_snapshot(snapshot: dict) -> dict:
    if not isinstance(snapshot, dict):
        raise ValueError("snapshot must be a dictionary")
    if type(snapshot.get("schemaVersion")) is not int or snapshot["schemaVersion"] != 1:
        raise ValueError("schemaVersion must be integer 1")
    if snapshot.get("synthetic") is not True:
        raise ValueError("synthetic must be True")

    counts = (snapshot.get("created"), snapshot.get("rejected"))
    if any(type(count) is not int or count < 0 for count in counts):
        raise ValueError("created and rejected must be non-negative integers")

    created, rejected = counts
    attempts = created + rejected
    return {
        "observedAttempts": attempts,
        "rejectionRate": rejected / attempts if attempts else None,
    }
