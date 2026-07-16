---
name: auditar
description: >
  Verifica a saúde do cérebro e conserta o que dá pra consertar sozinho. Ative
  quando o usuário disser "audita o cérebro", "tá tudo certo?", "saúde do cérebro",
  ou antes de qualquer entrega importante.
---

# auditar

## O que faz

Roda as checagens que impedem o cérebro de apodrecer, e **regenera** o que é gerado.

Cada checagem existe porque a podridão correspondente foi encontrada num cérebro
real, em produção. Nenhuma é hipotética — ver `.kit/DECISOES.md`.

## Quando usar

Antes de uma entrega · quando algo parece fora do lugar · depois de importar muita
coisa · periodicamente. **Mas o gate de verdade é o CI** (`.github/workflows/auditar.yml`),
porque ritual que depende de alguém lembrar de rodar apodrece.

## Passo a passo

1. **Regenere o que é gerado** (resolve mapa stale e skill órfã de uma vez):
   ```bash
   python3 .kit/bin/gerar_mapa.py
   python3 .kit/bin/gerar_index.py
   ```

2. **Audite:**
   ```bash
   python3 .kit/bin/auditar.py
   ```

3. **Interprete o que sobrou.** O que os scripts regeneram, eles já consertaram. O
   que sobrar exige decisão humana:

   | Código | O que fazer |
   |---|---|
   | `placeholder` | Substituir pelo valor real. **Nunca** deixar passar. |
   | `pasta-vazia` | **Apagar a pasta.** Estrutura só nasce quando tem o que guardar. |
   | `skill-duplicada` | Escolher um lugar. Apagar o outro. |
   | `skill-sem-frontmatter` | Adicionar `name` e `description`. |
   | `link-quebrado` | Corrigir o link, ou criar o destino. |
   | `sidecar-faltando` | Criar o `.meta.yaml` (ver skill `capturar`). |
   | `conceito-abolido` | Reescrever o trecho. Refactor pela metade é dívida. |
   | `robo-sem-review` | **Grave.** Um robô escreveu em canônico sem revisão — foi assim que o MAPA raiz de um cérebro real foi destruído. Revisar o commit e reforçar a regra na `consolidar`. |

4. **Commite o que foi consertado.**

## Output esperado

```
✓ 4 mapa(s) regenerado(s).
✓ 3 índice(s) regenerado(s).
✓ Cérebro saudável. Nenhum problema encontrado.
```

Ou, quando há o que resolver:

```
✗ 2 problema(s) encontrado(s):

  [pasta-vazia]
    areas/tech
      → pasta sem conteúdo — estrutura só nasce quando tem o que guardar

  [placeholder]
    empresa/contexto/geral.md
      → não substituído: {{EMPRESA_NOME}}
```

## Notas

- `auditar.py` sai com **exit 1** se houver qualquer problema. É o que faz o CI falhar.
- Cérebro ainda não inicializado → exit 0, com o aviso pra rodar o onboarding.
