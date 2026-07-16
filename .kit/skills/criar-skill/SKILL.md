---
name: criar-skill
description: >
  Transforma uma execução REAL em skill permanente. Ative quando o usuário disser
  "transforma isso em skill", "vira skill", "automatiza isso", ou ao terminar uma
  tarefa que ele já fez mais de uma vez.
---

# criar-skill

## O que faz

Empacota algo que **acabou de ser feito de verdade** numa skill reutilizável.

## Quando usar

**A regra dura: skill nasce de execução real, nunca de imaginação.**

Se o usuário nunca executou a tarefa junto com você, **não crie a skill**. Faça a
tarefa primeiro, na mão, errando e corrigindo. Só depois empacote. Skill inventada a
partir de uma descrição é skill fantasma: plausível, nunca testada, e quebra a
confiança na primeira vez que falha.

Dois modos:

- **Retroativo** — a tarefa acabou. "Pega tudo que a gente fez e vira skill."
- **Acompanhante** — antes de começar. "Vou fazer X, acompanha e no fim empacota."

**Gatilho de proatividade:** se a mesma tarefa foi pedida **2x ou mais na semana**,
proponha a skill. Sempre proponha — **nunca crie sem aprovação**. Se a skill já
existe e o usuário não sabe, **aponte pra ela** em vez de criar outra.

## Passo a passo

1. **Extraia da execução real** — o fluxo, as decisões, os edge cases, os erros que
   aconteceram e como foram resolvidos. Os erros são a parte mais valiosa.
2. **Decida onde mora.** Skill de uma área → `cerebro/areas/{area}/skills/{nome}/`.
   Skill cross-área → `cerebro/empresa/skills/{nome}/`.
3. **Escreva o `SKILL.md`** no formato abaixo. Frontmatter com `name` e `description`
   é **obrigatório** — sem ele o agente não descobre a skill, e o auditor falha.
4. **Se houve código, salve em `scripts/`.** No cérebro real, as skills que têm
   `scripts/` são exatamente as que rodam de verdade.
5. **Regenere o mapa e o índice — no mesmo passo:**
   ```bash
   python3 .kit/bin/gerar_mapa.py
   python3 .kit/bin/gerar_index.py
   ```
   Isso não é opcional. Skill fora do índice é skill que não existe — no cérebro real
   da Pixel, **60% das skills eram órfãs** por causa de índice mantido à mão. E a skill
   nova muda a área: sem regenerar o mapa antes, o MAPA fica stale e a auditoria do
   passo 7 falha com `[mapa-stale]`.
6. **Se o adaptador Claude Code estiver instalado, registre o slash command**
   (ver `.kit/adaptadores/claude-code/INSTALAR.md`). Comando de *trabalho* tem que se
   acumular — no cérebro real, 8 dos 8 comandos eram andaime de setup e nenhum era de
   trabalho.
7. **Audite e commite:**
   ```bash
   python3 .kit/bin/auditar.py
   git add cerebro/ && git commit -m "skill: {nome}"
   ```

## Formato do SKILL.md

```markdown
---
name: {nome-em-kebab-case}
description: >
  O que faz, em 1-2 frases, com as palavras que o usuário usaria pra pedir.
  É por aqui que o agente decide ativar a skill.
---

# {Nome}

## O que faz
## Quando usar
## Passo a passo
## Output esperado
## Notas
(limitações conhecidas, edge cases, dependências)
```

## Output esperado

```
✓ Skill criada: cerebro/areas/vendas/skills/relatorio-diario/SKILL.md
✓ Mapa regenerado: cerebro/areas/vendas/MAPA.md
✓ Índice regenerado: cerebro/areas/vendas/skills/_index.md
✓ Auditoria: cérebro saudável
```

## Notas

- Skill começa simples (só `SKILL.md`) e evolui. Adiciona `examples/` e `scripts/`
  conforme a necessidade aparece — **sem reescrever nada**.
- Nunca instale skill de terceiro. Se gostou de uma, peça pro agente **clonar e
  adaptar** — o marketplace tem skill maliciosa e prompt injection.
