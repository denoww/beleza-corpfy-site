#!/usr/bin/env python3
"""Gera a identidade da Fada em s/marca/ — marca final "Gota de ouro" (escolhida pelo dono em
04/12/2026, proposta do artista). Em 05/12/2026 a marca "beleza" passou a se chamar **Fada** (a
marca É o robô): o símbolo não mudou, só a palavra do lockup ("fada", minúscula, mesma fonte e cor).
SVG só com path/rect (nada de <text>: "fada" e "por corpfy" viram curva a partir do Inter 600) e os
PNG derivados (via Inkscape).

    python3 tools/gen_marca.py

Conceito: a gota (tintura, cuidado, perfume) carrega uma estrela vazada — luxo silencioso em
nude e dourado, o brilho fica no detalhe.

Ponto fraco da proposta, consertado aqui: o dourado #B98228 no tile nude #F5EBE3 dá 2,84:1 e
some a 16–32 px. Por isso há DOIS símbolos:
  - simbolo.svg (positivo, para o site): gota em dourado escuro #9A6A22 no nude — 4,01:1;
  - simbolo-icone.svg (favicon e ícones): INVERTIDO — gota dourado-claro #E6C273 no tile bronze
    escuro #2E1C16 — 9,53:1. Conferido a 16 e 32 px no PNG.
"""
import hashlib, shutil, subprocess
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / 's' / 'marca'
FONTE = Path.home() / 'workspace/baterponto/assets/fonts/Inter.ttf'

NUDE = '#F5EBE3'
BRONZE = '#2E1C16'
PALAVRA = 'fada'                                 # era 'beleza' até 05/12/2026
NOME, SUB = '#4A2C22', '#7A5236'                 # positivo
NOME_NEG, SUB_NEG = '#F5EBE3', '#D4A64A'         # negativo

# geometria do artista, no quadrado 100x100
GOTA = 'M50 12C50 12 22 44 22 62A28 28 0 0 0 78 62C78 44 50 12 50 12Z'
SOMBRA = 'M50 12C50 12 22 44 22 62A28 28 0 0 0 50 90Z'
ESTRELA = 'M50 47 Q50 62 65 62 Q50 62 50 77 Q50 62 35 62 Q50 62 50 47Z'

PALETAS = {
    'positivo': dict(tile=NUDE, gota='#9A6A22', sombra='#7A4E12', estrela=NUDE),
    'icone':    dict(tile=BRONZE, gota='#E6C273', sombra='#B8862B', estrela=BRONZE),
    'negativo': dict(tile=BRONZE, gota='#E6C273', sombra='#B8862B', estrela=BRONZE),
}


def simbolo(x, y, s, p):
    k = s / 100
    return (f'<g transform="translate({x} {y}) scale({k:.4f})">'
            f'<rect width="100" height="100" rx="24" fill="{p["tile"]}"/>'
            f'<path d="{GOTA}" fill="{p["gota"]}"/>'
            f'<path d="{SOMBRA}" fill="{p["sombra"]}" opacity="0.35"/>'
            f'<path d="{ESTRELA}" fill="{p["estrela"]}"/></g>')


_fonte = None
def texto(t, tamanho, tracking):
    global _fonte
    if _fonte is None:
        _fonte = instantiateVariableFont(TTFont(FONTE), {'wght': 600, 'opsz': 32}, inplace=False)
    f = _fonte
    esc = tamanho / f['head'].unitsPerEm
    cmap = f.getBestCmap(); gs = f.getGlyphSet(); hmtx = f['hmtx']
    x = 0; partes = []
    for ch in t:
        g = cmap[ord(ch)]
        if ch != ' ':
            pen = SVGPathPen(gs)
            gs[g].draw(TransformPen(pen, (esc, 0, 0, -esc, x, 0)))
            partes.append(pen.getCommands())
        x += hmtx[g][0] * esc + tracking * tamanho
    return ' '.join(partes), x - tracking * tamanho


def svg(w, h, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}">{corpo}</svg>\n')


def lockup(p, cor_nome, cor_sub, com_sub=True):
    s = 100; gap = 24
    d1, l1 = texto(PALAVRA, 62, -0.02)
    if com_sub:
        d2, l2 = texto('por corpfy', 21, 0.01)
        base1, base2 = 58, 88
        corpo = (simbolo(0, 0, s, p)
                 + f'<path fill="{cor_nome}" transform="translate({s+gap} {base1})" d="{d1}"/>'
                 + f'<path fill="{cor_sub}" transform="translate({s+gap+2} {base2})" d="{d2}"/>')
        return svg(s + gap + max(l1, l2) + 4, s, corpo)
    corpo = simbolo(0, 0, s, p) + f'<path fill="{cor_nome}" transform="translate({s+gap} 70)" d="{d1}"/>'
    return svg(s + gap + l1 + 4, s, corpo)


def png(svg_path, png_path, largura):
    subprocess.run(['inkscape', str(svg_path), '--export-type=png', f'--export-filename={png_path}',
                    f'--export-width={largura}'], check=True, capture_output=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'simbolo.svg').write_text(svg(100, 100, simbolo(0, 0, 100, PALETAS['positivo'])))
    (OUT / 'simbolo-icone.svg').write_text(svg(100, 100, simbolo(0, 0, 100, PALETAS['icone'])))
    (OUT / 'logo.svg').write_text(lockup(PALETAS['positivo'], NOME, SUB))
    # negativo: SEM retângulo de fundo (transparente), para pôr sobre a faixa escura do site
    (OUT / 'logo-negativo.svg').write_text(lockup(PALETAS['negativo'], NOME_NEG, SUB_NEG))
    # só símbolo + "fada": topo do site (o "por corpfy" a 28 px de altura ficaria ilegível)
    (OUT / 'logo-nome.svg').write_text(lockup(PALETAS['positivo'], NOME, SUB, com_sub=False))
    (OUT / 'logo-nome-negativo.svg').write_text(lockup(PALETAS['negativo'], NOME_NEG, SUB_NEG, com_sub=False))
    png(OUT / 'simbolo.svg', OUT / 'logo.png', 128)
    png(OUT / 'simbolo-icone.svg', OUT / 'favicon-32.png', 32)
    png(OUT / 'simbolo-icone.svg', OUT / 'apple-touch-icon.png', 180)
    png(OUT / 'simbolo-icone.svg', OUT / 'icone-512.png', 512)
    png(OUT / 'logo.svg', OUT / 'logo-relatorio.png', 1200)
    png(OUT / 'logo-negativo.svg', OUT / 'logo-relatorio-negativo.png', 1200)
    from PIL import Image
    Image.open(OUT / 'icone-512.png').save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    # ícone "maskable" do manifest: fundo bronze sangrando até a borda e o símbolo dentro da zona
    # segura de 80% (o Android recorta em círculo/squircle sem cortar a gota)
    m = Image.new('RGBA', (512, 512), BRONZE)
    png(OUT / 'simbolo-icone.svg', OUT / '_icone_mask.png', 340)
    ic = Image.open(OUT / '_icone_mask.png').convert('RGBA')
    m.alpha_composite(ic, ((512 - ic.width) // 2, (512 - ic.height) // 2))
    m.convert('RGB').save(OUT / 'icone-maskable-512.png', optimize=True)
    (OUT / '_icone_mask.png').unlink()
    for n in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png'):
        shutil.copy(OUT / n, RAIZ / n)          # cópias exigidas na RAIZ do host
    for n in ('logo-relatorio.png', 'logo-relatorio-negativo.png'):
        print(n, hashlib.md5((OUT / n).read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
