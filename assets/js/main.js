/*
  Sidemakeren – minimalt JavaScript.
  Alt innhold og all navigasjon ligger i HTML. Dette skriptet styrer bare:
  1. mobilmenyen
  2. bytte mellom lyst og mørkt tema
*/

(function () {
  const root = document.documentElement;
  const menuButton = document.querySelector('[data-menu-toggle]');
  const menuPanel = document.querySelector('[data-menu-panel]');
  const themeButton = document.querySelector('[data-theme-toggle]');

  function setMenu(open) {
    if (!menuButton || !menuPanel) return;
    menuButton.setAttribute('aria-expanded', String(open));
    menuPanel.classList.toggle('is-open', open);
  }

  if (menuButton) {
    menuButton.addEventListener('click', function () {
      setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menuButton.focus();
      }
    });
  }

  if (themeButton) {
    themeButton.addEventListener('click', function () {
      const current =
        root.dataset.theme ||
        (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
      const next = current === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try {
        localStorage.setItem('theme', next);
      } catch (error) {
        /* lagring er ikke tilgjengelig – temaet gjelder bare denne visningen */
      }
    });
  }
})();
