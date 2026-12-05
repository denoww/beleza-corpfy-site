#!/usr/bin/env python3
"""Recorta e otimiza as fotos vencedoras do julgamento (s/img/JULGAMENTO.md) para s/img/.

    python3 tools/otimizar_fotos.py <pasta-dos-originais>

Saída: <nome>.webp + <nome>.jpg (fallback), cada um <= 250 KB. Os recortes vêm do juiz:
os recortes tiram o que o juiz eliminaria (monitor, frasco com rótulo).
"""
import sys
from pathlib import Path
from PIL import Image

ORIG = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
OUT = Path(__file__).resolve().parents[1] / 's' / 'img'
LIMITE = 250 * 1024
SALAO, SALAO_CAIXA = 'v4salao_4.jpg', (0.0, 0.06, 1.0, 0.82)  # juiz: v4salao_4, 7/10

# nome_saida: (arquivo_original, caixa (x0,y0,x1,y1) em fração ou None, largura final)
FOTOS = {
    # rodada PREMIUM (04/12/2026, fotos v2/v3/v4 de fotos/gerar_v2.py, juiz em s/img/JULGAMENTO.md)
    'hero-4x5':      ('v2hero_3.jpg',         (0.0145, 0.0, 0.9855, 1.0), 1000),   # 4:5
    'hero':          ('v2hero_3.jpg',         (0.0, 0.08, 1.0, 0.543), 1200),      # 16:9 (poster do vídeo)
    'profissional':  ('v2profissional_2.jpg', (0.28, 0.0, 0.828, 1.0), 1000),      # 4:5, sem os frascos da direita
    'recepcao':      ('v2recepcao_3.jpg',     (0.346, 0.0, 0.894, 1.0), 1000),     # 4:5, sem monitor/teclado da esquerda
    'consultorio':   ('v3consultorio_4.jpg',  (0.271, 0.0, 0.819, 1.0), 1000),     # 4:5, sem o monitor da esquerda
    'salao':         (SALAO,                  SALAO_CAIXA, 1600),                   # 21:9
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
    y0 = max(0, round(H * 0.45 - nh / 2))
    og = h.crop((0, y0, W, y0 + nh)).resize((1200, 630), Image.LANCZOS)
    og.save(OUT / 'og.jpg', 'JPEG', quality=84, optimize=True, progressive=True)
    print('og.jpg', (OUT / 'og.jpg').stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    main()
