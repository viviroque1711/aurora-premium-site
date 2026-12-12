// Preserva a origem (UTMs do link da bio) ao tocar num segmento.
(function () {
  var params = new URLSearchParams(window.location.search);
  var utm = ['utm_source', 'utm_medium', 'utm_campaign'].filter(function (k) { return params.get(k); });
  if (!utm.length) return;
  document.querySelectorAll('.seg-card[data-seg]').forEach(function (card) {
    var href = card.getAttribute('href');
    if (!href || href.charAt(0) !== '/') return;
    var q = utm.map(function (k) { return k + '=' + encodeURIComponent(params.get(k)); });
    q.push('utm_content=' + encodeURIComponent(card.getAttribute('data-seg')));
    card.setAttribute('href', href + '?' + q.join('&'));
  });
})();
