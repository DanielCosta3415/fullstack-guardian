---
name: backend-assurance
description: Valide mudanças em APIs, lógica de negócio, contratos, transações e persistência.
---

# backend-assurance

**Exemplo de uso.** Uma requisição repetida cria outro pedido?

Uma resposta útil para esse exemplo inclui estado antes e depois da repetição e teste do caso concorrente. Adapte o exemplo ao escopo autorizado.


1. Localize endpoints, domínio, invariantes e contratos reais.
2. Analise validações, autorização por recurso, concorrência, idempotência, transações, erros e integrações.
3. Rode testes unitários, integração e contrato pertinentes com fixtures seguras.
4. Consulte S08/S09/S10/S11/S18 conforme risco; declare testes não executados.
