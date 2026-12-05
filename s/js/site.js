/* Fada · site — vídeo do topo + revelação suave das seções. Sem dependência. */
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
  var VIDEO_16X9 = '/s/video/fada-16x9-v2.mp4'; // vídeo 3D R2 sem telefone no cartão, juiz 8,5/8 em 05/12/2026
  var VIDEO_9X16 = '/s/video/fada-9x16-v2.mp4'; // 3D R2 vertical sem telefone, 05/12/2026
  var VIDEO_POSTER_9X16 = '/s/video/fada-9x16-poster.jpg';
  var VIDEO_POSTER = '/s/video/fada-16x9-poster.jpg';

  var video = document.getElementById('videoHero');
  var foto = document.getElementById('celHero'); // o celular da Fada ocupa o slot até o vídeo chegar
  var ctaVideo = document.getElementById('ctaVideo');
  var comVideo = !!(video && VIDEO_16X9);
  if (comVideo) {
    var midia = video.parentNode;
    if (midia) midia.classList.remove('com-cel'); // volta o fio dourado do recorte
    var celular = window.matchMedia('(max-width: 640px)').matches;
    var url = celular && VIDEO_9X16 ? VIDEO_9X16 : VIDEO_16X9;
    if (celular && VIDEO_9X16) video.classList.add('retrato');
    else video.classList.add('horizontal');
    // o poster só é baixado quando o vídeo liga (no HTML ele baixaria 60 KB à toa)
    video.poster = (celular && VIDEO_9X16 ? VIDEO_POSTER_9X16 : VIDEO_POSTER) || '/s/img/hero.jpg';
    video.src = url;
    video.hidden = false;
    if (foto) foto.hidden = true;
    if (ctaVideo) ctaVideo.hidden = false;
  }

  /* ===================== CELULAR DA FADA NO TOPO (05/12/2026) =========================
     A mesma conversa da demo 01 (Ana aceita primeiro), tocando sozinha em loop:
     gestão avisa → Fada oferece a 4 → Ana toca "Posso" → gestão recebe "Coberto".
     O HTML já é o quadro final: sem JS e com prefers-reduced-motion fica parado assim.
     O relógio só anda com o topo VISÍVEL e a aba ATIVA (não gasta nada rolando lá embaixo). */
  var cel = !comVideo && foto;
  var reduzHero = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (cel && !reduzHero && window.requestAnimationFrame) {
    var chChat = document.getElementById('chChat');
    var ana = document.getElementById('chAna');
    var msgs = chChat ? [].slice.call(chChat.children) : []; // [Hoje, gestão, Fada, Coberto]
    var sim = ana && ana.querySelector('.ch-b.sim');
    var dig = document.createElement('div');
    dig.className = 'fd-digitando';
    dig.innerHTML = '<i></i><i></i><i></i>';
    var mostrar = function (m) {
      m.hidden = false;
      m.classList.remove('fd-entra'); void m.offsetWidth; m.classList.add('fd-entra');
    };
    var digitando = function (on) {
      if (on) chChat.insertBefore(dig, msgs[3]);
      else if (dig.parentNode) dig.parentNode.removeChild(dig);
    };
    var celCurto = window.matchMedia('(max-width: 559px)');
    var CENAS = [
      [0, function () {
        msgs.forEach(function (m, i) { m.hidden = i > 0; m.classList.remove('fd-entra'); });
        digitando(false);
        ana.className = 'ch-ana fora'; sim.classList.remove('toque');
        cel.style.opacity = '';
      }],
      [500, function () { mostrar(msgs[1]); }],                       // gestão avisa a falta
      [1500, function () { digitando(true); }],
      [2800, function () { digitando(false); mostrar(msgs[2]); }],    // Fada: vou oferecer a 4
      [4200, function () { ana.classList.remove('fora'); }],          // chega no celular da Ana
      [5800, function () { sim.classList.add('toque'); }],
      [6200, function () { ana.classList.add('aceitou'); }],          // Ana: Posso
      [7300, function () { if (celCurto.matches) ana.classList.add('fora'); digitando(true); }],
      [8400, function () { digitando(false); mostrar(msgs[3]); }],    // Coberto por Ana
      [13400, function () { cel.style.transition = 'opacity .5s'; cel.style.opacity = '0'; }],
      [14000, null]                                                   // pausa feita: recomeça
    ];
    if (chChat && ana && sim && msgs.length === 4) {
      CENAS[0][1](); // zera ANTES de ligar .anima (senão a Ana pisca no celular)
      cel.classList.add('anima');
      var visivelHero = true, relogioH = 0, ultimoH = 0, prox = 0;
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { visivelHero = e.isIntersecting; });
      }, { threshold: 0.35 }).observe(cel); // só começa a contar com o celular bem à vista
      document.addEventListener('visibilitychange', function () { ultimoH = 0; });
      var tickH = function (t) {
        if (visivelHero && !document.hidden) relogioH += Math.min(100, t - (ultimoH || t));
        ultimoH = t;
        while (prox < CENAS.length && CENAS[prox][0] <= relogioH) {
          var fn = CENAS[prox][1];
          prox++;
          if (fn) fn(); else { relogioH = 0; prox = 0; }
        }
        requestAnimationFrame(tickH);
      };
      requestAnimationFrame(tickH);
    }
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
