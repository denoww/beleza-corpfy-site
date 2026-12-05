#!/usr/bin/env python3
"""Gera a identidade da Fada em s/marca/ — marca "Asa-leque" (aprovada pelo Rodrigo em 05/12/2026,
proposta 5 da rodada de 10 logos; substituiu a "Gota de ouro").

    python3 tools/gen_marca.py

Conceito: três penas em leque — lê-se como asa de fada e como o leque de um escovado bem feito.
A palavra "fada" (minúscula) é TeX Gyre Adventor Regular (desde 05/12/2026; antes URW Gothic Book) convertida em curva (SVG só com path/rect, nada de
<text>; a fonte NÃO vai para o site). Licença da fonte: GUST Font License (GFL, livre, permite uso em logo); arquivo em
tools/fontes/ (fora do que o site serve), baixado do CTAN — ver s/marca/LEIA-ME.md.

Cores: SÓ da paleta do s/marca/tokens.css (lidas de lá, nada de hex novo aqui).

Ponto fraco da proposta, consertado aqui: a 16 e 32 px as três penas se misturavam e pareciam
folha/trigo. Por isso há um símbolo PEQUENO (2 penas mais largas, sem a pena mais clara, separadas
por um vão da cor do fundo): é ele que vai no favicon 16/32/48 e no avatar de 36 px da demo.
O símbolo completo (3 penas) fica de 64 px para cima (apple-touch 180, ícones 512, lockups).
"""
import hashlib, math, re, shutil, subprocess
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / 's' / 'marca'
FONTE = RAIZ / 'tools' / 'fontes' / 'texgyreadventor-regular.otf'

TOK = dict(re.findall(r'--([a-z0-9-]+):\s*(#[0-9A-Fa-f]{6})\b', (OUT / 'tokens.css').read_text()))
COR, TINTA, TINTA2 = TOK['cor'], TOK['tinta'], TOK['tinta-2']
NUDE, OURO_CLARO, CREME_ESC = TOK['cor-clara'], TOK['acento-negativo'], TOK['escuro-texto']

PALAVRA = 'fada'

POSITIVO = dict(pena=COR, nome=TINTA, sub=TINTA2, tile=NUDE)
NEGATIVO = dict(pena=OURO_CLARO, nome=CREME_ESC, sub=OURO_CLARO, tile=TINTA)


# ---------------------------------------------------------------- penas
def almond(p, t, w):
    """Pena de p (base) até t (ponta) com meia-largura w — a mesma curva da proposta."""
    (x1, y1), (x2, y2) = p, t
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * w, dx / L * w
    a = (x1 + dx * .3 + nx * 1.3, y1 + dy * .3 + ny * 1.3); b = (x1 + dx * .75 + nx, y1 + dy * .75 + ny)
    a2 = (x1 + dx * .3 - nx * 1.3, y1 + dy * .3 - ny * 1.3); b2 = (x1 + dx * .75 - nx, y1 + dy * .75 - ny)
    pts = [(x1, y1), a, b, (x2, y2), b2, a2, (x1, y1)]
    d = (f'M{x1:.2f},{y1:.2f}C{a[0]:.2f},{a[1]:.2f} {b[0]:.2f},{b[1]:.2f} {x2:.2f},{y2:.2f}'
         f'C{b2[0]:.2f},{b2[1]:.2f} {a2[0]:.2f},{a2[1]:.2f} {x1:.2f},{y1:.2f}Z')
    return d, pts


def _bez_bbox(pts):
    xs, ys = [], []
    for seg in (pts[0:4], pts[3:7]):
        for i in range(101):
            t = i / 100; m = 1 - t
            xs.append(m**3 * seg[0][0] + 3 * m * m * t * seg[1][0] + 3 * m * t * t * seg[2][0] + t**3 * seg[3][0])
            ys.append(m**3 * seg[0][1] + 3 * m * m * t * seg[1][1] + 3 * m * t * t * seg[2][1] + t**3 * seg[3][1])
    return min(xs), min(ys), max(xs), max(ys)


def penas(specs, piv):
    """[(d, opacidade)], bbox."""
    out, bb = [], [1e9, 1e9, -1e9, -1e9]
    for ang, L, w, op in specs:
        a = math.radians(ang)
        d, pts = almond(piv, (piv[0] + L * math.cos(a), piv[1] + L * math.sin(a)), w)
        x0, y0, x1, y1 = _bez_bbox(pts)
        bb = [min(bb[0], x0), min(bb[1], y0), max(bb[2], x1), max(bb[3], y1)]
        out.append((d, op))
    return out, bb


# lockup (sem tile) e símbolo completo (no tile) — geometria da proposta aprovada
PENAS_LOCKUP = penas(((-40, 76, 9.5, 1.0), (-15, 66, 9, .72), (10, 54, 8.5, .46)), (16, 66))
PENAS_SIMBOLO = penas(((-42, 78, 11, 1.0), (-15, 68, 10.5, .74), (11, 54, 10, .5)), (16, 68))
# símbolo PEQUENO: 2 penas mais largas e ASSIMÉTRICAS (bojo do lado de fora, lado de dentro quase
# reto, ponta curvando para dentro — é o que faz ler "asa" e não "folha/trigo" a 16 px), sem a
# terceira (a mais clara). A de cima vai por cima da de baixo com um contorno da cor do tile, que
# abre um vão nítido entre as duas.
def pena_assim(p, ang, L, w, kin, kout, curva, com_pts=False):
    a = math.radians(ang)
    dx, dy = L * math.cos(a), L * math.sin(a)
    nx, ny = -dy / L, dx / L
    x1, y1 = p
    x2, y2 = x1 + dx + nx * curva * L, y1 + dy + ny * curva * L
    ddx, ddy = x2 - x1, y2 - y1
    P = lambda f, k: (x1 + ddx * f + nx * w * k, y1 + ddy * f + ny * w * k)
    a1, b1 = P(.3, 1.3 * kin), P(.75, 1.0 * kin)
    a2, b2 = P(.3, -1.3 * kout), P(.75, -1.0 * kout)
    d = (f'M{x1:.2f},{y1:.2f}C{a1[0]:.2f},{a1[1]:.2f} {b1[0]:.2f},{b1[1]:.2f} {x2:.2f},{y2:.2f}'
         f'C{b2[0]:.2f},{b2[1]:.2f} {a2[0]:.2f},{a2[1]:.2f} {x1:.2f},{y1:.2f}Z')
    return (d, [(x1, y1), a1, b1, (x2, y2), b2, a2, (x1, y1)]) if com_pts else d


PENAS_PEQUENO = ([(pena_assim((12, 76), -52, 86, 16, .5, 1.6, .1), 1.0),
                  (pena_assim((12, 76), -5, 70, 14, .5, 1.5, .1), .55)], None)


def g_penas(pp, cor, dx=0.0, dy=0.0, vao=None):
    s = ''
    lista = pp[0]
    if vao:   # desenha de trás pra frente: a de baixo primeiro, a de cima com vão por cima
        lista = list(reversed(lista))
    for d, op in lista:
        st = f' stroke="{vao[0]}" stroke-width="{vao[1]}" stroke-linejoin="round" paint-order="stroke"' if (vao and op == 1.0) else ''
        s += f'<path fill="{cor}" fill-opacity="{op}"{st} d="{d}"/>'
    return f'<g transform="translate({dx:.2f} {dy:.2f})">{s}</g>' if (dx or dy) else s


def tile(cor):
    return f'<rect width="100" height="100" rx="24" fill="{cor}"/>'


# ---------------------------------------------------------------- texto em curva
_f = None
def texto(t, tamanho, tracking=0.0):
    """(d, bbox, avanço) com baseline em y=0."""
    global _f
    if _f is None:
        _f = TTFont(FONTE)
    f = _f; esc = tamanho / f['head'].unitsPerEm
    cmap = f.getBestCmap(); gs = f.getGlyphSet(); hm = f['hmtx']
    pen = SVGPathPen(gs); bp = BoundsPen(gs); x = 0.0
    for i, ch in enumerate(t):
        g = cmap[ord(ch)]
        tr = (esc, 0, 0, -esc, x, 0)
        if ch != ' ':
            gs[g].draw(TransformPen(pen, tr)); gs[g].draw(TransformPen(bp, tr))
        x += hm[g][0] * esc + (tracking * tamanho if i < len(t) - 1 else 0)
    return pen.getCommands(), bp.bounds, x


def svg(vb, corpo, w=None, h=None):
    x0, y0, W, H = vb
    wh = f' width="{w:.0f}" height="{h:.0f}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}"{wh}>'
            f'<title>Fada</title>{corpo}</svg>\n')


def lockup(p, com_sub=False):
    """Penas + "fada" (+ "por corpfy"). viewBox JUSTO (sem margem transparente: a logo não fica
    minúscula no <img>)."""
    pp = PENAS_LOCKUP; mb = pp[1]
    gap = 24
    d1, b1, _ = texto(PALAVRA, 76, -0.01)
    mc = (mb[1] + mb[3]) / 2                       # centro vertical das penas
    tx = mb[2] + gap - b1[0]
    if not com_sub:
        ty = mc - (b1[1] + b1[3]) / 2
        corpo = g_penas(pp, p['pena']) + f'<path fill="{p["nome"]}" transform="translate({tx:.2f} {ty:.2f})" d="{d1}"/>'
        x1 = tx + b1[2]
        y0, y1 = min(mb[1], ty + b1[1]), max(mb[3], ty + b1[3])
    else:
        d2, b2, _ = texto('por corpfy', 25, 0.02)
        entre = 14                                  # da linha de base de "fada" ao topo de "por corpfy"
        alto = (b1[3] - b1[1]) + entre + (b2[3] - b2[1])
        top = mc - alto / 2
        ty1 = top - b1[1]
        ty2 = ty1 + b1[3] + entre - b2[1]
        tx2 = tx + b1[0] - b2[0] + 1
        corpo = (g_penas(pp, p['pena'])
                 + f'<path fill="{p["nome"]}" transform="translate({tx:.2f} {ty1:.2f})" d="{d1}"/>'
                 + f'<path fill="{p["sub"]}" transform="translate({tx2:.2f} {ty2:.2f})" d="{d2}"/>')
        x1 = max(tx + b1[2], tx2 + b2[2])
        y0, y1 = min(mb[1], top), max(mb[3], ty2 + b2[3])
    pad = 1.5
    vb = (mb[0] - pad, y0 - pad, x1 - mb[0] + 2 * pad, y1 - y0 + 2 * pad)
    return svg(vb, corpo, vb[2], vb[3])


def simbolo(p, pequeno=False):
    if pequeno:
        corpo = tile(p['tile']) + g_penas(PENAS_PEQUENO, p['pena'], vao=(p['tile'], 7))
    else:
        corpo = tile(p['tile']) + g_penas(PENAS_SIMBOLO, p['pena'])
    return svg((0, 0, 100, 100), corpo, 100, 100)


# ---------------------------------------------------------------- ornamento CSS (--pena)
def pena_css():
    """Uma pena do símbolo pequeno, em pé: ornamento (fio — pena — fio), marcador de lista,
    marca-d'água da faixa escura e papel de parede do chat (variável --pena dos CSS)."""
    d, pts = pena_assim((14, 80), -62, 80, 14, .5, 1.6, .1, com_pts=True)
    x0, y0, x1, y1 = _bez_bbox(pts)
    X0, Y0 = math.floor(x0), math.floor(y0)
    vb = f'{X0} {Y0} {math.ceil(x1) - X0} {math.ceil(y1) - Y0}'
    return vb, d


def png(svg_path, png_path, largura):
    subprocess.run(['inkscape', str(svg_path), '--export-type=png', f'--export-filename={png_path}',
                    f'--export-width={largura}'], check=True, capture_output=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    # positivo: penas bronze no tile nude (avatar grande, logo.png do JSON-LD)
    (OUT / 'simbolo.svg').write_text(simbolo(POSITIVO))
    (OUT / 'simbolo-pequeno.svg').write_text(simbolo(POSITIVO, pequeno=True))
    # ícone: INVERTIDO — dourado claro no tile escuro (o símbolo da proposta aprovada)
    (OUT / 'simbolo-icone.svg').write_text(simbolo(NEGATIVO))
    (OUT / 'simbolo-icone-pequeno.svg').write_text(simbolo(NEGATIVO, pequeno=True))
    (OUT / 'logo.svg').write_text(lockup(POSITIVO, com_sub=True))
    (OUT / 'logo-negativo.svg').write_text(lockup(NEGATIVO, com_sub=True))     # fundo transparente
    (OUT / 'logo-nome.svg').write_text(lockup(POSITIVO))                       # topo e rodapé do site
    (OUT / 'logo-nome-negativo.svg').write_text(lockup(NEGATIVO))
    png(OUT / 'simbolo.svg', OUT / 'logo.png', 256)
    png(OUT / 'simbolo-icone-pequeno.svg', OUT / 'favicon-32.png', 32)
    png(OUT / 'simbolo-icone.svg', OUT / 'apple-touch-icon.png', 180)
    png(OUT / 'simbolo-icone.svg', OUT / 'icone-512.png', 512)
    png(OUT / 'logo.svg', OUT / 'logo-relatorio.png', 1200)
    png(OUT / 'logo-negativo.svg', OUT / 'logo-relatorio-negativo.png', 1200)
    from PIL import Image
    # favicon.ico: 16/32/48 do símbolo PEQUENO (cada tamanho renderizado direto, sem reamostrar)
    tam = []
    for n in (16, 32, 48):
        png(OUT / 'simbolo-icone-pequeno.svg', OUT / f'_ico{n}.png', n)
        tam.append(Image.open(OUT / f'_ico{n}.png').convert('RGBA'))
    tam[-1].save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)], append_images=tam[:-1])
    for n in (16, 32, 48):
        (OUT / f'_ico{n}.png').unlink()
    # ícone "maskable" do manifest: fundo escuro sangrando até a borda e o símbolo dentro da zona
    # segura de 80% (o Android recorta em círculo/squircle sem cortar as penas)
    m = Image.new('RGBA', (512, 512), TINTA)
    png(OUT / 'simbolo-icone.svg', OUT / '_icone_mask.png', 340)
    ic = Image.open(OUT / '_icone_mask.png').convert('RGBA')
    m.alpha_composite(ic, ((512 - ic.width) // 2, (512 - ic.height) // 2))
    m.convert('RGB').save(OUT / 'icone-maskable-512.png', optimize=True)
    (OUT / '_icone_mask.png').unlink()
    for n in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png'):
        shutil.copy(OUT / n, RAIZ / n)          # cópias exigidas na RAIZ do host
    vb, d = pena_css()
    print('--pena viewBox', vb, '\n', d)
    for n in ('logo-relatorio.png', 'logo-relatorio-negativo.png'):
        print(n, hashlib.md5((OUT / n).read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
