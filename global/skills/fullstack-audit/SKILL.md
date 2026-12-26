---
name: fullstack-audit
description: Audite integralmente um projeto ou módulo contra capacidades aplicáveis da taxonomia Full-Stack v3.
---

# Onde uma edição do cadastro pode se perder?

Escolha uma jornada dentro do escopo da auditoria. Imagine, por exemplo, que você investiga um cadastro.

A tela diz “Salvo”. Você a reabre e encontra o valor antigo. Acompanhe a alteração desde a interface até a gravação e a leitura seguinte. Indique em que ponto a evidência acaba.

## Antes de editar

Identifique a revisão do Git, o inventário do projeto, os fluxos principais e o contexto dos ambientes. Abra `core/taxonomy-v3.json` na instalação local (`.guardian/`) ou global.

## Como demonstrar cobertura

1. Distribua as verificações por domínio. Use as ferramentas do projeto e os testes não destrutivos autorizados. Não toque em produção.
2. Classifique **cada uma das 132 capacidades** como `atendido`, `parcial`, `não atendido`, `N/A` com justificativa ou `não verificado`. Exija evidência verificável para marcar `atendido`.
3. Encaminhe achados e lacunas para revisão de G01. Use G02 apenas se houver avaliação de prontidão para publicação.

Para cada achado, informe gravidade, referência, como reproduzir, plano de correção e risco que permanecerá.
