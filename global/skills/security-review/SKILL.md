---
name: security-review
description: Execute revisão de segurança de alterações de autenticação, autorização, dados sensíveis ou superfícies externas.
---

# Um cliente consegue ver dados de outra conta?

Se a mudança envolver acesso entre contas, experimente este cenário. Use duas contas fictícias autorizadas em ambiente local controlado. Defina o que cada uma pode consultar. Inclua uma verificação de que a regra do servidor recusa o acesso indevido, mesmo que a interface esconda a opção.

## Onde a confiança muda?

Mapeie o que precisa de proteção, quem pode agir e onde os dados cruzam limites de confiança. Nesse modelo de ameaças, inclua autorização no servidor, sessões, risco de injeções, segredos, dependências e serviços expostos.

## Como relatar o que encontrou?

Prefira testes locais não destrutivos em ambiente autorizado. Peça aprovação antes de qualquer teste intrusivo. Registre o impacto e a evidência de cada achado sem expor dados sensíveis.

Em riscos altos, acione S13, S14, S15 e o revisor independente G01.
