# Julgamento das fotos — beleza.corpfy.com

## Rodada PREMIUM (04/12/2026) — a que está no site

Pedido do dono: site com cara de premium. Prompt-base: *editorial photograph for a luxury beauty
magazine, high-end Brazilian hair salon, warm natural window light, sand, cream, warm beige and
soft gold tones, brass details, travertine and light oak, shallow depth of field, medium format
film, quiet luxury*. Gerador: Bedrock Stability `stable-image-ultra-v1:1` (us-west-2), 4 candidatos
por vaga, `negative_prompt` contra texto, tela, logo, pose de stock, luz fria. Pessoas geradas por
IA: autorizado pelo dono. Script: `scratchpad/beleza/fotos/gerar_v2.py`.

⚠️ A palavra **"nude"** no prompt faz o filtro da Stability recusar TODOS os pedidos
(`Filter reason: prompt`) — use "sand/cream/warm beige".

Juiz: subagente com visão que não escreveu prompt nem copy. Eliminatório (≤3): texto/rótulo
legível, tela visível, mão/rosto/corpo deformado, reflexo incoerente, pose encarando a câmera.

| Vaga | Vencedor | Nota | Motivo do juiz | Outros (nota) | Recorte |
|---|---|---|---|---|---|
| Hero (4:5) | `v2hero_3` | **8** | olha para fora do quadro, serena, celular na mão; luz âmbar, camisa creme, balcão de mármore | 1 (2), 2 (4), 4 (3) — todas encarando a câmera | inteira (4:5) |
| Profissional | `v2profissional_2` | **8** | de perfil lendo o celular sem a tela aparecer; luz de janela, pincéis dourados | 1 (2), 3 (6, reflexo de outra pessoa), 4 (3) | 4:5, sem os frascos da direita |
| Recepção (troca da antiga 6/10) | `v2recepcao_3` | **7** | senhora negra de cabelo grisalho sorrindo no balcão; tons quentes e dourado | 1 (2, frasco com letras), 2 (3, cabelo deformado), 4 (5) | 4:5, sem monitor/teclado da esquerda |
| Salão (21:9) | `v4salao_4` (3ª geração) | **7** | cliente de perfil com a cabeleireira trabalhando; creme e dourado; rótulos ilegíveis | v2: vazias (≤6); v3: reflexos de gente que não está na sala (2–5); v4 1/2/3 = 5/2/2 | y 6%–82% |
| Consultório (4:5) | `v3consultorio_4` (2ª geração) | **7,5** | dentista e paciente conversando de perfil, máscara abaixada, fundo bege quente | v2 inteira ≤5 (fria, monitor, luva azul); v3 1/2/3 = 6,5/6/4 | x 27%–82% (tira o monitor) |

Recortes e otimização: `tools/otimizar_fotos.py` (webp + jpg ≤ 250 KB). `og.jpg` = faixa 1200×630
do hero; `hero.jpg` (16:9) é o poster do vídeo (TODO-VIDEO).

## Rodada 1 (04/12/2026, manhã) — substituída
Fotos "de bairro" (hero_2 8, profissional_2 8, salao_2 7, recepcao_2 6, consultorio2_1 8). Saíram
porque o dono pediu cara de premium; a recepção era o elo fraco (6/10, cara de banco de imagem).
