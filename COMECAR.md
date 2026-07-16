# COMEÇAR — onboarding do cérebro

> **Para o agente que está lendo isto:** este arquivo é uma skill. Execute-o.
> Conduza a conversa em português, uma pergunta de cada vez. Não despeje tudo junto.

---

## A regra que governa tudo

**Nunca crie estrutura vazia.** Nem pasta, nem stub, nem `{{PLACEHOLDER}}`.

Isso não é preferência estética. Num cérebro real em produção, auditamos: 17 pastas
existiam só com `.gitkeep`, uma área inteira tinha 1 arquivo solto, e **240
placeholders** nunca substituídos sobreviviam — inclusive no documento que um
funcionário novo lia no primeiro dia.

**Estrutura só nasce quando tem o que guardar.** Se você criar uma pasta "pra depois",
a auditoria vai falhar — e ela está certa.

---

## Fase 0 — O repo (antes de qualquer pergunta)

O kit chega por zip, **sem `.git`**. Verifique:

```bash
git rev-parse --is-inside-work-tree 2>/dev/null || echo "SEM_REPO"
```

**Se já é um repo:** siga pra Fase 1. Use **só** este repo — nunca um remote que não
seja dele.

**Se saiu `SEM_REPO`:** pergunte ao cliente — e **espere a resposta**:

> "Este cérebro vai viver num repositório git. Sua empresa já tem um repo pra ele
> (GitHub, GitLab)? Se sim, me passa a URL. Se não, eu crio um repo local agora —
> dá pra plugar no GitHub depois, quando você quiser."

- Cliente **tem repo** → clone/conecte o que ele passou.
- Cliente **não tem** → `git init` aqui mesmo. Local resolve; a auditoria por CI
  (GitHub Action) só liga quando houver GitHub.

**Nunca procure um repo por conta própria** — não vasculhe o disco, não liste os
repos da conta, não use variáveis de ambiente ou remotes de outros projetos. O
cérebro deste cliente ou está nesta pasta, ou não existe ainda. Qualquer outro repo
da máquina é de outra coisa — e escrever nele é corromper o cérebro de outra pessoa.

---

## Fase 1 — Entenda antes de gerar

Pergunte **uma de cada vez**. Não avance sem resposta.

### 1.1 Quem é você e o que a empresa faz?

Nome, empresa, o que ela vende, há quanto tempo.

### 1.2 Quantas pessoas trabalham aí?

Isto muda a arquitetura inteira:

| Resposta | O que fazer |
|---|---|
| **Só eu** | **Sem `inbox/`.** Sem gestor-vs-visitante, sem `consolidar`. Escreve direto no canônico. Todo esse ritual pressupõe mais de uma pessoa escrevendo — impor a um solo é teatro. |
| **2 a 30** | Com `inbox/{slug}/` por pessoa. Instale a meta-skill `consolidar`. **Se for perto de 30** — o teto que este kit validou — avise antes de gerar: *"30 ainda cabe, mas é o limite do que este desenho foi testado. Dá pra seguir com o time todo; se preferir, dá pra começar por uma área e crescer daí."* Ofereça o recorte como opção, não como obrigação. |
| **Mais de 30** | **Pare e seja honesto.** Diga: *"Acima de ~30 pessoas, o desenho muda muito — vira um agente por diretor, com governança que este kit ainda não validou. Prefiro não gerar uma arquitetura que eu não sei se funciona. Dá pra começar por uma área ou um time só?"* Se ele topar recortar, siga com o recorte. |

### 1.3 O que você fez semana passada?

**Não pergunte "quais áreas você quer".** Desejo vira pasta vazia.

Pergunte o que ele **fez**. Peça exemplos concretos. As áreas são **derivadas do
trabalho que existe** — se ninguém trabalhou nisso, a área não nasce.

Ao fim, mostre o que você inferiu e confirme:

> "Pelo que você contou, vejo trabalho real em: **vendas** e **marketing**. Você não
> citou nada de suporte nem de produto — então eu **não vou criar** essas pastas. Se
> aparecerem depois, a gente cria com conteúdo. Fecha?"

### 1.4 Que ferramentas você já usa? Alguma exporta os dados?

Notion, Drive, planilha, CRM, ERP. **É o caminho mais curto pra contexto real.**

Se algo exporta markdown ou tem API, dá pra popular o cérebro hoje — em vez de o
cliente digitar tudo do zero.

### 1.5 Qual agente você usa?

| Resposta | Adaptador |
|---|---|
| Hermes / OpenClaw (Telegram, 24/7) | `.kit/adaptadores/hermes/` |
| Claude Code / Cowork (local) | `.kit/adaptadores/claude-code/` |
| **Os dois** | Os dois — e é aqui que mora a melhor parte |
| Outro | Só o núcleo. Explique que o cérebro funciona igual; falta só o chassi. |

**Instale só o que ele usa.** Não deixe um `CLAUDE.md` órfão num cliente que só usa Telegram.

### 1.6 Já apareceu algo sensível de verdade?

Dinheiro com nome próprio, avaliação de pessoa, contrato com peso jurídico.

**Se a resposta for "não" ou "acho que não":** **não crie o cérebro da diretoria.**
Diga por quê:

> "Então não vou criar. Cérebro de diretoria aberto cedo demais vira teatro de
> arquitetura — pasta vazia que ninguém usa. Ele faz sentido quando: (1) este cérebro
> estiver rodando de verdade há uns 2 meses, (2) o time souber capturar, (3) a
> consolidação estiver estável, e (4) **um caso sensível real aparecer**. Quando isso
> acontecer, me chame."

**Se a resposta for "sim" (um caso sensível real já apareceu):** **mesmo assim, não crie
o cérebro da diretoria agora.** Onboarding é dia zero — três dos quatro gatilhos acima
((1) rodar de verdade há uns 2 meses, (2) o time souber capturar, (3) a consolidação
estar estável) simplesmente não existem e não podem existir no dia zero. O caso sensível
é só o gatilho #4; sozinho, ele não abre a diretoria. Diga por quê:

> "Já apareceu um caso sensível — isso é o gatilho #4, mas sozinho ele não basta. Hoje é
> dia zero: os outros três gatilhos (rodar de verdade há uns 2 meses, o time saber
> capturar, consolidação estável) ainda não existem. Então, por enquanto, deixa esse
> caso **fora deste cérebro** — não escreve ele aqui. Quando os outros três
> amadurecerem, me chama de volta que a gente abre a diretoria."

**Se o cliente for solo (ver 1.2):** os gatilhos (2) e (3) pressupõem time — não se
aplicam a quem trabalha sozinho, porque não existe `inbox/` nem consolidação pra
amadurecer. Pra um solo, a diretoria é só um segundo cérebro privado e separado, que ele
abre quando quiser, sem esses dois pré-requisitos. A regra prática, hoje, é simples:
**mantenha o que é sensível fora deste cérebro.**

---

## Fase 2 — Gere o cérebro

**Só o que tem conteúdo. Nada mais.**

### 2.1 Estrutura

```
cerebro/
  empresa/contexto/geral.md        ← o que a empresa faz, com as palavras DELE
  areas/{só as áreas com trabalho real}/
    contexto/
```

**Não crie `skills/` vazia.** Ela nasce na Fase 3, junto com a primeira skill — pasta
vazia falha a auditoria. O mesmo vale pra `rotinas/`: só quando houver o primeiro cron.
Não crie `projetos/` — nunca. Não existe neste kit.

**Não crie `inbox/{slug}/` vazia.** Se houver time, a *ideia* de `inbox/` existe a
partir de agora (instale a meta-skill `consolidar` na 2.4), mas a pasta de cada
pessoa só nasce com a primeira captura de verdade — que é a Fase 4. Criar
`inbox/{slug}/` agora, sem conteúdo, é a mesma pasta vazia que a regra do topo
proíbe.

### 2.2 Escreva o contexto com as palavras dele

Nada de texto genérico. Use o vocabulário, as siglas e os nomes que ele usou na
entrevista. Contexto que não soa como a empresa não é contexto — é enfeite.

### 2.3 Importe o que der

Se ele tem export de Notion/Drive, traga. Contexto real vale mais que contexto digitado.

### 2.4 Instale o adaptador

Siga o `INSTALAR.md` do adaptador escolhido. Copie `consolidar` **só se houver time**.
No caminho Hermes, isso copia `rotinas/auditoria-semanal.md` pra dentro da área — ou
seja, gera conteúdo novo. É por isso que mapa e índice vêm **depois** deste passo, não
antes.

### 2.5 Gere os mapas e índices

```bash
python3 .kit/bin/gerar_mapa.py
python3 .kit/bin/gerar_index.py
```

**Nunca escreva MAPA.md ou _index.md à mão.** Eles são gerados. Num cérebro real, 38
dos 70 mapas escritos à mão estavam literalmente vazios. Rode isto **depois** de
instalar o adaptador (2.4) — senão a rotina que o adaptador acabou de copiar fica mais
nova que o MAPA, e a 2.6 falha com `mapa-stale`.

### 2.6 Audite — e não siga se falhar

```bash
python3 .kit/bin/auditar.py
```

**Tem que sair `✓ Cérebro saudável`.** Se falhar, conserte antes de continuar. Um
cérebro que já nasce sujo não sobrevive.

### 2.7 Primeiro commit

```bash
git add cerebro/ && git commit -m "cérebro: estrutura inicial"
```

---

## Fase 3 — A primeira skill (de execução real)

**Não pergunte que skills ele quer.** Skill que nasce de entrevista é skill fantasma:
plausível, nunca testada, e quebra a confiança na primeira falha.

Pergunte:

> "Qual é a tarefa mais chata que você faz toda semana? Aquela que você faz no
> automático e odeia."

Então **faça a tarefa junto com ele, agora, de verdade.** Erre, corrija, ajuste. Só
quando o resultado estiver bom:

> "Agora vira skill."

Execute `.kit/skills/criar-skill/SKILL.md`. Isso gera o `SKILL.md`, regenera o índice
**na mesma transação**, e registra o slash command (se Claude Code).

Audite e commite.

---

## Fase 4 — Prove a continuidade (o momento que importa)

**O onboarding não termina quando a pasta existe. Termina quando ele VÊ funcionar.**

Se o cliente tem os dois adaptadores:

1. **No Telegram**, peça pra ele mandar pro Hermes:
   > "Salva isso: {alguma decisão real que ele tomou hoje}"

2. Confirme que o Hermes capturou, criou o sidecar e commitou.

3. **No computador**, peça pra ele abrir o Claude Code no repo e perguntar:
   > "O que eu decidi hoje?"

4. **O local responde com o que foi salvo pelo Telegram.**

Aí você diz:

> "Isso é o ponto. Não é o Telegram nem o Claude Code — é o cérebro no meio. Você
> troca de agente, troca de ferramenta, troca o que vier — o cérebro fica. **O cérebro
> é o ativo. O agente é o chassi.**"

Se ele só tem um adaptador, prove a continuidade **entre sessões**: salve agora, feche,
abra do zero, e o agente lembra.

---

## Fase 5 — Feche

Mostre o que ele tem:

```
✓ Cérebro em: cerebro/
✓ Áreas: {só as que têm trabalho real}
✓ Skills: {n} — todas nascidas de execução real
✓ Adaptador: {qual}
✓ Auditoria: verde
✓ Continuidade: provada
```

E diga o que fazer amanhã:

> "Três coisas, e só:
> 1. **"salva isso"** — sempre que aparecer decisão ou aprendizado
> 2. **"vira skill"** — sempre que fizer a mesma coisa pela segunda vez
> 3. **"audita o cérebro"** — de vez em quando (ou, se o repo estiver no GitHub, o CI faz sozinho a cada push)
>
> Não tente montar tudo de uma vez. O cérebro cresce do uso. Uma pasta que você criar
> hoje 'pra depois' vai estar vazia daqui a um mês — a auditoria vai reclamar, e ela
> vai estar certa."
