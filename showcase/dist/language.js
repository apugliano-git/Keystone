const languageLink = document.querySelector('.language-link');

function keepSection() {
  languageLink.hash = location.hash;
}

keepSection();
addEventListener('hashchange', keepSection);
