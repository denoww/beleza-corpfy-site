# Marca Fada — "Asa-leque" (aprovada pelo Rodrigo em 05/12/2026)

Conceito: três penas em leque — lê-se como asa de fada e como o leque de um escovado bem feito.
Foi a proposta 5 da rodada de 10 logos de 05/12/2026 e substituiu a "Gota de ouro" (04/12).
Gerador: `tools/gen_marca.py` (SVG só com `path`/`rect`; "fada" e "por corpfy" convertidos em curva).

**Cores: só da paleta do `tokens.css`** — o gerador lê os hex de lá: penas `--cor` (#8A5A1C) no
positivo e `--acento-negativo` (#E6C273) no negativo/ícone; "fada" em `--tinta` (#2E1C16) /
`--escuro-texto` (#E9DCCF); "por corpfy" em `--tinta-2` / `--acento-negativo`; tiles `--cor-clara`
(nude) e `--tinta`. Dentro dos SVG desta pasta a cor fica literal (o `seo.py` não olha `s/marca/`).

## Fonte da palavra "fada" — e a licença

**URW Gothic Book** (URW++, pacote Debian `fonts-urw-base35`, `/usr/share/fonts/opentype/urw-base35/
URWGothic-Book.otf`; é o clone livre da ITC Avant Garde Gothic). Licença: **AGPL-3 com exceção de
fonte** (a exceção cobre embutir a fonte em PostScript/PDF). A fonte **não é distribuída** pelo site:
só os contornos de 4 letras ("fada") e de "por corpfy", convertidos em curva no SVG. ⚠️ A exceção da
AGPL não fala de contorno em logo; se um dia for preciso licença sem dúvida nenhuma, a TeX Gyre
Adventor (GUST Font License, derivada da mesma URW Gothic, letras praticamente iguais) é a troca
1-para-1: mude `FONTE` no gerador e rode de novo.

## Símbolo completo × símbolo pequeno

O juiz apontou: a 16 e 32 px as três penas se misturavam e pareciam folha/trigo. Por isso:

- **Símbolo completo** (3 penas): de **64 px para cima** — apple-touch (180), ícones 512, lockups.
- **Símbolo pequeno** (`simbolo-*-pequeno.svg`): **2 penas** mais largas e assimétricas (bojo do
  lado de fora, ponta curvando para dentro — é o que lê "asa"), **sem a pena mais clara**, e um vão
  de 7 unidades da cor do tile entre elas. Vai no favicon 16/32/48 e no avatar de 36 px da demo.
  Contraste no ícone escuro: pena de cima 9,53:1 no tile; pena de baixo (55%) 3,85:1 no tile e
  2,48:1 contra a de cima — conferido olhando o PNG a 16, 32, 64 e 180 px.

## Arquivos (os mesmos nomes de antes + os dois pequenos — o site só referencia esta pasta)

| Arquivo | Uso |
|---|---|
| `simbolo.svg` | símbolo completo positivo (penas #8A5A1C no tile nude) — `logo.png` |
| `simbolo-pequeno.svg` | símbolo pequeno positivo — avatar da demo (36 px) e do celular do topo |
| `simbolo-icone.svg` | símbolo completo INVERTIDO (penas #E6C273 no tile #2E1C16) — apple-touch, 512, maskable |
| `simbolo-icone-pequeno.svg` | símbolo pequeno invertido — favicon.ico (16/32/48) e favicon-32.png |
| `logo.svg` / `logo-negativo.svg` | lockup completo: penas + "fada" + "por corpfy" (negativo com fundo transparente) |
| `logo-nome.svg` / `logo-nome-negativo.svg` | penas + "fada" (topo, rodapé, livreto, privacidade) |
| `logo.png` (256, símbolo) · `logo-relatorio.png` / `-negativo.png` (1200) | JSON-LD e relatórios |
| `favicon.ico` · `favicon-32.png` · `apple-touch-icon.png` (180) · `icone-512.png` · `icone-maskable-512.png` | ícones; cópias dos três primeiros na raiz do host |
| `tokens.css` | ÚNICO lugar com os hex da paleta (o `seo.py` reprova hex de token solto) |

Os lockups têm **viewBox justo** (sem margem transparente): a altura do `<img>` no CSS é a altura
real das penas. Topo 28 px (24 px no celular), rodapé 26 px, livreto 26/44 px, privacidade 24 px.

O ornamento dos CSS (fio — pena — fio, marcador de lista, marca-d'água da faixa escura, papel de
parede do chat) é `var(--pena)` em `s/css/site.css`: uma pena do símbolo pequeno, em pé.

## Paleta do site (`tokens.css`) — contraste medido, WCAG 2.x

| Token | Hex | Uso | Contraste |
|---|---|---|---|
| `--tinta` / `--escuro` | #2E1C16 | texto; faixa escura; botão principal; "fada" do lockup | 15,6:1 no creme |
| `--tinta-2` | #5C463B | texto secundário; "por corpfy" | 8,43 creme · 7,84 nude claro · 7,47 nude |
| `--cor` | #8A5A1C | bronze: links, borda de destaque; penas do positivo | 5,67 creme · 5,02 nude · **branco sobre ele 5,9** |
| `--cor-escura` | #5E3A0F | hover, texto miúdo | 9,67 creme |
| `--ouro` | #9A6A22 | numerais de seção (serifa grande) | 4,53 creme · 4,21 nude claro |
| `--fio` | #C9A25C | fios de 1 px, pontos — decorativo, não é texto | — |
| `--cor-clara` | #F5EBE3 | nude (tile, seleção, realce) | — |
| `--fundo` | #FDFAF6 | creme | — |
| `--fundo-alt` | #F8F1EA | nude bem claro | — |
| `--acento-negativo` | #E6C273 | dourado claro na faixa escura; penas do ícone; botão do CTA final | 9,53 no #2E1C16 |
| `--escuro-texto` | #E9DCCF | texto creme na faixa escura; "fada" do negativo | 12,06 no #2E1C16 |

`theme-color` (index e manifest) = `--fundo` — o `seo.py` confere.

## Trocar a marca de novo
Edite `tools/gen_marca.py` e rode (`python3 tools/gen_marca.py`, precisa de Inkscape e fontTools);
ele regrava esta pasta e copia os ícones para a raiz. Se mudar a proporção do lockup, ajuste os
`width`/`height` dos `<img>` no HTML. `og.jpg` (em `/s/img/`) é só foto, sem logo.
