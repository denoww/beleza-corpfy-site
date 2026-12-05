# Julgamento das fotos — beleza.corpfy.com

## Rodada LOIRA (05/12/2026, 15h) — faixa `salao`, a que está no site

Pedido do Rodrigo (print do celular): trocar pela **loira de ~30, padrão Miss Universo**. Mesmo gerador e cena da
rodada MISS (`scratchpad/beleza/miss/gen_loira.py`, chave `d`, 6 seeds). Escolhida `miss-d_s1234567` (loira mel,
cetim champanhe, salão com cadeira e lustre ao fundo, rosto perto do centro: sobrevive ao recorte 4:3 do celular
em object-position 48%). Conferida em zoom: olhos, dentes e brinco sem defeito; mãos fora do quadro.

## Rodada MISS (05/12/2026) — faixa `salao` (21:9, acima da seção 03)

Pedido do Rodrigo (print do celular): trocar a ruiva + cliente por **uma mulher de ~30, beleza padrão
Miss Universo**. Gerador: Bedrock Stability `stable-image-ultra-v1:1` (us-west-2), `aspect_ratio` 21:9
nativo (1536×640), script `scratchpad/beleza/miss/gen.py`. ⚠️ O prompt é cortado em ~77 tokens:
descrição da PESSOA primeiro, cenário depois (na 1ª tentativa, com o cenário na frente, as três
variantes saíram iguais). 12 gerações (3 etnias × 4 seeds), 3 finalistas para o juiz cego:

| Candidata | Pessoa | Nota | Observação do juiz |
|---|---|---|---|
| **cand-2 (`miss-b`, seed 9120577)** — no site | negra, cachos longos, cetim bronze, perfil | **8,5** | a mais editorial e "quiet luxury"; sem defeito de IA; frascos sem rótulo; recorte 4:3 ok |
| cand-1 (`miss-a`, seed 4410983) | morena, cetim creme, olhando por cima do ombro | 8 | reserva sem defeito; sorriso com cara de banco de imagem |
| cand-3 (`miss-c`, seed 4410983) | ruiva, tricô branco | 5 | parede cinza e janelão industrial: café/loft, não salão |

## Rodada ELENCO ~30 ANOS (04/12/2026, 23h50) — a que está no site

Pedido do dono: todas as mulheres com ~30 anos, as mesmas pessoas do vídeo (ELENCO.md com seed).
Juiz por foto, pergunta "parecem ter ~30 e cara de rica?":

| Foto | Pessoa | Nota | Observação |
|---|---|---|---|
| hero-4x5 / hero / og | loira mel, dona | 8,5 / 8,5 / 8,0 | camisa de linho, mármore; pedaço de lustre no canto |
| salao (21:9) | ruiva + cliente | 8 | 1ª versão levou 5 (escova flutuando): regerada em 21:9 nativo, mesmo prompt + seed 2394723430, pente na mão |
| profissional | nipo-brasileira | 7 | avental de couro lembra barista; rótulos quase legíveis |
| recepcao | gestora negra | 8,5 | sem recorte |

Conjunto: **sim** — loira abre, ruiva tem a faixa, elenco variado e todas na casa dos 30.

## Rodada ELENCO (04/12/2026, noite) — substituída (elenco parecia mais velho)

Decisão do dono: o site usa **as mesmas pessoas do vídeo** (elenco variado de propósito, com destaque
para loira e ruiva, "quiet luxury"). Originais 1024×1024 e prompts em `scratchpad/beleza/ELENCO.md`
(Bedrock Stability Ultra; seed não fixada, por isso se usa o ARQUIVO, não se regera a pessoa).
Antes disso, duas tentativas de elenco próprio (v6–v9) foram descartadas por ordem do dono.

| Vaga | Pessoa do elenco | Nota | Juiz | Recorte (fração do original) |
|---|---|---|---|---|
| Hero 4:5 (+ hero 16:9 e og) | `loira-dona-cafe` — dona loira platinada, seda marfim, café | **8** | quiet luxury, mãos e reflexo coerentes; sorri para a câmera; cabelo lê platinado (~50 anos) | (0,10; 0; 0,90; 1) · 16:9 y 6–62% |
| Profissional 4:5 | `nipo-cabeleireira-celular` — nipo-brasileira de chanel, avental | **7,5** | crível, só o verso do celular | (0,13; 0; 0,93; 1) |
| Recepção 4:5 | `negra-gestora-preocupada` — gestora negra ao telefone no balcão | **6,5** | rica e bonita, mas pose de influencer e mais jovem que o descrito; passa no eliminatório | (0,20; 0; 1; 1) |
| Salão 21:9 | `ruiva-cabeleireira-e-senhora-grisalha` — ruiva secando cabelo de senhora 60+ | **7** | ruiva é o destaque do conjunto; recorte mostra o secador sem o espelho vazio | y 22–65% |

**Conjunto: sim, com ressalva** — branca, nipo, negra, ruiva e senhora 60+, nenhum grupo domina e a
ruiva se destaca. Ressalva: a loira lê como platinada/prateada (soma com a senhora grisalha) e três
vagas repetem blusa de seda creme. Sem homens (aceitável num salão feminino; o barbeiro do elenco
destoa do luxo). Fora do site: `trio-clientes-espera` (pose de catálogo) e `barbeiro-grisalho-…`.

## Rodada PREMIUM (04/12/2026) — substituída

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
