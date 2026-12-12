// A link to a language-specific portrait cut should expose its player.
// Leave other cuts collapsed. The reader controls playback.
(() => {
  function revealFilm() {
    const id = location.hash.slice(1);
    if (!id.endsWith('-portrait')) return;
    const label = document.getElementById(id);
    const details = label?.closest('details.film-summary');
    if (!details || !details.querySelector('video')) return;
    details.open = true;
    label.scrollIntoView({block: 'start'});
  }
  window.addEventListener('hashchange', revealFilm);
  revealFilm();
})();
