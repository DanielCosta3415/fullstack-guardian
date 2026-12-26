---
name: security-review
description: Execute revisão de segurança de alterações de autenticação, autorização, dados sensíveis ou superfícies externas.
---

# security-review

**Exemplo de uso.** Um cliente consegue ver dados de outra conta?

Uma resposta útil para esse exemplo inclui regra de autorização e teste negativo com contas sintéticas autorizadas. Adapte o exemplo ao escopo autorizado.


1. Faça modelo de ameaças e enumere limites de confiança.
2. Verifique autorização no servidor, sessões, injeções, segredos, dependências e exposição de serviços.
3. Prefira testes locais não destrutivos e ambiente autorizado.
4. Documente achados com impacto e evidência; solicite aprovação para testes intrusivos.
5. Escalone S13/S14/S15 e revisor G01 em riscos altos.
