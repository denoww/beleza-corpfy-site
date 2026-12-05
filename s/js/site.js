/* beleza · site — vídeo do topo + revelação suave das seções. Sem dependência. */
(function () {
  'use strict';

  /* ===================== TODO-VIDEO ===================================================
     Vídeo narrado do topo (servido de CDN). Enquanto as URLs estiverem vazias o slot
     mostra a FOTO do hero (o poster provisório) e o <video> fica escondido — vídeo que
     não toca é pior do que foto. Para ligar: preencha as três constantes e mais nada.
     - VIDEO_16X9: MP4 horizontal (desktop e tablet)
     - VIDEO_9X16: MP4 vertical (celular, <= 640 px); vazio = usa o 16:9 também no celular
     - VIDEO_POSTER: quadro de capa; vazio = usa /s/img/hero.jpg
     ==================================================================================== */
  var VIDEO_16X9 = '';   // TODO-VIDEO
  var VIDEO_9X16 = '';   // TODO-VIDEO
  var VIDEO_POSTER = ''; // TODO-VIDEO

  var video = document.getElementById('videoHero');
  var foto = document.getElementById('fotoHero');
  var ctaVideo = document.getElementById('ctaVideo');
  if (video && VIDEO_16X9) {
    var celular = window.matchMedia('(max-width: 640px)').matches;
    var url = celular && VIDEO_9X16 ? VIDEO_9X16 : VIDEO_16X9;
    if (celular && VIDEO_9X16) video.classList.add('retrato');
    else video.classList.add('horizontal');
    // o poster só é baixado quando o vídeo liga (no HTML ele baixaria 60 KB à toa)
    video.poster = VIDEO_POSTER || '/s/img/hero.jpg';
    video.src = url;
    video.hidden = false;
    if (foto) foto.hidden = true;
    if (ctaVideo) ctaVideo.hidden = false;
  }

  /* cabeçalho: o fio só aparece quando há conteúdo passando por baixo */
  var nav = document.querySelector('.nav');
  if (nav) {
    var marcaRolou = function () { nav.classList.toggle('rolou', window.scrollY > 8); };
    window.addEventListener('scroll', marcaRolou, { passive: true });
    marcaRolou();
  }
  /* menu do celular (<details>): fecha ao tocar num link */
  var menu = document.querySelector('.nav-menu');
  if (menu) [].forEach.call(menu.querySelectorAll('a'), function (a) {
    a.addEventListener('click', function () { menu.open = false; });
  });

  /* "Também fazemos" no celular: cada serviço abre com um toque (no computador fica tudo aberto) */
  var mqCel = window.matchMedia('(max-width: 640px)');
  var ofertas = document.querySelectorAll('.oferta');
  [].forEach.call(ofertas, function (o) {
    var h = o.querySelector('h3');
    if (!h) return;
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = h.textContent;
    h.textContent = '';
    h.appendChild(b);
    b.addEventListener('click', function () {
      if (!mqCel.matches) return;
      var fechou = o.classList.toggle('fechada');
      b.setAttribute('aria-expanded', String(!fechou));
    });
  });
  function arrumaOfertas() {
    [].forEach.call(ofertas, function (o) {
      var b = o.querySelector('h3 button');
      o.classList.toggle('fechada', mqCel.matches);
      if (b) {
        if (mqCel.matches) b.setAttribute('aria-expanded', 'false'); else b.removeAttribute('aria-expanded');
        b.tabIndex = mqCel.matches ? 0 : -1;
      }
    });
  }
  arrumaOfertas();
  if (mqCel.addEventListener) mqCel.addEventListener('change', arrumaOfertas);

  /* CTA fixo do celular: aparece depois do topo e some durante a demo e na faixa final */
  var fixo = document.getElementById('ctaFixo');
  if (fixo && 'IntersectionObserver' in window) {
    fixo.hidden = false;
    var vis = { hero: true, final: false, demo: false };
    var aplica = function () { fixo.classList.toggle('on', !vis.hero && !vis.final && !vis.demo); };
    var ioCta = new IntersectionObserver(function (es) {
      es.forEach(function (e) { vis[e.target.getAttribute('data-cta')] = e.isIntersecting; });
      aplica();
    });
    var demo = document.getElementById('fadaDemo');
    if (demo) demo.setAttribute('data-cta', 'demo');
    [].forEach.call(document.querySelectorAll('[data-cta]'), function (t) { ioCta.observe(t); });
  }

  /* revelação: 30px / 900ms, uma vez só */
  var alvos = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window)) {
    [].forEach.call(alvos, function (a) { a.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  [].forEach.call(alvos, function (a) { io.observe(a); });
})();
