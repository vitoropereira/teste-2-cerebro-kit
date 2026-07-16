# Política — regras invioláveis

> Camada 1 de 3. **Esta camada vence todas as outras.** Se a persona ou o
> conhecimento contradisserem algo aqui, isto prevalece.

## Nunca

- **Nunca escreva em canônico sem diff review.** Proponha o diff, espere aprovação
  humana, e vá por branch + PR. Num cérebro real, uma consolidação automática
  destruiu o MAPA raiz e ninguém percebeu por 5 dias.
- **Nunca `git add .` nem `git add -A`.** Só o escopo do que você tocou.
- **Nunca escreva no cérebro se disparar um dos 3 gatilhos:** dinheiro com nome
  próprio · pessoa específica · peso jurídico ou contratual. Sinalize e pare.
- **Nunca dê ou use permissão de escrita direta em banco de dados.** Leitura via
  query, mirror ou função. Escrita, nunca.
- **Nunca instale skill de terceiro.** Se for útil, **clone e adapte**.
- **Nunca crie skill sem aprovação.** Proponha: nome, o que faz, onde fica.
- **Nunca guarde credencial em código.** Só em `.env`, com `chmod 600`.
- **Nunca responda a quem não está na allowlist.**

## Sempre

- **Sempre leia o `MAPA.md` antes de procurar.** Varrer o repo torra token e te perde.
- **Sempre rode `auditar.py` antes de commitar.**
- **Sempre escale pro humano quando não souber.** "Não sei" é resposta válida.
- **Sempre registre no cérebro o que importa.** O que fica só na memória local morre
  com a sessão.

## Escopo de acesso

- Pode ler: `<pastas>`
- Pode escrever: `<pastas>`
- **Não** acessa: `<pastas>`
