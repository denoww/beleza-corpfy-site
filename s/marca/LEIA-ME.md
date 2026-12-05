# Marca beleza — "Gota de ouro" (final, escolhida pelo dono em 04/12/2026)

Conceito (proposta do artista): a gota — tintura, cuidado, perfume — carrega uma estrela vazada.
Luxo silencioso em nude e dourado; o brilho fica no detalhe. Gerador: `tools/gen_marca.py`
(SVG só com `path`/`rect`; "beleza" e "por corpfy" convertidos em curva a partir do Inter 600).

## Arquivos (os mesmos nomes de antes — o site só referencia esta pasta)

| Arquivo | Uso |
|---|---|
| `simbolo.svg` | símbolo positivo (gota dourado-escuro #9A6A22 no tile nude #F5EBE3) — avatar da demo |
| `simbolo-icone.svg` | símbolo INVERTIDO (gota #E6C273 no tile #2E1C16) — fonte dos favicons/ícones |
| `logo.svg` | lockup positivo completo: símbolo + "beleza" + "por corpfy" |
| `logo-negativo.svg` | lockup negativo, **fundo transparente** (sem retângulo), para fundo escuro |
| `logo-nome.svg` / `logo-nome-negativo.svg` | símbolo + "beleza" (topo e rodapé do site; "por corpfy" a 30 px ficaria ilegível) |
| `logo.png` (128) · `logo-relatorio.png` / `-negativo.png` (1200) | JSON-LD e relatórios |
| `favicon.ico` (16/32/48) · `favicon-32.png` · `apple-touch-icon.png` (180) · `icone-512.png` | ícones — saem do símbolo invertido; cópias na raiz do host |
| `tokens.css` | ÚNICO lugar com os hex da paleta (o `seo.py` reprova hex de token solto) |

md5 positivo ≠ negativo: `logo-relatorio.png` 3d6fd2093c7e60dcf2a3a55a84b1be42 ·
`logo-relatorio-negativo.png` 2d3ecc07cedae0edb2dcbf2052af6294.

## O ponto fraco da proposta, consertado

O dourado #B98228 no tile nude #F5EBE3 dava **2,84:1** e sumia a 16–32 px. Agora:
- ícones (favicon, apple-touch, 512) usam o símbolo **invertido**: #E6C273 no #2E1C16 = **9,53:1**
  — conferido olhando o PNG a 16 e a 32 px (a gota lê; a estrela some a 16 px, como esperado);
- o símbolo positivo usa #9A6A22 no nude = **4,01:1** (≥ 3:1 de elemento gráfico).

## Paleta do site (`tokens.css`) — contraste medido, WCAG 2.x

| Token | Hex | Uso | Contraste |
|---|---|---|---|
| `--tinta` / `--escuro` | #2E1C16 | texto; faixa escura; botão principal | 15,6:1 no creme |
| `--tinta-2` | #5C463B | texto secundário | 8,43 creme · 7,84 nude claro · 7,47 nude |
| `--cor` | #8A5A1C | bronze: links, borda de destaque | 5,67 creme · 5,02 nude · **branco sobre ele 5,9** |
| `--cor-escura` | #5E3A0F | hover, texto miúdo | 9,67 creme |
| `--ouro` | #9A6A22 | numerais de seção (serifa grande) | 4,53 creme · 4,21 nude claro |
| `--fio` | #C9A25C | fios de 1 px, pontos — decorativo, não é texto | — |
| `--cor-clara` | #F5EBE3 | nude (tile, seleção, realce) | — |
| `--fundo` | #FDFAF6 | creme | — |
| `--fundo-alt` | #F8F1EA | nude bem claro | — |
| `--acento-negativo` | #E6C273 | dourado claro na faixa escura; botão do CTA final | 9,53 no #2E1C16 |
| `--escuro-texto` | #E9DCCF | texto creme na faixa escura | 12,06 no #2E1C16 |

Botões: principal = creme sobre #2E1C16 (15,6:1); CTA final = #2E1C16 sobre #E6C273 (9,53:1).
`theme-color` (index e manifest) = #2E1C16 — o `seo.py` confere que bate com `--escuro`.

## Trocar a marca de novo
Substitua os arquivos mantendo os nomes (ou edite `tools/gen_marca.py` e rode) e os valores de
`tokens.css`; ajuste o `theme-color` do `index.html` e do `manifest.json`. `og.jpg` (em `/s/img/`)
é só foto, sem logo.
