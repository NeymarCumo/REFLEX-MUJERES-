// Efectos de la página: aparición al hacer scroll, contadores, barra de progreso y salida rápida.
(function () {
  if (window.__efectosMujeres) return;
  window.__efectosMujeres = true;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function contar(el) {
    var fin = parseFloat(el.dataset.count), dec = parseInt(el.dataset.dec || '0', 10), suf = el.dataset.suf || '';
    var fmt = function (v) { return v.toLocaleString('es-MX', { minimumFractionDigits: dec, maximumFractionDigits: dec }) + suf; };
    if (reduce) { el.textContent = fmt(fin); return; }
    var t0 = null, dur = 1400;
    function paso(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(fin * e);
      if (p < 1) requestAnimationFrame(paso);
    }
    requestAnimationFrame(paso);
  }

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in');
      if (e.target.dataset.count && !e.target.dataset.done) { e.target.dataset.done = '1'; contar(e.target); }
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -60px 0px' });

  function observar() {
    document.querySelectorAll('.reveal:not([data-obs]), [data-count]:not([data-obs]), .fill:not([data-obs])').forEach(function (el) {
      el.setAttribute('data-obs', '1');
      io.observe(el);
    });
  }
  new MutationObserver(observar).observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener('DOMContentLoaded', observar);
  observar();

  window.addEventListener('scroll', function () {
    var bar = document.querySelector('.progress');
    if (!bar) return;
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = 'scaleX(' + (h > 0 ? scrollY / h : 0) + ')';
  }, { passive: true });

  // Salida rápida con Shift + Esc
  window.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && e.shiftKey) location.replace('https://www.google.com/search?q=clima+hoy');
  });
})();
