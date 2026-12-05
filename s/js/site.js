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
    if (VIDEO_POSTER) video.poster = VIDEO_POSTER;
    video.src = url;
    video.hidden = false;
    if (foto) foto.hidden = true;
    if (ctaVideo) ctaVideo.hidden = false;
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
