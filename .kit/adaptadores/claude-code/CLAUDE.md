# CLAUDE.md — Este cérebro

## O que é isto

Um segundo cérebro: markdown versionado em git, que serve de memória permanente pros
agentes. O agente pensa em tempo real; o cérebro é o que sobrevive à sessão.

**Se não está no cérebro, não está na empresa.**

## Fronteira dura

- `cerebro/` — **do cliente.** É onde o conhecimento mora.
- `.kit/` — **do kit.** Meta-skills, scripts, o motor. **Não edite aqui dentro.**

## Ordem de navegação

1. `cerebro/MAPA.md` (raiz)
2. `cerebro/areas/{area}/MAPA.md`
3. `cerebro/areas/{area}/skills/_index.md`
4. Arquivos específicos

**Nunca varra o repo inteiro pra achar uma coisa.** É pra isso que o mapa existe.

## Arquivos gerados — nunca edite à mão

`MAPA.md` e `_index.md` são **gerados**. Editar à mão é trabalho perdido: o próximo
`gerar_mapa.py` sobrescreve. Se o conteúdo mudou, rode:

```bash
python3 .kit/bin/gerar_mapa.py
python3 .kit/bin/gerar_index.py
```

## Skills

- Skill **nasce de execução real**, nunca de imaginação. Faça na mão primeiro; só
  então empacote com `/criar-skill`.
- Toda skill tem frontmatter com `name` e `description`. Sem isso, ela não existe.
- Skill fora do `_index.md` é skill órfã. `criar-skill` regenera o índice na mesma
  transação — não pule esse passo.

## Rotinas

**Rotina = quando. Skill = o quê.** O arquivo de rotina é declarativo: aponta pra
skill, não duplica a lógica dela.

## Captura

- Se existe `cerebro/inbox/` (há time): você é **visitante**. Capture em
  `cerebro/inbox/{seu-slug}/`, **nunca** direto em canônico.
- Se não existe (solo): escreva direto no canônico.
- Toda captura no inbox leva sidecar `.meta.yaml`, criado **no mesmo ato**.

## Os 3 gatilhos

Não escreva aqui se disparar **qualquer** um:
1. **Dinheiro com nome próprio** — salário, comissão, bônus individual
2. **Pessoa específica** — avaliação, feedback, conflito, contratação
3. **Peso jurídico ou contratual** — contrato, NDA, litígio, compliance

Contrato operacional (gateway, hosting, SaaS) **não** é gatilho.

## Git

```bash
git add cerebro/inbox/{seu-slug}/    # só o seu escopo
```

**Nunca** `git add .` nem `git add -A`.

## Antes de terminar

Rode a auditoria. Ela é o que impede este cérebro de apodrecer:

```bash
python3 .kit/bin/auditar.py
```
