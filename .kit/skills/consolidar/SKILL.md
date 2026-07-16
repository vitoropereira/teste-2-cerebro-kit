---
name: consolidar
description: >
  Promove capturas do inbox pra memória oficial, com diff review obrigatório.
  Ative quando o usuário disser "consolida o inbox", "promove as capturas", ou na
  rotina noturna. SÓ instale esta skill se o cérebro tiver time (existe inbox/).
---

# consolidar

## O que faz

Lê as capturas do `inbox/`, classifica, e promove o que estiver maduro pro canônico.

## ⚠️ A regra que não se negocia

> **Robô nunca escreve em canônico sem diff review.**

No cérebro real da Pixel, uma consolidação automática **escreveu uma captura de inbox
por cima do MAPA raiz** — o ponto de entrada do cérebro inteiro. Ninguém percebeu por
**5 dias**. O repo seguiu commitando normalmente.

Por isso: você **propõe** o diff. Um humano **aprova**. Só então vai pra canônico.

O auditor **falha** (`robo-sem-review`) se um commit de robô, fora de merge, tocou canônico.

## Quando usar

Só existe se o cérebro tem `inbox/` — ou seja, se há time. **Cérebro solo não tem
inbox, não tem visitante, e não tem consolidação.** Escreve direto no canônico.

## Passo a passo

1. **Liste as capturas** de `cerebro/inbox/*/`, ignorando `privado/`.

2. **Rejeite o que não tem sidecar.** Sem `.meta.yaml`, não promove. É o enforcement
   que faz o sidecar sobreviver — se você abrir exceção uma vez, o ritual morre.

3. **Classifique cada captura** pelo `maturidade` do sidecar:
   - `cru` → fica no inbox. Ainda não é hora.
   - `draft` → fica no inbox, mas sinalize ao autor o que falta.
   - `pronto-para-canonico` → candidata a promoção.

4. **Aplique os 3 gatilhos de novo.** Se algum disparar, **não promova** — sinalize a
   um sócio. (Dinheiro nominal · pessoa específica · peso jurídico.)

5. **Monte o diff e PARE.** Apresente ao humano:
   ```
   Proposta de consolidação — 3 capturas

   1. inbox/vitor/2026-07-12-trend-escala.md
      → areas/marketing/contexto/pautas.md  (append)
   2. inbox/beatriz/2026-07-11-objecao-preco.md
      → areas/vendas/contexto/objecoes.md   (append)
   3. inbox/vitor/2026-07-10-salario-ana.md
      → 🚫 GATILHO 1 (dinheiro nominal). Não promovido. Avise um sócio.

   Aprovar? [s/n/item-a-item]
   ```

6. **Só com aprovação**, aplique — via branch e PR, nunca direto na `main`:
   ```bash
   git checkout -b consolidacao/$(date +%F)
   # ... aplica as promoções aprovadas
   python3 .kit/bin/gerar_mapa.py
   python3 .kit/bin/gerar_index.py
   python3 .kit/bin/auditar.py
   git add cerebro/ && git commit -m "consolidação: {data}"
   ```

7. **Arquive o que foi promovido** em `inbox/{slug}/_historico/{AAAA-MM-DD}/`.

## Output esperado

```
✓ 2 capturas promovidas (via PR #12)
⏸ 1 captura retida — gatilho 1 (dinheiro nominal)
✓ Mapas e índices regenerados
✓ Auditoria: cérebro saudável
```

## Notas

- Nunca `git add .` nem `git add -A`.
- `privado/` é ignorado. Sempre. Privado nunca vira canônico.
- Se a consolidação está prestes a **sobrescrever** um arquivo canônico existente (em
  vez de acrescentar), **pare e pergunte**. Foi exatamente aí que o MAPA raiz morreu.
