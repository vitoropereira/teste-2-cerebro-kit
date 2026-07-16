---
nome: auditoria-semanal
schedule: "0 11 * * 1"
timezone: UTC
schedule_legivel: "Segunda 08:00 BRT"
agente: <nome-do-agente>
skill: .kit/skills/auditar/SKILL.md
canal_notificacao: telegram
status: ativo
---

# Rotina: auditoria semanal do cérebro

## O que faz

Roda a skill `auditar` e reporta a saúde do cérebro.

Este arquivo é **apenas declarativo** — rotina é *quando*, skill é *o quê*. A lógica
mora em `.kit/skills/auditar/SKILL.md`.

## Entrega

Relatório no Telegram. Se a auditoria falhar (exit 1), **marque como urgente**.

## Por que semanal

O cérebro apodrece silenciosamente. Num cérebro real, os mapas ficaram 32-38 dias
defasados e ninguém notou; o MAPA raiz foi destruído por um robô e passou 5 dias assim.
