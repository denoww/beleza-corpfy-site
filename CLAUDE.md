# beleza-corpfy-site — playbook (site da **Fada**)

Site da **Fada** ("por corpfy"): o robô de WhatsApp que oferece o turno de quem faltou às colegas e
confirma a cobertura à gestão — para salão, barbearia, estética e manicure (SÓ salão e estética,
decisão do dono, 04/12: dentista ganha `dentista.corpfy.com` depois). HTML estático escrito à mão,
sem framework. O nome do repo ficou `beleza-corpfy-site` por história; não renomear sem combinar.

## ⭐ Marca = robô (decisão do Rodrigo, 05/12/2026)

- A marca se chamava **beleza** até 05/12/2026; agora é **Fada**, e **a marca É o robô**. Não existe
  mais "a beleza, que faz robôs": o site inteiro vende a Fada.
- Os outros robôs que o site oferecia são **"Projetos sob medida da Fada"** (`#sob-medida`): nunca
  como produto pronto, nunca no plural "Robôs" no topo, sempre "projeto… avaliamos no diagnóstico".
- Topo: H1 "Faltou alguém? A Fada procura quem cubra."; eyebrow "Robô de WhatsApp para salões";
  "Ligada à Trinks, só leitura… Outros sistemas, avaliamos no projeto". Sem "horário que vaga /
  cliente que não confirma" como dor resolvida.
- Logo: **"Asa-leque"** (três penas em leque + "fada" minúsculo em TeX Gyre Adventor, aprovada pelo
  Rodrigo em 05/12/2026; substituiu a Gota de ouro). Abaixo de 64 px vale o símbolo PEQUENO (2 penas,
  `simbolo-*-pequeno.svg`): favicon 16/32/48 e avatar de 36 px da demo. O ornamento dos CSS é
  `var(--pena)`. Gerador `tools/gen_marca.py`; detalhes e licença da fonte em `s/marca/LEIA-ME.md`.
- "beleza" só sobrevive no nome do repo e no host antigo `beleza.corpfy.com` (que deve redirecionar).

## Domínio `fada.corpfy.com` (trocado na branch `fada-dominio`)

Canonical, sitemap, og:url, robots, JSON-LD, llms.txt, `_config.yml`, `seo.py` (`BASE`),
`indexnow.py` e os workflows apontam para **https://fada.corpfy.com**. Pré-requisito (sessão Corpfy):
CloudFront/DNS/certificado do host novo com a MESMA lista fechada de caminhos e o `/logar` do ERP.
`beleza.corpfy.com` deve redirecionar (301) para `fada.corpfy.com` — isso é da Corpfy.

Host: **https://fada.corpfy.com** (sem domínio próprio, decisão do dono).

## Infra — o host é DIVIDIDO com o ERP

- O CloudFront de `fada.corpfy.com` manda para o **GitHub Pages** só a **lista FECHADA** de
  caminhos abaixo; o resto (inclusive **`/logar`**) vai para o **ERP**, no mesmo host.
- **Sem arquivo `CNAME`** (o `guarda.yml` reprova se aparecer): o domínio é do CloudFront, não do Pages.
- Lista fechada (combinada com a sessão Corpfy — **caminho novo = avisar a sessão principal ANTES**):
  `/`, `/livreto/`, `/livreto.pdf`, `/privacidade/`, `/robots.txt`, `/sitemap.xml`,
  `/sitemap-index.xml`, `/llms.txt`, `/s/*`, `/favicon.ico`, `/favicon-32.png`,
  `/apple-touch-icon.png`, `/manifest.json`, `/7b3e9c1a4f6d24b8e0a5c7d9f1234567.txt` (IndexNow).
- **Todo estático em `/s/`** (`css`, `js`, `img`, `marca`, `demo`, `fontes`). Nada em `/assets`,
  `/vite`, `/gerenciar`, `/logar`, `/api`, `/auth`, `/users` — são do ERP. Links absolutos a partir da raiz.
- O `seo.py` reprova referência a caminho fora da lista (`CAMINHOS_PERMITIDOS`): localmente funciona,
  no ar vira 404 do ERP. Se a lista mudar no CloudFront, mude lá também.
- `_config.yml` exclui do Pages o playbook, `tools/` e os `.md` de `/s/` (segunda cerca).

## Deploy

**Deploy = `git push` na `main`** (Pages publica; CloudFront entrega). ⛔ Push só com OK da sessão
principal (Corpfy). Conferir produção pelo conteúdo, não pelo "subiu":
`diff <(curl -s https://fada.corpfy.com/index.html) index.html && echo "prod == HEAD"`.
Lembrar do cache do CloudFront ao conferir (invalidação é da sessão Corpfy).

## Como verificar antes de commitar

- `python3 .github/scripts/seo.py` — gera sitemap e reprova: copy proibida, caminho fora da lista,
  FAQPage ≠ texto visível, `aggregateRating`/`review`, título > 60, description > 160, H1 ≠ 1.
  Force uma violação de propósito de vez em quando para ver o vermelho.
- Servir: `python3 -m http.server 18731 --bind 127.0.0.1` na raiz; prints em **1440 e 390 px**
  (Playwright/Chromium headless com **`TMPDIR=/tmp/bz`** — TMPDIR longo mata o Chromium sem aviso).
  Confira rolagem horizontal no celular (já aconteceu: grid da demo com `1fr` estourou para 410 px;
  use `minmax(0,1fr)`).

## Regras de verdade (o juiz de veracidade confere)

Fonte: `BRIEF.md` + `inventario.md` da sessão que criou o site (04/12/2026). **Só o que existe.**
- Fada: dizer **"testada em 21 cenários; pronta para o primeiro piloto" (decidido pelo Rodrigo em 05/12: o piloto ainda não ligou)**. ⛔ Nunca "já cobriu
  faltas", nunca citar cliente (o nome da franquia do piloto **não** entra).
- Trinks: "funciona com a API da Trinks (leitura de agenda e equipe)", API **contratada à parte**.
  ⛔ Escrever/mover agendamento na Trinks, "parceiro oficial" (Trinks, Clinicorp, Meta).
  Outros sistemas: **"avaliamos no projeto"** — nunca logo de integração na vitrine.
- ⛔ Voz/ligação, Instagram, Google Agenda, "substitui a recepção", "100% automático", prazo fixo,
  "grátis para sempre", diagnóstico/triagem/prontuário odonto, slogan "IA de verdade" (é da Belasis),
  número de resultado nosso, disparo em massa sem opt-in.
- Número de mercado **só como dor, com fonte** visível.
- Custos de terceiros sempre explicados: mensagens do WhatsApp oficial (Meta) e API da Trinks (Trinks).
- Sempre há passagem para uma pessoa — é argumento de confiança, não detalhe.
- Tudo isso vira regex em `PROIBIDAS` no `seo.py`, com escape por negação ("não substitui" passa).
  **Não-feature entregue ⇒ a regra sai no MESMO commit** em que a copy passa a dizer a verdade
  (senão o guard proíbe a verdade), e o `llms.txt` muda junto.

## Peças

| O quê | Onde |
|---|---|
| Home (HTML + JSON-LD Organization/WebSite/Service sem Offer/FAQPage) | `index.html` |
| CSS / JS do site (vídeo do topo: constantes **TODO-VIDEO**) | `s/css/site.css`, `s/js/site.js` |
| **Livreto** (peça comercial, 9 folhas A4; texto só do que a home promete) + PDF gerado da própria página. Mudou o livreto → rode `TMPDIR=/tmp/bz PW=<playwright-core> node tools/livreto_pdf.js http://127.0.0.1:<porta>` e commite o `livreto.pdf` junto. ⚠️ No ar exige o behavior `/livreto*` → `pages-beleza` na distribution `E2VFAGP7B4K7EI` (sessão Corpfy) | `livreto/index.html`, `s/css/livreto.css`, `livreto.pdf`, `tools/livreto_pdf.js` |
| Demo jogável da Fada (pausa fora da tela/aba, respeita reduced-motion) | `s/demo/` |
| Marca "Asa-leque" (SVG só path/rect, cores só do `tokens.css`) + paleta nude/dourado em `tokens.css` + contraste medido | `s/marca/`, `s/marca/LEIA-ME.md`, gerador `tools/gen_marca.py` |
| Fotos julgadas (webp + jpg ≤ 250 KB) | `s/img/`, `s/img/JULGAMENTO.md`, `tools/otimizar_fotos.py` |
| Fontes auto-hospedadas: Inter (corpo, 30 KB) e Fraunces (títulos, tamanho óptico variável, 55 KB, OFL) | `s/fontes/` |
| Contato e login (fonte da verdade, dotfiles) | `.whatsapp`, `.login` (`/logar`) |
| Guardas | `.github/workflows/{seo,guarda}.yml`, `.github/scripts/{seo,indexnow}.py` |

**WhatsApp:** todo CTA tem `text=` próprio (o site não tem analytics — mede-se pela frase que chega):
"Quero ver a Fada cobrindo uma falta" (hero), "Vim pela demo da Fada", "Vim pelo vídeo da Fada"
(só aparece com o vídeo ligado), "Tenho uma rede de salões…",
"Uso a Trinks…", "Quero um robô sob medida…", "…quero marcar um diagnóstico" (CTA final) e, desde
05/12, os 4 botões por situação do CTA final: "Já uso a Trinks e quero ver a Fada…", "Uso outro sistema de agenda…",
"Tenho mais de uma unidade…", "Alguém da minha equipe sempre falta…". Topo/rodapé: "Vim pelo site da Fada e quero a Fada no meu salão"; FAQ: "Tenho uma pergunta sobre a Fada" (até 05/12 diziam "beleza" — frase com "beleza" que chegar é de link antigo).

**Demo:** chega PRONTA (quadro final sem tocar); "Ver de novo do começo" reproduz. No celular, 2 cartões + "Ver as outras 2".

**Topo (hero), desde 05/12:** o slot da mídia mostra o **celular da Fada animado** (`#celHero` em
`index.html`, CSS no fim de `site.css`, JS em `site.js`): a mesma conversa da demo (Ana aceita
primeiro) em loop, pausando fora da tela/aba. O HTML já é o quadro final (sem JS / reduced-motion).
**Falas copiadas da demo** — mudou em `fada-demo.js`, muda no hero. No celular (<560 px) a Ana vira
notificação por cima da tela e o hero fica em ~1,2 tela (a `.nota` e o "Ver a demonstração" somem ali).

**Vídeo do topo:** preencher `VIDEO_16X9` / `VIDEO_9X16` / `VIDEO_POSTER` em `s/js/site.js`. Vazio =
mostra o celular da Fada; preenchido = o `site.js` esconde o celular e mostra o vídeo (poster =
`/s/img/hero.jpg`). Vídeo que não toca é pior que o celular. O host do vídeo é CDN externa — se for
servido daqui, tem de caber em `/s/`.

**Analytics:** não há. No dia em que entrar GA4, a seção "Visitantes deste site" de
`privacidade/index.html` muda **no mesmo commit** (hoje afirma que não há medição).

**Direção de arte (premium, 04/12):** fundo creme, texto quase preto quente, dourado SÓ em detalhe
(fios de 1 px, numerais de seção 01–08 em serifa, pontos); faixa escura `--escuro` com texto creme;
botão principal escuro e de canto 6 px; nada de badge colorido, emoji ou ícone em caixinha. Cor só por
`var(--…)`: o `seo.py` reprova hex de token solto (e o rosa antigo).

**Imagens:** foto = gerador (Bedrock Stability, `negative_prompt` contra texto/tela/logo/bordado),
UI = HTML/CSS. Vários candidatos por vaga + juiz com rubrica; só o vencedor entra. Amplie antes de
aprovar: bordado, rótulo com letra falsa e reflexo de espelho incoerente foram o que mais eliminou.
⚠️ "nude" no prompt da Stability = recusa de todos os pedidos (`Filter reason: prompt`).

## HTML publicado sem comentários

Nota interna não vai no HTML (aparece no "ver código-fonte" do visitante); vai aqui:
- **Vídeo do topo:** o `<video>` só aparece quando `/s/js/site.js` tiver as URLs; sem elas, fica o celular animado (`#celHero`).
- **Celular do topo:** as falas são cópia de `/s/demo/fada-demo.js`. Mudou lá, mude na home.
- **FAQPage:** o JSON-LD bate letra por letra com o texto visível (o `seo.py` confere). Sem `Offer` nem `review`.
- **Livreto:** o texto segue a home. Mudou → gere o `/livreto.pdf` (`tools/livreto_pdf.js`) no mesmo commit.
- **Privacidade:** a página afirma que não há medição. Entrou GA4 → a seção "Visitantes deste site" muda no mesmo commit.
