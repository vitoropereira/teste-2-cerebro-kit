# Decisões — onde o kit diverge do material da Pixel

Cada divergência tem lastro numa auditoria do `pixel-second-brain` — o cérebro
real da Pixel, em produção (375 commits, 1.765 arquivos). Nenhuma é opinião solta.

## A lei

> **Todo ritual que exige manutenção posterior apodreceu.
> Todo ritual que acontece no ato da escrita sobreviveu.**

Tudo abaixo decorre disso.

---

## 1. `projetos/` foi cortado

- **O material diz:** toda área tem `contexto/`, `skills/`, `rotinas/`, `projetos/`.
- **O kit faz:** área tem `contexto/` e `skills/`. `rotinas/` só se houver cron. `projetos/` não existe.
- **Evidência:** `projetos/` tem **zero ocorrências** no cérebro real. É ficção de template.

## 2. Nenhuma estrutura vazia é criada

- **O material diz:** o template já vem com 5 áreas prontas.
- **O kit faz:** área só nasce se houver trabalho real. O auditor **falha** em pasta vazia.
- **Evidência:** 17 pastas só com `.gitkeep`; `areas/tech/` com 1 arquivo solto; duas pastas `rotinas/` existindo só pra hospedar um README stub. As duas áreas que cumpriam as "3 pastas sagradas" à risca (`atendimento`, `operacoes`) eram as **mortas** — 5 arquivos cada. A área viva (57% do repo) violava a regra.

## 3. MAPA.md só na raiz e na área — e é gerado

- **O material diz:** *"tudo tem que ter mapa"* (~10x na aula). Toda pasta, todo nível.
- **O kit faz:** MAPA só na raiz e na área. **Gerado por script**, nunca escrito à mão. O auditor falha se o mapa é mais velho que o conteúdo.
- **Evidência:** 70 MAPA.md no cérebro real. **60 são stubs de script; 38 estão literalmente vazios** ("descrições a preencher"). Fora da única área que tem skill de sync, os mapas estão **32 a 38 dias defasados**. E o MAPA raiz — o passo 1 da navegação — **foi destruído por um robô de consolidação** que escreveu uma captura de inbox por cima dele. **Ninguém percebeu por 5 dias.** A regra "tudo tem mapa" verifica *existência*, nunca *conteúdo* — por isso não disparou alarme.

## 4. `_index.md` é gerado, e frontmatter é obrigatório

- **O material diz:** mantenha o `_index.md` atualizado à mão.
- **O kit faz:** gerado. `criar-skill` regenera o índice **na mesma transação**. Frontmatter com `name` e `description` é obrigatório, com lint.
- **Evidência:** **60% das skills de `empresa/` são órfãs** — existem em pasta e não estão no índice. O índice ainda listava só as 9 skills do template original e ignorava as 12 que a Pixel construiu de verdade. Virou museu. E **9 de 50 skills não tinham frontmatter** — o agente não conseguia descobri-las.

## 5. Agente em 3 camadas, não 8 arquivos

- **O material diz:** todo agente tem SOUL, AGENTS, IDENTITY, TOOLS, MEMORY, HEARTBEAT, USER, SETUP.
- **O kit faz:** 3 camadas com precedência explícita — **política > persona > conhecimento**.
- **Evidência:** dos 3 agentes reais, **só 1 usa o kit de 8 arquivos**. Os outros dois inventaram formatos próprios, e o melhor deles é exatamente o de 3 camadas com ordem de injeção documentada. No agente que segue o template, o `MEMORY.md` (que deveria ser "o índice") tem 9 linhas sobre encurtador de link, e o `HEARTBEAT.md` **contradiz o `CLAUDE.md` raiz**.

## 6. Solo não tem `inbox/`

- **O material diz:** gestor escreve canônico, humanos capturam em `inbox/{slug}/`.
- **O kit faz:** só se houver time. Solo escreve direto no canônico.
- **Evidência:** o ritual inteiro pressupõe mais de uma pessoa escrevendo. Impor a um solo é o "teatro de arquitetura" que o próprio material adverte em outro contexto.

## 7. Sidecar fica — e aceita captura em pasta

- **O material diz:** todo arquivo de captura tem um `.meta.yaml` irmão.
- **O kit faz:** mantém, **e aceita pasta** — um `.meta.yaml` na raiz da pasta-captura cobre a pasta inteira.
- **Evidência:** o sidecar é **o único ritual pesado que sobreviveu** — 83% de adesão, 239 arquivos. Sobreviveu porque é criado *no ato*, por uma skill, com enforcement duro ("sem sidecar, a consolidação não promove"). **Mas quebra em captura de pasta:** os 47 arquivos sem sidecar eram todos filhos de pastas-captura, que o modelo não previa.

## 8. Rotina declarativa (adotado do cérebro real, ausente do template)

- **O material não tem.**
- **O kit faz:** rotina é um `.md` com frontmatter (`nome`, `schedule`, `timezone`, `agente`, `skill`, `canal_notificacao`). Regra: **rotina = quando, skill = o quê.** O `_index` traz tabela de status honesta (`ativo` / `falta criar cron`).
- **Evidência:** é a melhor invenção do cérebro real e não estava em template nenhum. Documentar a lacuna (4 de 10 rotinas com "falta criar cron") é o que impede o autoengano.

## 9. Robô nunca escreve canônico sem diff review

- **O material diz:** o agente gestor consolida direto em canônico.
- **O kit faz:** o auditor **falha** se um commit de robô, fora de merge, tocou canônico.
- **Evidência:** foi exatamente uma consolidação automática que **destruiu o MAPA raiz**.

## 10. A auditoria roda como CI, não como lembrança

- **O material não tem** nenhuma verificação automatizada.
- **O kit faz:** GitHub Action em todo push e PR.
- **Evidência:** a lei. A rotina de consolidação "diária" do cérebro real rodou **29% dos dias**. Ritual que depende de lembrança não sobrevive.

---

## Contradições do material que o kit resolve

| Contradição | Onde | Kit |
|---|---|---|
| **3 ou 4 pastas por área?** | Templates dizem 3; repo de referência tem 4; a aula diz "os quatro grandes pilares" e depois volta pra três | **2 obrigatórias** (`contexto/`, `skills/`) |
| **Duas "3 camadas de segurança"** | Uma conceitual (dados locais / modo ask / granular) e uma técnica (servidor / agente / processo, 15 controles), que não se referenciam | Adota a **técnica**, com os 15 controles como checklist |
| **`index.md` ou `_index.md`?** | Aula diz `index.md`; slides e repo dizem `_index.md` | **`_index.md`**, gerado |
| **"Roadmap de 30 dias"** | Os dois slides com esse nome **não contêm** o roadmap; a tabela semana-a-semana só existe num arquivo solto do roteiro do facilitador | O kit **não promete** roadmap de 30 dias |

---

## O que o kit NÃO mudou (e por quê)

- **Os 3 gatilhos** (dinheiro nominal / pessoa específica / peso jurídico) — o modelo de segregação é sólido e a evidência sustenta.
- **Gestor vs. visitante** — resolve a pergunta "quem tem autoridade de escrita", que os templates deixavam vaga. Mantido, mas só quando há time.
- **Skill nasce de execução real** — o princípio mais importante do material, e o que impede skill fantasma.
- **`scripts/` dentro da skill** — as 24 skills com `scripts/` são as que de fato rodam.
