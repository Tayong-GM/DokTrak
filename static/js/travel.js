(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var KEY = 'dt_depth_travel';

  // Arrival: settle into focus if we came from an internal link
  if (sessionStorage.getItem(KEY) === '1') {
    sessionStorage.removeItem(KEY);
    document.body.classList.add('dt-arriving');
    document.body.addEventListener('animationend', function cleanup() {
      document.body.classList.remove('dt-arriving');
      document.body.removeEventListener('animationend', cleanup);
    });
  }

  // Reset if user hits browser Back/Forward
  window.addEventListener('pageshow', function (e) {
    if (e.persisted) {
      document.body.classList.remove('dt-departing', 'dt-arriving');
    }
  });

  // Departure: zoom forward & navigate
  document.addEventListener('click', function (e) {
    var link = e.target.closest('a[href]');
    if (!link) return;

    var href = link.getAttribute('href');
    if (
      !href ||
      href.charAt(0) === '#' ||
      href.indexOf('mailto:') === 0 ||
      href.indexOf('tel:') === 0 ||
      link.hasAttribute('download') ||
      link.target === '_blank' ||
      link.origin !== window.location.origin ||
      e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0
    ) {
      return;
    }

    e.preventDefault();
    sessionStorage.setItem(KEY, '1');
    document.body.classList.add('dt-departing');

    setTimeout(function () {
      window.location.href = link.href;
    }, 185);
  });
})();