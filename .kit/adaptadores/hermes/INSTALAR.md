# Adaptador — Hermes

## Quando instalar

O cliente usa Hermes (ou OpenClaw) como agente 24/7, tipicamente no Telegram.

## O agente em 3 camadas

**Precedência explícita — política vence persona, persona vence conhecimento:**

| Ordem | Arquivo | O que é |
|---|---|---|
| 1 | `politica.md` | O que ele **não pode** fazer. Regras invioláveis. |
| 2 | `persona.md` | Quem ele é, tom, como opera. |
| 3 | `conhecimento.md` | O que ele sabe e onde procurar. |

Injete nessa ordem. Quando houver conflito, o de cima vence.

**Por que 3 e não 8:** no cérebro real da Pixel, dos 3 agentes em produção, só 1
usava o kit de 8 arquivos (SOUL/AGENTS/IDENTITY/TOOLS/MEMORY/HEARTBEAT/USER/SETUP) —
e nesse, o `MEMORY.md` que "deveria ser o índice" tinha 9 linhas sobre encurtador de
link, e o `HEARTBEAT.md` **contradizia o CLAUDE.md raiz**. O agente que inventou o
formato de 3 camadas com precedência explícita ficou melhor.

## O que copiar

Para o workspace do agente: `politica.md`, `persona.md`, `conhecimento.md`.
Preencha os campos entre `<>` — o auditor **falha** se sobrar `{{PLACEHOLDER}}`,
mas `<assim>` é pra você trocar na mão durante o onboarding.

## Rotinas

`rotinas/auditoria-semanal.md` é o mínimo. Copie pra `cerebro/areas/{area}/rotinas/`
e agende o cron no Hermes.

**Rotina = quando. Skill = o quê.** O arquivo é declarativo — a lógica mora na skill.
