#!/usr/bin/env python3
"""Gera a identidade do beleza em s/marca/ — SVG só com path/rect (wordmark convertido em
curva a partir do Inter 600) e os PNG derivados (via Inkscape).

    python3 tools/gen_marca.py

Gramática das irmãs .app: tile arredondado + wordmark Inter 600, tracking -0,02em.
Símbolo: o brilho da Fada (estrela de 4 pontas + brilho menor) em branco no tile rosa.
"""
import hashlib, io, subprocess, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / 's' / 'marca'
FONTE = Path.home() / 'workspace/baterponto/assets/fonts/Inter.ttf'

COR = '#BE185D'        # --cor (texto/tile no branco)
COR_NEG = '#F472B6'    # --acento-negativo (no fundo escuro)
TINTA = '#1d1d1f'

# brilho da Fada no quadrado 100x100
BRILHO = ('M50 17C52.6 38.5 58.5 44.6 80 47.5 58.5 50.4 52.6 56.5 50 78 47.4 56.5 41.5 50.4 20 47.5 41.5 44.6 47.4 38.5 50 17Z'
          'M75 16C76 23.2 78 25.2 84.5 26.2 78 27.2 76 29.2 75 36.4 74 29.2 72 27.2 65.5 26.2 72 25.2 74 23.2 75 16Z'
          'M29 66C29.7 71 31 72.4 35.5 73 31 73.6 29.7 75 29 80 28.3 75 27 73.6 22.5 73 27 72.4 28.3 71 29 66Z')

def tile(x=0, y=0, s=100, cor=COR, brilho='#fff'):
    k = s / 100
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{22*k:.2f}" fill="{cor}"/>'
            f'<path transform="translate({x} {y}) scale({k:.4f})" fill="{brilho}" d="{BRILHO}"/>')

def wordmark(texto, tamanho, tracking=-0.02):
    f = TTFont(FONTE)
    f = instantiateVariableFont(f, {'wght': 600, 'opsz': 32}, inplace=False)
    upm = f['head'].unitsPerEm; esc = tamanho / upm
    cmap = f.getBestCmap(); gs = f.getGlyphSet(); hmtx = f['hmtx']
    x = 0; partes = []
    for ch in texto:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (esc, 0, 0, -esc, x, 0)))
        partes.append(pen.getCommands())
        x += hmtx[g][0] * esc + tracking * tamanho
    x -= tracking * tamanho
    asc = f['OS/2'].sCapHeight * esc  # altura de maiúscula ~ ascendente do "b"/"l"
    return ' '.join(partes), x, asc

def svg(w, h, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}">{corpo}</svg>\n')

def lockup(cor_nome, cor_tile, brilho='#fff'):
    T = 120  # tamanho da fonte em unidades do svg
    d, larg, asc = wordmark('beleza', T)
    s = 128; gap = 34
    # baseline: centraliza a altura x-height+ascendente no tile
    base = s / 2 + asc / 2
    corpo = tile(0, 0, s, cor_tile, brilho) + f'<path fill="{cor_nome}" transform="translate({s+gap} {base:.2f})" d="{d}"/>'
    return svg(s + gap + larg + 4, s, corpo)

def png(svg_path, png_path, largura):
    subprocess.run(['inkscape', str(svg_path), '--export-type=png', f'--export-filename={png_path}',
                    f'--export-width={largura}'], check=True, capture_output=True)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'simbolo.svg').write_text(svg(100, 100, tile()))
    (OUT / 'logo.svg').write_text(lockup(TINTA, COR))
    # negativo: nome branco, tile no acento claro com brilho na cor escura — difere do positivo de propósito
    (OUT / 'logo-negativo.svg').write_text(lockup('#ffffff', COR_NEG, '#831843'))
    png(OUT / 'simbolo.svg', OUT / 'logo.png', 128)
    png(OUT / 'simbolo.svg', OUT / 'favicon-32.png', 32)
    png(OUT / 'simbolo.svg', OUT / 'apple-touch-icon.png', 180)
    png(OUT / 'simbolo.svg', OUT / 'icone-512.png', 512)
    png(OUT / 'logo.svg', OUT / 'logo-relatorio.png', 1200)
    png(OUT / 'logo-negativo.svg', OUT / 'logo-relatorio-negativo.png', 1200)
    # favicon.ico (16/32/48) a partir do PNG grande
    from PIL import Image
    Image.open(OUT / 'icone-512.png').save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    # cópias exigidas na RAIZ do host (/favicon.ico etc.) — sempre derivadas daqui
    import shutil
    for n in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png'):
        shutil.copy(OUT / n, RAIZ / n)
    for n in ('logo-relatorio.png', 'logo-relatorio-negativo.png'):
        print(n, hashlib.md5((OUT / n).read_bytes()).hexdigest())

if __name__ == '__main__':
    main()
