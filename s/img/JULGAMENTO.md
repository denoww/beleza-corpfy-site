# Julgamento das fotos — beleza.corpfy.com (04/12/2026)

Gerador: Bedrock Stability (`stable-image-ultra-v1:1` para hero, profissional, consultório e as
regerações; `stable-image-core-v1:1` para salão e recepção da 1ª rodada), região us-west-2.
Pessoas geradas por IA: **autorizado pelo dono** neste projeto. `negative_prompt` contra texto,
tela legível, logo, letreiro, bordado e cara de banco de imagem.

Juiz: subagente com visão (não escreveu prompt nem copy), rubrica do roteiro §7.1 passo 4c —
*vende/conversa com a vaga? parece foto de verdade? texto ou tela alucinada (eliminatório, ≤3)?
cara de stock?* + mãos/rostos e "parece Brasil de bairro, gente diversa". Duas rodadas: 20
candidatos na 1ª, 12 regerados na 2ª (recepção, consultório, salão). Só o vencedor de cada vaga
entra no site.

| Vaga | Vencedor (original) | Nota | Motivo do juiz | Concorrentes (nota) |
|---|---|---|---|---|
| Hero — gestora olhando o celular, aliviada | `hero_2.jpg` | **8** | Olha o celular e sorri de leve, "parece que o problema se resolveu"; mulher madura, salão real, mãos ok. Bilhetes com letra falsa no canto inferior direito → **cortados** no recorte (8% de baixo) | hero_1 (4, pose pra câmera), hero_3 (3, tela acesa), hero_4 (3, tela acesa e sorriso de stock) |
| Profissional recebendo a oferta | `profissional_2.jpg` | **8** | Unhas feitas (lê como manicure), sorriso discreto para o celular, mãos corretas, nenhum texto relevante | 1 (6, microtexto nos frascos), 3 (3, cartaz com texto), 4 (3, "UM" legível nos frascos) |
| Salão cheio | `salao_2.jpg` | **7** | Salão popular real, muitas cadeiras, gente diversa, sem texto legível. Ressalva: reflexo levemente incoerente no espelho da direita | salao_1 (5), salao_3 (2, letreiro), salao_4 (4, estampa com letras); 2ª rodada inteira ≤ 3 (tom errado, pose) |
| Recepção | `recepcao_2.jpg` | **6** (no limite) | Limpa, sem bordado; papéis só com traços. Ressalva: um pouco de cara de banco de imagem e pouca diversidade de tom de pele | 1ª rodada: 1/3/4 = 3 (bordado legível); 2ª rodada: 2–3 (letreiros, monitor com marca, bordado inventado) |
| Consultório odontológico | `consultorio2_1.jpg` | **8** | Paciente pardo sorrindo, dentista em primeiro plano, janela com telhado de bairro; calorosa, sem texto | consultorio_3 (6, fria/europeia), consultorio_1/4 (2, tela com texto, paciente de máscara), 2ª rodada 2/3/4 = 5/2/4 |

Uso no site: `hero` (16:9) e `hero-celular` (4:5) no topo; `profissional` no destaque da Fada;
`salao` na seção de dores; `recepcao` em "Sempre passa para uma pessoa"; `consultorio` no bloco
modular de consultório. `og.jpg` = recorte 1200×630 do hero.

⚠️ Recepção é o elo fraco (6). Se for regerar: "camiseta lisa sem logo, frascos sem rótulo,
parede sem placas, recepcionista preta atendendo uma senhora" — a `recepcao2_1` com camiseta lisa
o juiz daria 8.

Recortes e otimização: `tools/otimizar_fotos.py` (webp + jpg de fallback, ≤ 250 KB cada).
