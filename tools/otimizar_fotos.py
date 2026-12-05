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
# rodada ELENCO ~30 ANOS (04/12/2026, 23h48): as MESMAS pessoas do vídeo, todas com ~30 — originais
# 1024x1024 com seed em scratchpad/beleza/elenco/ (ELENCO.md). Sem upscale: 1024 px é o maior original.
FOTOS = {
    'hero-4x5':      ('loira-mel-dona.jpg',                     (0.0, 0.0, 0.80, 1.0), 1024),     # 4:5
    'hero':          ('loira-mel-dona.jpg',                     (0.0, 0.0, 1.0, 0.5625), 1024),   # 16:9 (poster do vídeo e og)
    'profissional':  ('nipo-cabeleireira.jpg',                  (0.20, 0.0, 1.0, 1.0), 1024),     # 4:5
    'recepcao':      ('negra-gestora.jpg',                      (0.0, 0.0, 0.80, 1.0), 1024),     # 4:5
    # salão (05/12, pedido do Rodrigo): uma mulher ~30 "padrão Miss Universo", 21:9 nativo, seed 9120577 (juiz cego 8,5)
    # prompt em scratchpad/beleza/miss/gen.py, variante "b"
    'salao':         ('/tmp/claude-1000/s/085427065284/scratchpad/beleza/miss/miss-b_s9120577.jpg', None, 1536),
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
    y0 = max(0, round(H * 0.40 - nh / 2))
    og = h.crop((0, y0, W, y0 + nh)).resize((1200, 630), Image.LANCZOS)
    og.save(OUT / 'og.jpg', 'JPEG', quality=84, optimize=True, progressive=True)
    print('og.jpg', (OUT / 'og.jpg').stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    main()
