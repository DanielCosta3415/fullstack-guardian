# O que já foi demonstrado em cada versão?

Abra [VERSION](../VERSION) na cópia que você está usando. Encontrou 39 perfis? Ótimo. Agora tente responder a outra pergunta. Quantos deles você viu terminar uma tarefa? Para cada conclusão, escolha a prova certa.

| Sua pergunta | Onde procurar | O que ainda falta verificar |
|---|---|---|
| Quais perfis existem? | `python tools/guardian_catalog.py` e [catálogo](CATALOG.md) | Instalação, carregamento e disponibilidade |
| Esta cópia consegue rotear e validar? | `python tools/guardian.py validate` e `python tools/guardian.py eval` | Intenção, ambiguidade e resultados em projeto real |
| A instalação está íntegra? | `install.py` no escopo original com `--doctor` | Carregamento nativo e acesso a ferramentas |
| Todos os 39 conseguem participar? | [Teste global](GLOBAL-NATIVE-VALIDATION.md) com registros de origem e das sessões filhas | Qualidade profissional além dos exercícios |
| O resultado cumpre as obrigações? | [Recebimento e revisão independente](COORDINATION_RUNTIME.md) | Ambientes ausentes e verificações pendentes |
| Podemos distribuir o arquivo? | [Política escolhida](RELEASE_ACCEPTANCE.md), integração contínua, recuperação, procedência e aprovação | A publicação exige uma ação separada |

Consulte a [migração da série 2.4](UPGRADE_240.md). Contratos 1.1.0, 103 tarefas públicas, continuidade e duas políticas de publicação exigem provas distintas. A tabela orienta sua investigação. **Daqui em diante você está lendo o histórico.** Reconfira cada sucesso e bloqueio na revisão em uso.

<a id="historical-dev4-completion-record"></a>
## O que mudou na dev.4?

A candidata respondeu à auditoria N01–N18. Veja os [contratos, planejamento, resultados e camadas de avaliação](PROFESSIONAL_ASSURANCE.md) e o [registro opcional de ganchos e confiança do Codex](HOOKS.md). Testes, execução nativa e integração contínua precisam corresponder à revisão final. Promoção estável e atualização global têm revisões separadas. Casos públicos não substituem qualificação por especialistas ou prova privada.

<a id="historical-dev3-completion-record"></a>
## E na dev.3?

A equipe trabalhou nas pendências da [dev.2](IMPLEMENTATION-STATUS.md). Era uma candidata. Recusas seguras, funções incompatíveis com o cliente e execuções externas pendentes continuaram fora dos resultados aprovados.

<a id="observed-acceptance"></a>
### Quais resultados foram observados?

- Os hashes dos 39 perfis coincidiram com a cópia imutável do ensaio. Cada um executou um caso sintético. A revisão independente correlacionou origem, perfil, conclusão e saídas das chamadas. A cobertura se restringe aos casos e perfis, sem abranger toda a revisão final ou as 132 capacidades.
- Oito adaptadores passaram em 34 verificações. Houve execução real de .NET, HTTP local, livro contábil e migração SQLite, DOM, teclado e árvore de acessibilidade no Chrome, além de WhatIf no PowerShell. Nuvem usou política offline e IA usou recuperação determinística com marcador de controle, sem infraestrutura real ou modelo externo.
- Na cópia anterior, código-fonte e extração rodaram 296 testes cada (283 passaram, 13 pulados). Cada escopo instalado rodou 296 (276 passaram, 20 pulados). Houve regressões específicas para geração, reversão de pacotes, transições, novas tentativas, retenção, evidência nativa e diagnóstico do cliente. Mudanças posteriores têm resultados próprios.
- O diagnóstico da CLI Windows encontrou uma restrição de leitura sem alterar configurações globais. Perfis nativos herdam o isolamento e as permissões da sessão de origem. Exigências estritas sem suporte continuam bloqueadas.

<a id="external-and-deliberate-boundaries"></a>
### Onde terminava essa comprovação?

**Experimento A/B.** O operador manteve a comparação real bloqueada até haver autenticação isolada. Nenhuma chave de API foi configurada ou copiada. Também faltava exigir o avaliador isolado verificado.

**Isolamento.** O avaliador sem privilégios de administrador exigia filtro seccomp integrado, proibição de novos privilégios e zero capacidades efetivas na pré-verificação. Se sua organização exige AppArmor confinado, não use esse ambiente.

**Publicação.** O fluxo hospedado previa uma máquina virtual Linux temporária e imagem com hash revisado, sem configurar o Windows do usuário. Confira isolamento, execução no GitHub, matriz de sistemas e procedência nos registros reais. A política histórica exigia aprovação humana independente da PR final. Pareceres de IA, G01 ou G02 não a substituíam.

**Limites locais.** Não havia suporte geral a escritas paralelas, contenção de processos hostis na CLI, remoção universal de dados pessoais, interceptação arbitrária de conectores ou autenticação de revisores locais. A lista de permissões herdada no diário sintético do Windows não era privada. Nenhuma permissão existente, conta, firewall ou instalação global mudou. Direcione saídas de compilação para fora da cópia selada.

<a id="all-40-proposal-dispositions"></a>
## Como consultar as 40 propostas?

Procure sua pergunta ou o código da proposta. Abra o registro em inglês se precisar confrontar os termos originais com os arquivos de teste. As conclusões valem para a versão histórica desta página.

Quando o registro diz `BOUNDED LOCAL IMPLEMENTATION`, a equipe manteve a implementação e os testes da [matriz anterior](IMPLEMENTATION-STATUS.md). Os limites de ambiente, confiança e cobertura continuaram valendo.

### Isolamento e recuperação

#### R01 · O programa avaliado podia acessar o avaliador?

A regra e a preparação do ambiente existiam. A confirmação real em Linux continuava bloqueada.

<details>
<summary>Conferir o registro de R01</summary>

**Isolar grader e código avaliado** — BLOCKED ENVIRONMENT

Declarative grader and digest-pinned rootless hosted provisioning implemented; actual Linux runner/isolation acceptance must complete.

</details>

#### R02 · O código de saída bastava para aprovar?

As regras rejeitavam saídas anormais. A execução isolada ainda dependia de R01.

<details>
<summary>Conferir o registro de R02</summary>

**Aprovação de checks independente do exit code** — IMPLEMENTED / BACKEND PENDING

Full checks and typed oracle enforce abnormal-exit rejection; real container execution depends on R01.

</details>

#### R03 · O que impedia alterações fora do pedido?

A verificação local foi mantida. A equipe conferia os arquivos alterados antes de integrar. O sistema operacional não impedia cada escrita.

<details>
<summary>Conferir o registro de R03</summary>

**Proteger todos os caminhos do patch** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R04 · Que arquivos podiam ser restaurados?

A verificação local foi mantida. A recuperação exigia comprovar que o instalador gerenciava o arquivo. Não houve simulação de toda falha de disco ou energia.

<details>
<summary>Conferir o registro de R04</summary>

**Recuperação limitada à propriedade comprovada** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R05 · A recuperação funcionava nos dois escopos?

A verificação local foi mantida. Havia testes locais por usuário e projeto. Restava verificar mais falhas e sistemas operacionais.

<details>
<summary>Conferir o registro de R05</summary>

**Recuperação global e por projeto** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R06 · E se duas atualizações começassem juntas?

A verificação local foi mantida. Uma trava coordenava as operações participantes. Outros programas ainda podiam ignorá-la.

<details>
<summary>Conferir o registro de R06</summary>

**Lock de manutenção compartilhado** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R07 · O registro aceitava um evento inválido?

A verificação local foi mantida. O programa verificava o evento antes de salvar. A cadeia de hashes ajudava a detectar mudanças, sem autenticar quem executou.

<details>
<summary>Conferir o registro de R07</summary>

**Journal rejeita evento inválido antes de gravar** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

### Instalação e compatibilidade

#### R08 · Os testes funcionavam depois de instalar?

As suítes sem filtros terminaram no ZIP e nos dois escopos. Confira quais casos foram pulados naquela revisão.

<details>
<summary>Conferir o registro de R08</summary>

**Suíte utilizável no runtime instalado** — IMPLEMENTED / SNAPSHOT VALIDATED

Unfiltered suites completed in ZIP and installed user/project layouts; recorded snapshot and individual skips remain explicit.

</details>

#### R09 · Podíamos confiar em um plano importado?

A verificação local foi mantida. Era preciso conferir o catálogo e os critérios outra vez. O plano não comprovava a origem do pedido.

<details>
<summary>Conferir o registro de R09</summary>

**Plano importado revalida catálogo e gates** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R10 · Declarar uma regra já ativava a proteção?

A verificação local foi mantida. O verificador separava declaração e capacidade. Indicar um modelo, por si só, não era uma falha.

<details>
<summary>Conferir o registro de R10</summary>

**Lint distingue política e capacidade efetiva** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R11 · A mesma versão aparecia em todo lugar?

A verificação local foi mantida. A conferência dos manifestos não demonstrava que existia uma tag estável ou um arquivo remoto assinado.

<details>
<summary>Conferir o registro de R11</summary>

**Uma versão coerente em todos os manifestos** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R12 · Como saber qual Python o Windows encontrou?

A verificação local foi mantida. Era preciso olhar os registros de execução no sistema e no terminal em questão.

<details>
<summary>Conferir o registro de R12</summary>

**Sondagem robusta do Python Windows** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R13 · O relatório preservava a execução nativa?

A verificação local foi mantida. Os testes simulavam o verificador. Guardar um resultado não media a competência do perfil.

<details>
<summary>Conferir o registro de R13</summary>

**Status preserva a evidência nativa** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R14 · Que versão do Codex era compatível?

O cliente Windows aceitou o perfil. Certas leituras exigiam outro nível de acesso. Restrições desconhecidas continuavam bloqueadas.

<details>
<summary>Conferir o registro de R14</summary>

**Contrato de compatibilidade Codex por versão** — CLIENT LIMIT IDENTIFIED

Actual Windows CLI profile accepted but restricted reads require elevated backend; unsupported/unknown restrictions stay blocked.

</details>

### Perfis e responsabilidades

#### R15 · A conversa principal podia dispensar uma proteção?

A verificação local foi mantida. Regras e verificadores reforçavam os limites. O texto sozinho não garantia que todo modelo os seguiria.

<details>
<summary>Conferir o registro de R15</summary>

**Invariantes que não admitem exceção do pai** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R16 · De onde vinham os contratos?

A fonte revisada passou a gerar 39 TOMLs, metadados centrais e dez manifestos. Divergências eram rejeitadas.

<details>
<summary>Conferir o registro de R16</summary>

**Fonte única de contratos e identidade** — IMPLEMENTED

Canonical reviewed records generate 39 TOMLs, core metadata and ten manifests; profile drift is rejected, not silently reimported.

</details>

#### R17 · Instalar um pacote fazia o perfil aparecer?

Os dez pacotes tinham testes de manutenção e reversão. Os 39 casos nativos incluíam os dez opcionais.

<details>
<summary>Conferir o registro de R17</summary>

**Estado real e confiança de packs** — IMPLEMENTED / PROFILE-VALIDATED

All ten pack lifecycles and rollback snapshots have regressions; 39 native role fixtures include ten optional profiles.

</details>

#### R18 · A etapa obrigava a convocar toda a equipe?

A verificação local foi mantida. Etapa e risco orientavam a revisão. Listar um profissional não o convocava.

<details>
<summary>Conferir o registro de R18</summary>

**Etapa e risco determinam gates aplicáveis** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R19 · Como saber se o especialista sugerido estava disponível?

A verificação local foi mantida. O roteador dependia de um inventário declarado. Era preciso confirmar a disponibilidade no cliente.

<details>
<summary>Conferir o registro de R19</summary>

**Roteador elegível, explicável e econômico** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R20 · O contrato executava comandos automaticamente?

A supervisão conferia argumentos aprovados, hashes dos resultados e o escopo após executar.

<details>
<summary>Conferir o registro de R20</summary>

**Contrato completo por tarefa e resultado** — IMPLEMENTED

Typed tasks/results plus explicitly approved supervisor argv checks, hash-bound outputs and scope postconditions.

</details>

### Execução e controle

#### R21 · Produzir algo já significava concluir?

A supervisão separou produção, conferência, revisão, verificação e integração. O registro corroborava o estado local.

<details>
<summary>Conferir o registro de R21</summary>

**Máquina de estados sem sucesso fictício** — IMPLEMENTED

Supervisor acceptance transitions checking/checked/reviewed/verified/integrated are distinct from produced; checkpoint journal corroborates local state.

</details>

#### R22 · Um pedido escrito conseguia isolar a máquina?

Se uma restrição obrigatória não fosse suportada, a tarefa parava. O ambiente não recebeu privilégios adicionais.

<details>
<summary>Conferir o registro de R22</summary>

**Enforcement fora dos prompts** — UNSUPPORTED CAPABILITIES BLOCK

No per-role prompt can create OS restrictions. Strict unsupported read/tool/network requirements block; elevated host setup was not performed.

</details>

#### R23 · Qual agente realmente executou o teste?

Os 39 perfis tinham vínculo com a sessão principal, conclusão e saída do teste. Isso não certificava toda a revisão final.

<details>
<summary>Conferir o registro de R23</summary>

**Adaptador nativo verificável e CLI explícito** — PROFILE EXECUTION VALIDATED

39 native roles correlated to parent, completion and paired check tool outputs; snapshot profile hashes match current source, not a full final-SHA certification.

</details>

#### R24 · O que podia acontecer em paralelo?

Auditorias independentes podiam ler cópias separadas em paralelo. As gravações aconteciam em sequência.

<details>
<summary>Conferir o registro de R24</summary>

**Paralelismo limitado por conflitos** — BOUNDED IMPLEMENTATION

Independent read audits parallelize in private checkouts; writes serialize. General parallel writes/reconciliation remain unsupported.

</details>

#### R25 · Cancelar encerrava todos os riscos?

A verificação local foi mantida. O executor cuidava dos processos locais sob seu controle. Isso não garantia contenção de código hostil.

<details>
<summary>Conferir o registro de R25</summary>

**Cancelamento, timeout e retomada seguros** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R26 · Quando repetir uma tentativa era seguro?

Só leituras repetíveis com falha conhecida e inventário intacto admitiam novas tentativas limitadas. Escritas e resultados incertos ficavam de fora.

<details>
<summary>Conferir o registro de R26</summary>

**Retries por efeito e idempotência** — IMPLEMENTED

Bounded idempotent read retry/backoff only after unchanged inventory and known failed exit; uncertain/timeouts/writes never replay.

</details>

### Permissões, custos e evidências

#### R27 · Quem escolhia o modelo e o esforço?

O padrão era herdar a configuração. Uma mudança exigia opção compatível explícita. Não houve comparação real de custo.

<details>
<summary>Conferir o registro de R27</summary>

**Modelo e esforço como política opt-in** — IMPLEMENTED / TELEMETRY LIMITED

Explicit supported opt-in model policy; inheritance default. No real model/cost optimization benchmark is claimed.

</details>

#### R28 · Um perfil podia ligar serviços externos?

Não havia instalação ou autorização implícita. Se faltasse o isolamento exigido, a operação parava.

<details>
<summary>Conferir o registro de R28</summary>

**Ferramentas e serviços externos controlados** — INHERITED POLICY / STRICT BLOCK

No implicit MCP/dependency/service installation or external authority. Unsupported native feature/tool isolation is blocked; no general connector interception claim.

</details>

#### R29 · Os registros eram privados?

Havia registro mínimo e controle de retenção. As permissões herdadas observadas no Windows não eram privadas e não foram alteradas.

<details>
<summary>Conferir o registro de R29</summary>

**Evidência mínima, privada e verificável** — IMPLEMENTED / ACL LIMIT

Minimal state/tool journal, explicit completed-journal retention and effective ACL observation. Actual Windows inherited DACL was not private; no ACL settings changed.

</details>

#### R30 · Até onde valia uma autorização?

As autorizações locais expiravam e separavam conferência, escrita e revisão. Não autenticavam uma pessoa externa.

<details>
<summary>Conferir o registro de R30</summary>

**Autonomia graduada dentro da autorização** — BOUNDED IMPLEMENTATION

Expiring scoped supervisor grants separate checks, writes and reviews. No external human identity authentication or universal consent service is invented.

</details>

#### R31 · A comparação entre métodos foi executada?

O operador manteve a comparação real bloqueada até haver autenticação isolada e execução sem privilégios de administrador.

<details>
<summary>Conferir o registro de R31</summary>

**Benchmark realmente comparável** — BLOCKED BY AUTH CHOICE

Isolated paired runner implemented; user chose to keep live A/B blocked until isolated authentication exists. Rootless backend also required.

</details>

#### R32 · Quais tecnologias foram testadas de fato?

Oito adaptadores passaram em 34 verificações. Houve .NET, HTTP, SQLite, navegador e PowerShell reais. Nuvem e IA usaram cenários locais controlados.

<details>
<summary>Conferir o registro de R32</summary>

**Aceitação por domínio e tecnologia** — CONTROLLED FIXTURES VALIDATED

Eight executable adapters, 34 checks pass: real .NET/HTTP/SQLite/browser/PowerShell; cloud is offline policy and AI deterministic retrieval, not live provider/model.

</details>

#### R33 · Os testes tentaram quebrar as proteções?

Os casos determinísticos tinham testes. A confirmação do isolamento ainda dependia de R01.

<details>
<summary>Conferir o registro de R33</summary>

**Suíte adversarial de confiança** — REGRESSIONS / BACKEND PENDING

Adversarial deterministic boundaries covered; actual container isolation/escape acceptance still requires R01 runner.

</details>

### Distribuição e suporte

#### R34 · O pacote funcionava em todos os sistemas?

O roteiro cobria ZIP, duas instalações e dez pacotes por escopo. Consulte a matriz dos sistemas antes de generalizar.

<details>
<summary>Conferir o registro de R34</summary>

**Matriz de distribuição e compatibilidade** — IMPLEMENTED / FINAL MATRIX PENDING

Full ZIP and two installed suites plus ten packs per scope implemented; final outcomes and OS matrix cannot be inferred from code.

</details>

#### R35 · Os 39 perfis concluíram os casos?

Os 39 agentes distintos passaram nos cenários previstos. A revisão independente conferiu os hashes dos perfis.

<details>
<summary>Conferir o registro de R35</summary>

**Aceitação nativa por perfil elegível** — 39 PROFILE FIXTURES VALIDATED

39/39 unique native children with paired expected checks and immutable fixtures; independent review confirms same 39 profile hashes in current source.

</details>

#### R36 · Já dava para publicar?

A política da época exigia 39 perfis, avaliador sem casos pulados, aprovação humana independente e procedência assinada. A publicação estava bloqueada.

<details>
<summary>Conferir o registro de R36</summary>

**Gate de release rastreável** — STABLE BLOCKED

Exact-revision checks require native39 and zero-skip grader summary artifacts, independent human PR approval and signed provenance; no stable release until actual gates pass.

</details>

#### R37 · Qual era o limite do suporte?

A verificação local foi mantida. O compromisso cobria os cenários descritos. Clientes ainda não testados precisavam de validação própria.

<details>
<summary>Conferir o registro de R37</summary>

**Manutenção e suporte com limites claros** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R38 · Como reconhecer conteúdo de terceiros?

A verificação local foi mantida. A equipe registrava origem e atribuição. As referências não eram importadas ou atualizadas automaticamente.

<details>
<summary>Conferir o registro de R38</summary>

**Proveniência e atribuição de conteúdo adaptado** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R39 · O mapa substituía uma reprodução?

A verificação local foi mantida. O planejador sugeria a investigação. A equipe ainda precisava executar e demonstrar a reprodução.

<details>
<summary>Conferir o registro de R39</summary>

**Modo de mapeamento antes da mudança** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>

#### R40 · Uma referência bastava para provar uma falha?

A verificação local foi mantida. Era preciso conferir o fato, as condições e o impacto antes de atribuir gravidade.

<details>
<summary>Conferir o registro de R40</summary>

**Contratos de saída úteis e sem falsa severidade** — BOUNDED LOCAL IMPLEMENTATION

Existing implementation and regression surfaces retained; original finite-evidence/OS/trust limits still apply. See baseline row for component detail.

</details>
