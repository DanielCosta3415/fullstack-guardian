# 2.4.4 — Guias por experiência e mapas acessíveis por teclado

**Por onde começar?** Escolha uma das cinco trilhas no [guia de leitura](docs/GUIA.md). O [exemplo de cobrança duplicada](README.md#um-exemplo-de-ponta-a-ponta) mostra como transformar um relato em uma verificação.

- Consulte as fichas dos 39 perfis no [catálogo](docs/CATALOG.md) e abra o roteiro de cada uma das 21 skills pelo guia.
- Explore os mapas de [instalação](docs/DISTRIBUTION.md) e [roteamento](docs/ARCHITECTURE.md) com leitura por etapas, atalhos de teclado e alternativas em texto para telas estreitas.
- Os dois manifestos do plugin apresentam a mesma descrição e propõem simular a instalação antes de gravar arquivos.
- Os testes conferem links, fichas, mapas, apresentação do plugin e o exemplo de roteamento em modo de auditoria.

**Vai atualizar da 2.4.3?** Siga o [guia de migração](docs/UPGRADE_240.md). Simule no escopo original, confira conflitos, atualize os pacotes opcionais separadamente e repita o diagnóstico. Abra uma nova conversa para carregar as instruções atualizadas.

A redação das políticas, das skills e de oito exercícios mudou. Preserve os resultados antigos com a revisão original. Os testes técnicos não medem a compreensão por leitores reais.

# 2.4.3 — Instalação, arquitetura e validação documentadas

**Você já usa a 2.4.2?** Simule a atualização no mesmo escopo em que instalou. Revise os conflitos antes de aplicar, repita o diagnóstico e atualize separadamente os pacotes opcionais instalados. O [guia de migração](docs/UPGRADE_240.md) acompanha cada etapa.

**O que ficou mais fácil de encontrar?**

- Escolha uma tarefa no [guia de leitura](docs/GUIA.md). Ele reúne exemplos das 21 skills, vocabulário e um [início rápido em inglês](docs/START_EN.md).
- Acompanhe a [instalação e a recuperação](docs/DISTRIBUTION.md) ou o [roteamento](docs/ARCHITECTURE.md) em texto ou em mapas locais com referências ao código. O Archify foi usado para produzir os mapas. Você pode usar o Guardian sem instalá-lo.
- Confira a diferença entre a prévia de 29 perfis centrais e a de 39 com pacotes opcionais. O diagnóstico local não comprova que um modelo executou uma tarefa.

Os testes documentais verificam links internos, índice de skills, prévias, mapas e intervalos das citações. Mudaram os textos de modelos de instrução, skills e tarefas de avaliação. Guarde os resultados antigos com a revisão original.

## Como ler o histórico?

Comece pela versão que você usa. As palavras *candidata* e *prévia* registram a situação na época da nota. Antes de implantar, confira a tag, o commit e o arquivo publicado. A versão do pacote e a do contrato profissional são identificadores diferentes.

[Instalar ou atualizar](docs/DISTRIBUTION.md) · [Verificar a migração](docs/UPGRADE_240.md) · [Conferir a aceitação](docs/RELEASE_ACCEPTANCE.md)

## 2.4.2 — O terminal do Windows encontrou o Python?

- O inicializador `scripts/Guardian.cmd` passou a localizar dependências já instaladas do Codex para a prévia local e o teste opcional de navegador. Ele não instala programas, muda a política de execução, edita o PATH persistente nem cria junções de pastas.
- O teste de busca de interpretador passou a preferir PowerShell 7. Ele cobre tanto o inicializador Python quebrado quanto a ausência de um interpretador utilizável.
- Cinco simulações de teste passaram a preservar variáveis de ambiente vazias herdadas pelo Git.
- Os limites de espera do instalador foram mantidos. A atualização deixa intactas as soluções alternativas que você criou fora do Guardian.
- O ZIP passou a usar metadados Unix fixos e entradas sem compressão para produzir os mesmos bytes no Windows e no Linux.

## 2.4.1 · candidata — Como interpretar “no deploy”?

Em português, “no deploy em produção” passou a incluir G02 na revisão. Em inglês, “no deployment to production” continuou excluindo a implantação.

No exercício S05, o valor precisa de um campo habilitado com rótulo. O botão nativo de envio deve pertencer ao mesmo formulário. Controles ocultos ou inertes são rejeitados.

Chegou um recibo atrasado da linha de comando? O verificador passou a ligá-lo à célula e ao pedido de espera originais antes de aceitar uma edição entre verificações.

## 2.4.0 · candidata — Posso aproveitar o plano antigo?

Valide o plano outra vez antes de executar. Esta candidata implementou GS-01 a GS-15 e adotou `guardian-audit-2` nos novos relatórios. [Confira a migração](docs/UPGRADE_240.md).

Os resultados anteriores continuam associados ao código antigo. Eles não comprovam publicação, instalação, qualificação profissional nem autorização de produção.

## 2.3.0 · candidata — O que um teste local consegue demonstrar?

A versão acrescentou verificações opcionais em navegador real e serviços locais, casos variados de transferência por papel, repetições nativas novas e uma campanha de qualificação e implantação em cinco partes.

**Quer comparar duas execuções?** O pareamento passou a rejeitar substituições explícitas do modelo ou do esforço de raciocínio. Separe os resultados do cenário controlado do desempenho do profissional. Registre a incerteza estatística e a revisão independente.

### Instalação e diagnóstico

- A verificação global deixou de exigir o prefixo 2.2. Continua conferindo a versão exata, os perfis, os bytes e quais arquivos pertencem à instalação.
- Os resumos de transferência passaram a usar uma lista fechada de códigos públicos de erro. Detalhes das exceções ficam privados.
- No Windows, o adaptador legado passou a vincular seu processo Node a um grupo exclusivo (*Job Object*) antes do teste. Ao encerrar, ele trata só essa árvore de processos e limita a limpeza ao perfil recém-criado.
- Nos testes de permissões (ACL), o resumo passou a usar a observação feita, sem exigir que duas consultas em momentos diferentes coincidissem.

### O que mudou na auditoria?

A revisão de novembro tratou doze frentes de arquitetura e registrou 67 itens de evolução dos papéis. Para consultar um resultado, siga a pergunta que você precisa responder.

- **Qual código foi examinado?** Confira os registros de integridade do Git, incluindo modos, base, índice e alterações, além das identificações de revisão e conteúdo.
- **Quem podia assumir a tarefa?** Confira o inventário de responsabilidades, contratos versionados, resumos de capacidades tipadas e observações com validade limitada sobre cliente, perfil e ferramenta.
- **Como o trabalho avançou?** A coordenação passou a planejar equipes pequenas e grupos de tarefas sem conflito, receber entregas nativas e registrar métricas numéricas. Risco, efeito e autorização são decisões separadas.
- **Qual foi o critério de aceite?** Veja as evidências mínimas de prontidão, as matrizes estrita e autônoma e os casos públicos que distinguem uma resposta correta de uma falha.

Os ensaios de migração cobriram 39 perfis, conflitos com edições locais e reversão exata. O executor público usa cenários confiáveis e controles com defeitos previstos. Ele não roda código arbitrário de candidatos.

Navegador real, tecnologias assistivas, métodos de entrada de texto, frameworks, provedores e competência dos modelos exigem provas próprias. O mesmo vale para a avaliação por especialista e os casos privados reservados. Consulte [profundidade](docs/PROFESSIONAL_DEPTH.md), [coordenação](docs/COORDINATION_RUNTIME.md) e [registro dos itens](docs/audit-role-remediation.json).

### Mudou o nome do perfil. Preciso mudar minhas chamadas?

Os nomes de apresentação em português foram uniformizados para os 29 papéis centrais e dez opcionais. Os identificadores `guardian_*`, rotas, capacidades, contratos, herança de modelo e permissões continuaram iguais.

Os perfis canônicos e títulos centrais guardam os nomes aprovados. O mapa de nomes versionado e o catálogo gerado detectam divergências. Alterar o código não publica uma versão nem atualiza instalações existentes.

## 2.2.1 — Por que só 38 de 39 foram aceitos?

Na execução global da 2.2.0, os 39 papéis participaram. Em um caso, a mensagem de verificação apareceu antes do JSON retido em memória. O verificador aceitou 38. **O registro continua sendo 38 de 39.**

A correção do esquema 2 permite que os metadados JSON completos da saída padrão (`stdout`) venham antes ou depois da verificação esperada na saída de erros (`stderr`).

O verificador ainda exige a condição de teste exata e o vínculo entre comando, pasta e resultado. Mantém a comparação antes e depois no modo BUILD. Os testes cobrem ordem das saídas, simples repetição de metadados, finais malformados, erros incompatíveis e vínculo do comando.

Registre novas execuções na revisão corrigida. Contratos, cenários profissionais, herança do modelo e política do operador foram preservados.

## 2.2.0 — Como retomar uma tarefa interrompida?

A skill de continuidade e os registros do esquema 2 passaram a guardar tarefa, evidências, código, índice e política selecionada. Eles não armazenam credenciais, monitoram contas ou reiniciam o trabalho automaticamente.

**Quem pode escolher a política autônoma?** O operador precisa selecioná-la explicitamente. Nela, os registros locais corroborados dos 39 perfis e pareceres distintos G01 e G02 substituem a aprovação humana da PR e a execução remota dedicada do Codex.

A opção estrita continua disponível. Permanecem a CI real, a avaliação isolada e a procedência assinada do ZIP exato. O verificador recria os critérios nativos a partir da fonte fixada e confere sessões, verificações e perfis. Um resumo importado sozinho não aprova a versão.

### Como interpretar os números?

- **103 tarefas para 39 papéis.** A avaliação de artefatos usa regras autorizadas em dados, respostas de referência calculadas à mão por família e casos de contraste. O executor observa 39 agentes filhos e 103 artefatos. Mede aspectos específicos e a capacidade de se abster quando necessário.
- **112 campos em 39 famílias.** O protocolo público 2 declara os campos antes da execução. Ele separa alegações, evidências, observações e decisões. A tentativa malsucedida do protocolo 1 foi preservada.
- **39 perfis.** Cada perfil precisa reconciliar obrigações e identificadores e conferir fatos, tipos, unidades, limites e formato de saída. As projeções decimais usam contexto fixo.

Os testes passaram a aceitar caminhos temporários equivalentes no macOS e a ler instruções em UTF-8 explícito no Windows. Qualificação ampla por especialista, frameworks reais e avaliação privada ficaram fora do escopo. Publicar e instalar globalmente ainda exigia aceitação da revisão final e permissões efetivas.

## 2.2.0-rc.1 · candidata — Qual política valia na época?

A prévia passou a entregar entradas nativas pela entrada padrão em UTF-8 com pasta de trabalho explícita. A migração passou a reconhecer diferenças antigas de título e final de linha, manter conflitos semânticos e permitir reversão byte a byte.

A revisão cega dos 103 casos públicos não autenticava por si só a experiência humana nem concedia qualificação. Naquela política, ainda faltavam execução nativa externa, revisão humana, procedência e recuperação para promover a candidata.

## 2.2.0-dev.4 · candidata — O que os exercícios mediam?

A resposta à auditoria N01–N18 incluiu 39 contratos específicos com perfis e pontos de controle gerados. O planejamento passou a conferir intenções, obrigações, etapas, capacidades e ferramentas. A integração supervisionada virou padrão.

A avaliação reuniu 142 casos de desenvolvimento, regras estritas para detectar defeitos conhecidos e duas tentativas nativas por cenário profissional. Os avisos opcionais preservaram a revisão de confiança. A adaptação de fontes externas ganhou um verificador de hashes e um guia.

O cliente passou a receber os casos públicos pela entrada padrão em UTF-8. Ao registrar eventos, só o caminho simbólico do interpretador Python em uso é resolvido.

A coleção 1.1.0 esclareceu os 39 contratos após revisão independente das ambiguidades. Manteve as respostas esperadas e as observações anteriores. Estruturas inválidas ou regras incompatíveis são rejeitadas antes da execução. [Entenda o resultado original de 34/39 e seus limites](docs/PROFESSIONAL_ASSURANCE.md).

Os testes sintéticos não resolveram questões abertas de especialistas, casos privados ou prontidão de produção. A instalação global estável dependia de outra revisão.

## 2.2.0-dev.3 · candidata — Como acompanhar um resultado?

Esta prévia reuniu a geração canônica de perfis e metadados, as transições de aceite supervisionadas, as tentativas limitadas de leitura e o diagnóstico de retenção e privacidade dos registros.

Também trouxe reversão de pacotes, adaptadores executáveis por domínio, consulta ao cliente real no Windows, testes do runtime instalado, aceite ligado à chamada e avaliação explícita em ambiente hospedado sem privilégios de administrador.

Veja o [estado e os impedimentos registrados](docs/COMPLETION-STATUS.md). A candidata não foi automaticamente promovida.

## 2.2.0-dev.2 · candidata — O que ainda precisava ser comprovado?

O trabalho incluiu contratos tipados, critérios por etapa e risco, elegibilidade, inventário, políticas de capacidades e supervisão de processos. A equipe passou a usar cópias privadas do Git, auditorias paralelas de leitura e integração controlada.

A recuperação de arquivos, as travas compartilhadas e os registros limitados protegeram a manutenção. A avaliação incorporou isolamento declarativo, comparações pareadas, observações por domínio, testes de distribuição e critérios de liberação.

Confira a [matriz histórica](docs/IMPLEMENTATION-STATUS.md). Um arquivo presente ou um teste unitário aprovado não comprovava aceitação nativa nem isolamento com Docker. A prévia não alterou instalações globais nem foi promovida a estável.

## v2.2.0-dev.1 — Prévia de desenvolvimento sem publicação

Esta prévia acrescentou skills por etapa, roteiros especializados, dez pacotes opcionais, execução supervisionada pela linha de comando, avaliação local opcional e recuperação do instalador.

A CI verificou o código em ambientes isolados. O Windows autenticado ainda exigia execução nativa separada. A proposta em rascunho preservou a `main`. Usar a prévia dependia de escolha explícita e revisão de segurança. A estável era a 2.1.0.

## v2.1.0 — 2026-10-14

Esta foi a primeira distribuição pública preparada para instalação global com preservação de configurações, marketplace e orientação inicial.

- Você encontrava 29 especialistas, oito skills e 132 capacidades. O plugin oferecia uma skill para começar. A instalação global acrescentava as operacionais.
- O registro de agentes e a coordenação preservavam a escolha de modelo, provedor e credenciais.
- O instalador oferecia recibo, backups, atualização, remoção e reversão. A simulação já era o padrão.
- Os inicializadores Windows e POSIX usavam o Python existente, sem downloads automáticos.
- A integração contínua cobria várias plataformas e o pacote incluía verificação SHA-256. A distribuição incorporava correções anteriores de instalação e auditoria.

### Evidências e limites

No Windows, a linha v2.0 registrou 29 execuções individuais, 23 testes unitários e 20 cenários de roteamento. Na v2.1.0, a equipe validou o instalador e o plugin em destinos isolados, executou quatro perfis nativos e ampliou os testes de instalação, integridade e roteamento.

Consulte a [validação](docs/VALIDATION.md) e os registros da tag. Clientes antigos, sessões efêmeras, ambientes em nuvem sem executor local e políticas organizacionais podem limitar a delegação ou instalação. Abra uma nova sessão para recarregar as políticas.
