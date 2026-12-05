#!/usr/bin/env python3
"""Recorta e otimiza as fotos vencedoras do julgamento (s/img/JULGAMENTO.md) para s/img/.

    python3 tools/otimizar_fotos.py <pasta-dos-originais>

Saída: <nome>.webp + <nome>.jpg (fallback), cada um <= 250 KB. Os recortes vêm do juiz:
o hero corta os 8% de baixo (bilhetes com letra falsa no canto inferior direito).
"""
import sys
from pathlib import Path
from PIL import Image

ORIG = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
OUT = Path(__file__).resolve().parents[1] / 's' / 'img'
LIMITE = 250 * 1024

# nome_saida: (arquivo_original, caixa (x0,y0,x1,y1) em fração ou None, largura final)
FOTOS = {
    'hero':          ('hero_2.jpg',          (0.03, 0.0, 0.958, 0.914), 1600),  # 16:9 sem os bilhetes
    'hero-4x5':      ('hero_2.jpg',          (0.352, 0.0, 0.768, 0.911), 900),  # 4:5 rosto + celular (desktop)
    'profissional':  ('profissional_2.jpg',  None, 1200),
    'salao':         ('salao_2.jpg',         None, 1400),
    'recepcao':      ('recepcao_2.jpg',      None, 1200),
    'consultorio':   ('consultorio2_1.jpg',  None, 1200),
}

def salvar(img, nome):
    for fmt, ext in (('WEBP', 'webp'), ('JPEG', 'jpg')):
        q = 82
        while True:
            p = OUT / f'{nome}.{ext}'
            kw = dict(quality=q, optimize=True)
            if fmt == 'JPEG':
                kw['progressive'] = True
            else:
                kw['method'] = 6
            img.save(p, fmt, **kw)
            if p.stat().st_size <= LIMITE or q <= 50:
                break
            q -= 6
        print(f'{p.name}: {img.size[0]}x{img.size[1]} q{q} {p.stat().st_size//1024} KB')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for nome, (arq, caixa, larg) in FOTOS.items():
        img = Image.open(ORIG / arq).convert('RGB')
        if caixa:
            W, H = img.size
            img = img.crop((round(caixa[0]*W), round(caixa[1]*H), round(caixa[2]*W), round(caixa[3]*H)))
        if img.size[0] > larg:
            img = img.resize((larg, round(img.size[1] * larg / img.size[0])), Image.LANCZOS)
        salvar(img, nome)
    # imagem de compartilhamento 1200x630 a partir do hero
    h = Image.open(OUT / 'hero.jpg')
    alvo = 1200 / 630
    W, H = h.size
    nh = round(W / alvo)
    y0 = max(0, round(H * 0.38 - nh / 2))
    og = h.crop((0, y0, W, y0 + nh)).resize((1200, 630), Image.LANCZOS)
    og.save(OUT / 'og.jpg', 'JPEG', quality=84, optimize=True, progressive=True)
    print('og.jpg', (OUT / 'og.jpg').stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    main()
