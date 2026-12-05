# Marca — beleza (por corpfy)

Gerada por `tools/gen_marca.py` (fontTools: wordmark "beleza" em **Inter 600**, opsz 32, tracking
−0,02em, **convertido em path** — nenhum `<text>`, fonte externa ou imagem embutida; PNG via Inkscape).
Fonte: `~/workspace/baterponto/assets/fonts/Inter.ttf`. Símbolo: o **brilho da Fada** (estrela de 4
pontas + dois brilhos menores) em branco num tile arredondado rosa (raio 22%).

## Arquivos
| arquivo | o que é |
|---|---|
| `simbolo.svg` | tile 100×100, só `rect` + `path` |
| `logo.svg` | lockup horizontal POSITIVO (fundo claro): tile + "beleza" em `#1d1d1f` |
| `logo-negativo.svg` | lockup NEGATIVO (fundo escuro): tile `#F472B6` com brilho `#831843` + "beleza" branco |
| `logo.png` | tile 128 px |
| `favicon-32.png`, `favicon.ico` (16/32/48), `apple-touch-icon.png` (180), `icone-512.png` | ícones (cópias na raiz do site: `/favicon.ico`, `/favicon-32.png`, `/apple-touch-icon.png`) |
| `logo-relatorio.png` | lockup positivo, 1200 px de largura, transparente |
| `logo-relatorio-negativo.png` | lockup negativo, 1200 px, transparente |

**md5 (positivo ≠ negativo, conferido — armadilha §7.7 item 10 do ROADMAP_multi_produto):**
- `logo-relatorio.png` → `f0387bc86be46531dd085dd050f0d011`
- `logo-relatorio-negativo.png` → `5fe668e8165774d20a479564afe2e9d9`

## Cores (tokens do BRIEF — não renomear)
| token | hex | uso |
|---|---|---|
| `--cor` | `#BE185D` | rosa profundo: tile, botões, links, números |
| `--cor-escura` | `#831843` | hover, texto miúdo, brilho do negativo |
| `--cor-clara` | `#FCE7F3` | fundo de destaque, selos |
| `--acento-negativo` | `#F472B6` | acento/texto em fundo escuro, tile do negativo |
| `--tinta` | `#1d1d1f` | texto e wordmark positivo |
| `--fundo` / `--fundo-alt` | `#ffffff` / `#FFF7FB` | superfícies |

## Contraste medido (WCAG 2.x, fórmula de luminância relativa)
| par | razão | veredito |
|---|---|---|
| `#BE185D` sobre `#ffffff` (e branco sobre rosa, botão) | **6,04:1** | AA texto normal ✅ |
| `#BE185D` sobre `#FFF7FB` | 5,74:1 | AA ✅ |
| `#BE185D` sobre `#FCE7F3` | 5,14:1 | AA ✅ |
| `#831843` sobre `#ffffff` | 9,65:1 | AAA ✅ |
| `#831843` sobre `#FCE7F3` | 8,21:1 | AAA ✅ |
| `#F472B6` sobre `#1d1d1f` | 6,35:1 | AA ✅ |
| `#F472B6` sobre `#000000` | 7,93:1 | AAA ✅ |
| `#1d1d1f` sobre `#ffffff` | 16,83:1 | AAA ✅ |
| `#5f5f66` (texto secundário) sobre `#ffffff` / `#FFF7FB` | 6,33:1 / 6,02:1 | AA ✅ |
| brilho `#831843` sobre tile `#F472B6` (negativo) | 3,64:1 | ≥ 3:1 gráfico ✅ (não é texto) |
| botão WhatsApp: branco sobre `#107C41` | 5,2:1 | AA ✅ (o `#128C4B` dava 4,30 e reprovava) |

## Trocar a marca (logo provisório — o dono escolhe entre propostas)

A marca é isolada aqui. O resto do site só **referencia** arquivos desta pasta:
- cabeçalho e rodapé: `logo.svg` (lockup) · avatar da demo e chamada do hero: `simbolo.svg`
- favicons/ícones: `favicon.ico`, `favicon-32.png`, `apple-touch-icon.png`, `icone-512.png`
  (as cópias exigidas na raiz do host — `/favicon.ico` etc. — saem do `tools/gen_marca.py`)
- JSON-LD `logo`: `logo.png` · cores: **`tokens.css`** (único lugar com o hex da marca)
- `og.jpg` (em `/s/img/`) é só foto, sem logo — não precisa trocar.

Para trocar: substitua os arquivos (mesmos nomes) e os valores de `tokens.css`. Única exceção que
o HTML/JSON não deixa ser variável: `theme-color` no `<head>` do `index.html` e no `manifest.json`
— troque o hex nos dois (o `seo.py` avisa se divergirem do `--cor` do `tokens.css`).
