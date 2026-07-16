---
name: capturar
description: >
  Salva algo no cérebro com disciplina no ato da escrita. Cria o sidecar,
  aplica os 3 gatilhos e roteia pro lugar certo. Ative quando o usuário disser
  "salva isso", "guarda isso", "anota", "lembra disso" ou "captura".
---

# capturar

## O que faz

Materializa em markdown algo que surgiu na conversa, **com o sidecar criado no mesmo ato**.

Isso não é burocracia — é a única coisa que funciona. No cérebro real da Pixel, o
sidecar é o único ritual pesado que sobreviveu (83% de adesão), e sobreviveu
justamente porque é criado no momento da escrita. Todo ritual que dependia de
alguém voltar depois apodreceu.

## Quando usar

"salva isso" · "guarda isso" · "anota aí" · "lembra disso" · "captura" · ao fim de
uma sessão em que apareceu decisão, aprendizado ou contexto novo.

## Passo a passo

### 1. Aplique os 3 gatilhos — ANTES de escrever

Se **qualquer um** disparar, o conteúdo **não vai** pro cérebro do time:

1. **Dinheiro com nome próprio** — salário, comissão, bônus individual, pró-labore
2. **Pessoa específica** — avaliação, feedback, conflito, contratação, desligamento
3. **Peso jurídico ou contratual** — contrato, NDA, litígio, compliance, societário

Contrato **operacional** (gateway, hosting, SaaS) **não** é gatilho — vai pra `areas/operacoes/`.

**Teste prático:** se qualquer pessoa do time poderia ler sem criar risco → cérebro
da empresa. Se você travaria antes de mostrar pro time inteiro → **não escreva aqui**.
Avise o usuário e pare.

Se o cérebro da diretoria não existe (o normal), diga isso explicitamente:

> "Isso dispara o gatilho **{qual}**. Não vou salvar no cérebro da empresa. Guarde
> fora daqui por enquanto — quando aparecerem mais casos assim, abrimos o cérebro
> da diretoria."

### 2. Decida o destino

Leia o `MAPA.md` da raiz pra descobrir a estrutura real. Então:

- **Cérebro tem `inbox/`** (há time) → escreva em `cerebro/inbox/{seu-slug}/`.
  **Nunca** escreva direto em canônico. Você é visitante.
- **Cérebro não tem `inbox/`** (solo) → escreva direto no canônico, na área certa.

### 3. Escreva o conteúdo

Nome do arquivo: `{AAAA-MM-DD}-{slug-curto}.md`. Use a data real (rode `date`).

### 4. Escreva o sidecar — no MESMO passo

Arquivo irmão: `{nome-do-arquivo}.md.meta.yaml`

```yaml
autor: {slug-de-quem-capturou}
data: 2026-07-12T14:30
fonte: conversa | captura-solo | pesquisa-web | screenshot | reuniao | brainstorm
tipo: nota | draft | proposta-canonica | diario | referencia
maturidade: cru | draft | pronto-para-canonico
destino_sugerido: areas/marketing/contexto/pautas.md
relacionado: []
tags: []
```

**Captura de várias coisas de uma vez?** Crie uma pasta e ponha **um** `.meta.yaml`
na raiz dela — ele cobre a pasta inteira. (O modelo original só previa arquivo
solto e quebrava aqui.)

### 5. Se for editar canônico, vire proposta

Pedido de edição em `areas/**` ou `empresa/**` **não** é feito direto. Vira uma
proposta em `inbox/{slug}/` com `tipo: proposta-canonica`. A consolidação decide.

### 6. Commit

```bash
git add cerebro/inbox/{slug}/     # só o seu inbox
git commit -m "captura: {resumo curto}"
```

**Solo (sem `inbox/`):** `git add cerebro/areas/{area}/...` — o caminho canônico
onde você escreveu (ver passo 2). Mesmo assim, **nunca** `git add .` nem `git add -A`.

## Output esperado

```
✓ Capturado: cerebro/inbox/vitor/2026-07-12-trend-escala-6x1.md
✓ Sidecar:   cerebro/inbox/vitor/2026-07-12-trend-escala-6x1.md.meta.yaml
  destino sugerido: areas/marketing/contexto/pautas.md
  gatilhos: nenhum disparado
```

## Notas

- Sem sidecar, a consolidação **não promove**. É enforcement, não sugestão — e o
  auditor falha se faltar.
- `inbox/{slug}/privado/` é local e não versionado. A consolidação ignora.
- Nada precisa nascer perfeito. `inbox/` é triagem, não memória oficial.
