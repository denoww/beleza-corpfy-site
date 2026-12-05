/* Demo jogável da Fada — o visitante faz o papel da gestora.
 *
 * O que ela mostra é o comportamento REAL desenhado para a Fada (inventário de 04/12/2026):
 * a gestão avisa a falta pelo WhatsApp, a Fada oferece o turno a TODAS ao mesmo tempo com os
 * botões Posso / Não posso, a primeira que aceita fica (trava no banco: quem chega depois vê
 * "já foi coberto") e a gestão recebe a confirmação. Nomes fictícios, exemplo ilustrativo.
 *
 * A demo CHEGA PRONTA (05/12/2026): o visitante vê a conversa inteira já resolvida, sem tocar,
 * e "Ver de novo do começo" reproduz a animação. No celular, só 2 cartões da equipe + "ver as
 * outras 2" (antes eram 4 cartões vazios ocupando ~2 telas).
 *
 * Relógio próprio: o tempo só anda com a demo VISÍVEL e a aba ATIVA
 * (IntersectionObserver + visibilitychange). Com prefers-reduced-motion, "Ver de novo do
 * começo" mostra direto o quadro final, sem animação.
 */
(function () {
  'use strict';
  var raiz = document.getElementById('fadaDemo');
  if (!raiz) return;

  var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var instantaneo = false; // monta o quadro final de uma vez (estado de chegada da página)
  function semAnim() { return reduz || instantaneo; }
  var TURNO = '13h\u00a0às\u00a020h'; // espaço que não quebra: o horário nunca se parte
  var ZAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" d="M20.5 12a8.5 8.5 0 0 1-12.4 7.5L3.5 20.5l1.1-4.4A8.5 8.5 0 1 1 20.5 12Z"/></svg>';
  var LINK_ZAP = 'https://wa.me/5562985673142?text=Vim%20pela%20demo%20da%20Fada';
  var EQUIPE = [
    { id: 'ana',   nome: 'Ana',   cor: '#7C4A2D' },
    { id: 'bia',   nome: 'Bia',   cor: '#5B6B4E' },
    { id: 'carla', nome: 'Carla', cor: '#3F5A63' },
    { id: 'duda',  nome: 'Duda',  cor: '#9C5B3B' }
  ];

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function hora(min) { // relógio fictício da conversa, a partir de 07:42
    var t = 7 * 60 + 42 + min;
    return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0');
  }

  // ---------- monta o palco ----------
  raiz.innerHTML = '';
  var palco = el('div', 'fd-palco');
  var lGestora = el('div', 'fd-gestora');
  lGestora.appendChild(el('p', 'fd-rotulo', 'Você, a gestora'));
  var cel = el('div', 'fd-cel');
  var tela = el('div', 'fd-tela');
  tela.appendChild(el('div', 'fd-topo',
    '<span class="fd-av"><img src="/s/marca/simbolo-pequeno.svg" alt="" width="36" height="36"></span>' +
    '<div><b>Fada</b><small>robô de cobertura do salão</small></div>'));
  var chat = el('div', 'fd-chat');
  tela.appendChild(chat);
  var compor = el('div', 'fd-compor');
  var chip = el('button', 'fd-chip', 'Avisar uma falta');
  chip.type = 'button';
  compor.appendChild(chip);
  tela.appendChild(compor);
  cel.appendChild(tela);
  lGestora.appendChild(cel);

  var lEquipe = el('div', 'fd-equipe');
  lEquipe.appendChild(el('p', 'fd-rotulo', 'O celular de cada profissional'));
  var grade = el('div', 'fd-cards');
  var cards = {};
  EQUIPE.forEach(function (p) {
    var c = el('div', 'fd-card');
    var topo = el('div', 'fd-card-topo',
      '<span class="fd-av" style="--c:' + p.cor + '">' + p.nome[0] + '</span><b>' + p.nome + '</b>');
    var st = el('span', 'fd-status', 'aguardando');
    topo.appendChild(st);
    var cc = el('div', 'fd-chat');
    var bs = el('div', 'fd-botoes some', '<span class="fd-b sim">Posso</span><span class="fd-b nao">Não posso</span>');
    bs.setAttribute('aria-hidden', 'true'); // ilustração: quem toca é a profissional, não a visitante
    c.appendChild(topo); c.appendChild(cc); c.appendChild(bs);
    grade.appendChild(c);
    cards[p.id] = { el: c, st: st, chat: cc, bs: bs, nome: p.nome };
  });
  lEquipe.appendChild(grade);
  // celular: só os 2 primeiros cartões; o resto abre por este botão (CSS esconde no computador)
  var btMais = el('button', 'fd-mais', 'Ver as outras 2 profissionais');
  btMais.type = 'button';
  btMais.setAttribute('aria-expanded', 'false');
  btMais.addEventListener('click', function () {
    var aberto = grade.classList.toggle('aberto');
    btMais.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    btMais.textContent = aberto ? 'Mostrar menos' : 'Ver as outras 2 profissionais';
  });
  lEquipe.appendChild(btMais);
  palco.appendChild(lGestora);
  palco.appendChild(lEquipe);
  raiz.appendChild(palco);

  var passos = el('ol', 'fd-passos',
    '<li>Avisou a falta</li>' +
    '<li>A Fada chama todas</li>' +
    '<li>A primeira fica</li>' +
    '<li>Você recebe a confirmação</li>');
  raiz.appendChild(passos);
  var ctrl = el('div', 'fd-ctrl');
  var btIniciar = el('button', 'bt bt-cor', 'Avisar uma falta');
  btIniciar.type = 'button';
  var btDeNovo = el('button', 'bt bt-linha', 'Ver de novo do começo');
  btDeNovo.type = 'button';
  btDeNovo.hidden = true;
  // No fim da demo, o pico de vontade: CTA de WhatsApp ao lado do "Ver de novo".
  var ctaFim = el('a', 'bt bt-zap', ZAP + 'Quero a Fada no meu salão');
  ctaFim.href = LINK_ZAP;
  ctaFim.hidden = true;
  ctrl.appendChild(btIniciar); ctrl.appendChild(ctaFim); ctrl.appendChild(btDeNovo);
  raiz.appendChild(ctrl);
  // uma voz só para leitor de tela (antes eram 5 regiões falando ao mesmo tempo)
  var voz = el('p', 'fd-sr');
  voz.setAttribute('aria-live', 'polite');
  raiz.appendChild(voz);
  function fala(t) { if (!instantaneo) voz.textContent = t; }
  // fim da demo: o convite aparece DENTRO do celular da gestora, onde o olho está
  var fim = el('div', 'fd-fim',
    '<a class="fd-chip fd-chip-zap" href="' + LINK_ZAP + '">' + ZAP + 'Quero a Fada no meu salão</a>' +
    '<button type="button" class="fd-rever">Ver de novo do começo</button>');
  fim.hidden = true;
  compor.appendChild(fim);
  raiz.appendChild(el('p', 'fd-legenda',
    'Exemplo ilustrativo, com nomes fictícios. A Fada de verdade usa o WhatsApp oficial, com ' +
    'mensagens aprovadas e os botões Posso e Não posso; ela foi testada em 21 cenários e está pronta para o primeiro piloto.'));

  // ---------- ações elementares ----------
  function msg(alvo, txt, lado, min, extra) {
    var m = el('div', 'fd-msg fd-' + lado + (extra ? ' ' + extra : '') + (semAnim() ? '' : ' fd-entra'),
      txt + (min != null ? '<small>' + hora(min) + '</small>' : ''));
    // tira a classe da animação ao terminar: o estado final não depende de a animação ter rodado
    m.addEventListener('animationend', function () { m.classList.remove('fd-entra'); });
    alvo.appendChild(m);
    return m;
  }
  var digitando = null;
  function digitar(on) {
    if (on && !digitando) {
      digitando = el('div', 'fd-digitando', '<i></i><i></i><i></i>');
      chat.appendChild(digitando);
    } else if (!on && digitando) {
      digitando.remove(); digitando = null;
    }
  }
  function passo(n) {
    [].forEach.call(passos.children, function (li, i) {
      li.className = i < n - 1 ? 'feito' : (i === n - 1 ? 'on' : '');
    });
  }
  // Celular: gestora e equipe não cabem juntas na tela. Quando a Fada dispara a oferta, a
  // página desce até os celulares da equipe; quando chega o "Coberto", volta para a gestora.
  // Só se a demo estiver rodando (o visitante tocou) e nunca com reduced-motion.
  function mostra(alvo) {
    if (semAnim() || window.innerWidth > 860) return;
    var r = alvo.getBoundingClientRect();
    if (r.top >= 60 && r.bottom <= window.innerHeight) return;
    window.scrollTo({ top: window.scrollY + r.top - 70, behavior: 'smooth' });
  }
  function oferta(p) {
    var c = cards[p];
    c.chat.innerHTML = '';
    msg(c.chat, 'Oi, ' + c.nome + '! Tem turno hoje, <b>' + TURNO + '</b>. Você pode cobrir?', 'in', 1);
    c.bs.classList.remove('some');
    c.st.textContent = 'nova mensagem';
    if (!semAnim()) { c.el.classList.remove('recebeu'); void c.el.offsetWidth; c.el.classList.add('recebeu'); }
  }
  function responde(p, sim, depois) {
    var c = cards[p];
    var b = c.bs.querySelector(sim ? '.sim' : '.nao');
    b.classList.add('toque');
    agenda(semAnim() ? 0 : 350, function () {
      c.bs.classList.add('some');
      msg(c.chat, sim ? 'Posso' : 'Não posso', 'out', 2);
      depois(c);
    });
  }

  // ---------- roteiro (ms desde o toque) ----------
  var ROTEIRO = [
    [0, function () {
      chip.disabled = true; btIniciar.disabled = true;
      chat.innerHTML = '';
      chat.appendChild(el('div', 'fd-dia', 'Hoje'));
      raiz.classList.add('rodou');
      msg(chat, 'A Júlia avisou que não vem hoje. Preciso cobrir o turno das ' + TURNO + '.', 'out', 0);
      passo(1);
    }],
    [700, function () { digitar(true); }],
    [1900, function () {
      digitar(false);
      msg(chat, 'Certo! Vou oferecer o turno de hoje, ' + TURNO + ', para 4 profissionais da sua lista ao mesmo tempo. A primeira que aceitar fica com ele.', 'in', 1);
    }],
    [3100, function () { EQUIPE.forEach(function (p) { oferta(p.id); }); passo(2); mostra(lEquipe); fala('A Fada ofereceu o turno a 4 profissionais.'); }],
    [4700, function () {
      responde('bia', false, function (c) { c.el.classList.add('recusou'); c.st.textContent = 'não pode'; fala('Bia não pode.'); });
    }],
    [5800, function () {
      responde('carla', false, function (c) { c.el.classList.add('recusou'); c.st.textContent = 'não pode'; fala('Carla não pode.'); });
    }],
    [7000, function () {
      responde('ana', true, function (c) {
        msg(c.chat, 'Combinado, Ana! O turno de hoje, ' + TURNO + ', é seu.', 'in', 2);
        c.el.classList.add('aceitou'); c.st.textContent = 'aceitou primeiro'; fala('Ana aceitou primeiro.');
        passo(3);
      });
    }],
    [8300, function () {
      responde('duda', true, function (c) {
        msg(c.chat, 'Obrigada, Duda! Esse turno já foi coberto por outra pessoa.', 'in', 3);
        c.el.classList.add('atrasada'); c.st.textContent = 'já coberto';
      });
    }],
    [9400, function () { digitar(true); }],
    [10400, function () {
      digitar(false);
      msg(chat, '<b>Coberto por Ana — ' + TURNO + '.</b>', 'in', 3, 'fd-ok');
      fala('Coberto por Ana, das 13 às 20 horas.');
      passo(4);
      mostra(cel);
    }],
    [11200, function () {
      btIniciar.hidden = true; btDeNovo.hidden = false; ctaFim.hidden = false; btIniciar.disabled = false;
      chip.disabled = false; chip.hidden = true; fim.hidden = false; // o convite toma o lugar do chip
      rodando = false;
    }]
  ];

  // ---------- relógio que pausa ----------
  var visivel = true, abaAtiva = !document.hidden, rodando = false;
  var relogio = 0, ultimo = 0, fila = [], extras = [];
  function agenda(ms, fn) {
    if (semAnim()) { fn(); return; }
    extras.push([relogio + ms, fn]);
  }
  function tick(t) {
    if (!rodando) return;
    if (visivel && abaAtiva) {
      relogio += Math.min(100, t - (ultimo || t));
    }
    ultimo = t;
    while (fila.length && fila[0][0] <= relogio) fila.shift()[1]();
    extras = extras.filter(function (e) { if (e[0] <= relogio) { e[1](); return false; } return true; });
    if (rodando || extras.length) requestAnimationFrame(tick);
  }
  function zera() {
    chat.innerHTML = '';
    chat.appendChild(el('div', 'fd-dica',
      'Você é a gestora. Uma profissional avisou que não vem hoje. Toque em <b>Avisar uma falta</b>.'));
    EQUIPE.forEach(function (p) {
      var c = cards[p.id];
      c.el.className = 'fd-card';
      c.chat.innerHTML = '<p class="fd-vazio">vai receber a oferta aqui</p>';
      c.bs.className = 'fd-botoes some';
      [].forEach.call(c.bs.children, function (b) { b.classList.remove('toque'); });
      c.st.textContent = 'aguardando';
    });
    passo(0);
    fim.hidden = true; chip.hidden = false;
    chip.disabled = false; btIniciar.disabled = false;
    btIniciar.hidden = true; btDeNovo.hidden = true; ctaFim.hidden = true;
    digitando = null;
  }
  function quadroFinal() {
    zera();
    ROTEIRO.forEach(function (r) { r[1](); });
  }
  function iniciar() {
    if (rodando) return;
    if (reduz) { quadroFinal(); fala('Coberto por Ana, das 13 às 20 horas.'); return; }
    zera();
    fila = ROTEIRO.slice(); extras = []; relogio = 0; ultimo = 0; rodando = true;
    requestAnimationFrame(tick);
  }
  chip.addEventListener('click', iniciar);
  btIniciar.addEventListener('click', iniciar);
  btDeNovo.addEventListener('click', iniciar);
  fim.querySelector('.fd-rever').addEventListener('click', iniciar);

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { visivel = e.isIntersecting; });
    }, { threshold: 0.15 }).observe(raiz);
  }
  document.addEventListener('visibilitychange', function () { abaAtiva = !document.hidden; ultimo = 0; });

  // chega pronta: a conversa já resolvida, sem animação e sem falar no leitor de tela
  instantaneo = true;
  quadroFinal();
  instantaneo = false;
})();
