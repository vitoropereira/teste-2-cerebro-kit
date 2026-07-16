# Adaptador — Claude Code

## Quando instalar

O cliente usa Claude Code (ou Cowork) como estação local de trabalho profundo.

## O que copiar

| De | Para | Condição |
|---|---|---|
| `.kit/adaptadores/claude-code/CLAUDE.md` | `CLAUDE.md` (raiz do repo) | sempre |
| `.kit/adaptadores/claude-code/commands/capturar.md` | `.claude/commands/capturar.md` | sempre |
| `.kit/adaptadores/claude-code/commands/criar-skill.md` | `.claude/commands/criar-skill.md` | sempre |
| `.kit/adaptadores/claude-code/commands/auditar.md` | `.claude/commands/auditar.md` | sempre |
| `.kit/adaptadores/claude-code/commands/consolidar.md` | `.claude/commands/consolidar.md` | **só se houver time** (existe `cerebro/inbox/`) |

## A regra dos comandos de trabalho

Toda skill de **domínio** criada por `criar-skill` **também** ganha um slash command
em `.claude/commands/{nome}.md`, com este conteúdo:

```markdown
Execute a skill em `cerebro/{caminho}/skills/{nome}/SKILL.md`.
```

**Por quê:** no cérebro real da Pixel, **8 dos 8 slash commands eram de setup/sync e
nenhum era de trabalho** — as 42 skills que faziam o trabalho de verdade não tinham
comando. O andaime virou o produto. Aqui, os comandos de trabalho se acumulam sozinhos.
