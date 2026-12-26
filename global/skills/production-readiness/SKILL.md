---
name: production-readiness
description: Avalie readiness de produção quando uma mudança exige implantação ou passagem por release gate.
---

# Há evidência para liberar esta revisão?

Imagine que a implantação começou e o tempo de resposta subiu. Que sinal faria a equipe parar? Como ela voltaria ao estado anterior?

## Antes do parecer

1. Identifique a revisão e examine os testes, a segurança, a conformidade e os contratos correspondentes.
2. Confira a capacidade disponível, as métricas e os alertas. Registre sinais de parada e riscos que continuam presentes.
3. Verifique os dados, as migrações e os procedimentos de reversão e recuperação. Quando aplicável, exija evidência de um ensaio de recuperação.

## Como ler o parecer de G02

G02 deve justificar a decisão e listar as pendências.

- `READY` — os critérios avaliados foram satisfeitos.
- `CONDITIONAL` — há condições a cumprir.
- `BLOCKED` — existe um impedimento.
- `UNKNOWN` — faltam informações para decidir.

O parecer não implanta a mudança nem substitui aprovações humanas.
