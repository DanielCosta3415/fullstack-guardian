---
name: backend-assurance
description: Valide mudanças em APIs, lógica de negócio, contratos, transações e persistência.
---

# Uma requisição repetida cria outro pedido?

Adapte a análise à regra do servidor que você precisa verificar. No exemplo a seguir, a regra é registrar cada compra uma única vez.

A tela travou depois do clique em “Comprar”. A pessoa tenta de novo. Para descobrir o que aconteceu, compare o estado dos pedidos antes da primeira tentativa, após ela e depois da repetição.

1. Localize a rota da API, o contrato e a regra de negócio. Que condição deve continuar verdadeira mesmo se duas requisições chegarem juntas?
2. Confira a validação e a autorização para aquele recurso. Quem pode agir sobre esse pedido?
3. Siga a gravação até as integrações. Verifique concorrência, efeito de repetições (idempotência), transações e erros. O que fica salvo se uma etapa falhar?
4. Rode os testes unitários, de integração e de contrato pertinentes com dados controlados e seguros. Se houver risco de concorrência, inclua o caso simultâneo.

Conforme o risco, consulte S08, S09, S10, S11 ou S18. Informe o que os testes mostraram e quais ainda não executou.
