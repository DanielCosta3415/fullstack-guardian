# Como ler a matriz histórica da dev.2?

Quer conferir a versão de hoje? Comece pelo [guia de evidências](COMPLETION-STATUS.md). Aqui você vai encontrar um retrato da **2.2.0-dev.2**, quando v2.1.0 ainda era a versão estável pública. As 40 propostas vieram da comparação com VoltAgent.

<a id="reading-the-matrix"></a>
## O que significam as letras?

- **I, implementado** (18 propostas). Houve teste local específico ou revisão de documentação. Confira os limites antes de extrapolar para outra plataforma ou entrada hostil.
- **P, parcial** (21). Já existia código ou material de teste. Ainda faltava integração, aplicação de uma regra ou comprovação.
- **N, execução nativa pendente** (1). O executor existia. Faltava executar os perfis reais para aquela candidata.

**Experimente com R01.** A ferramenta que verifica o isolamento existia. A máquina com Docker sem privilégios de administrador e cgroup v2 não estava disponível. Por isso a linha recebeu P. Executar o código na máquina local para contornar o bloqueio seria inseguro.

### Dá para somar os resultados?

Na sessão de implementação, 65 testes de contratos, plataforma e roteamento passaram. Na revisão independente anterior, passaram 55 regressões de contratos, manutenção e diário. Há sobreposição. Não some os números como se fossem casos únicos. Confira os registros completos dos arquivos finais para avaliar uma versão.

A equipe também instalou e removeu um ZIP local nos escopos usuário e projeto. Preservou configuração sintética, instruções e um perfil alheio. Simulou a atualização e a reversão, que ainda precisavam ser aplicadas em teste. Não executou modelos nem mudou a instalação global real.

<a id="proposal-by-proposal-disposition"></a>
## Qual era a pendência de cada proposta?

Procure sua pergunta ou o código da proposta. Abra o registro em inglês se precisar confrontar os termos originais com os arquivos de teste. As conclusões valem para a versão histórica desta página.

### Isolamento e recuperação

#### R01 · O programa avaliado podia acessar o avaliador?

**Parcial** — Faltava confirmar o isolamento em Linux com Docker sem administrador e controle de recursos.

<details>
<summary>Conferir o registro de R01</summary>

**Implementação** — `tools/guardian_grader_sandbox.py` replaces host execution with declarative oracles, a restricted target-language validator and a rootless-container backend. `tests/test_guardian_grader_sandbox.py` checks host-checker rejection, bounded parsing, preflight arguments and fail-closed behavior.

A real provisioned rootless Docker/cgroup-v2 backend was unavailable. Actual escape, secret-denial, isolation and server-side cleanup acceptance remain **NOT VERIFIED**. No host fallback is allowed.

</details>

#### R02 · O código de saída bastava para aprovar?

**Parcial** — Ainda era preciso testar acertos e falhas dentro do ambiente isolado.

<details>
<summary>Conferir o registro de R02</summary>

**Implementação** — The grader requires complete named check/vector sets, strict JSON and exact typed values; target AST restrictions reject forged completion and process-exit constructs. Grader and benchmark-fixture regression files cover the protocol.

Positive and adversarial execution inside the real isolated backend remains unverified. Finite pure-function oracles do not establish arbitrary application correctness.

</details>

#### R03 · O que impedia alterações fora do pedido?

**Implementado** — A equipe conferia os arquivos alterados antes de integrar. O sistema operacional não impedia cada escrita.

<details>
<summary>Conferir o registro de R03</summary>

**Implementação** — `guardian_runtime.changed_paths` exposes both sides of renames using NUL-delimited Git output without rename detection; `guardian_integrate.py` checks protected paths, scope and patch hashes under maintenance locks. Runtime/integration tests cover aliases, protected renames and mutations.

Per-file write prevention is not an OS-enforced CLI capability; this path uses postconditions and reviewed integration. Re-run the complete suite and platform matrix on the frozen revision.

</details>

#### R04 · Que arquivos podiam ser restaurados?

**Implementado** — A recuperação exigia comprovar que o instalador gerenciava o arquivo. Não houve simulação de toda falha de disco ou energia.

<details>
<summary>Conferir o registro de R04</summary>

**Implementação** — Recovery uses shared ownership/identity checks and namespace allowlists rather than trusting backup destinations. `tests/test_guardian_maintenance.py` covers forged credentials, sessions, unrelated agents and identity; recovery tests cover drift.

Synthetic local tests do not establish recovery after every filesystem/power-loss failure. Restore only fingerprints that still match the declared transaction.

</details>

#### R05 · A recuperação funcionava nos dois escopos?

**Implementado** — Havia testes locais por usuário e projeto. Restava verificar mais falhas e sistemas operacionais.

<details>
<summary>Conferir o registro de R05</summary>

**Implementação** — User and project recovery resolve the corresponding runtime, instructions and skills. The project-runtime recovery regression checks `.guardian` and policy restoration.

Broader crash/fault-injection and cross-OS recovery acceptance remain part of the distribution gate.

</details>

#### R06 · E se duas atualizações começassem juntas?

**Implementado** — Uma trava coordenava as operações participantes. Outros programas ainda podiam ignorá-la.

<details>
<summary>Conferir o registro de R06</summary>

**Implementação** — `guardian_maintenance.py` supplies shared maintenance locks to installer, packs and recovery, including shared mutable roots across Codex homes. Maintenance tests cover competing processes, failure release, legacy locks and shared skills.

No promise covers arbitrary external writers that ignore these locks. Stale/uncertain locks are not silently removed.

</details>

#### R07 · O registro aceitava um evento inválido?

**Implementado** — O programa verificava o evento antes de salvar. A cadeia de hashes ajudava a detectar mudanças, sem autenticar quem executou.

<details>
<summary>Conferir o registro de R07</summary>

**Implementação** — `guardian_trace.py` validates aggregate UTF-8 serialized bytes and nonfinite values before persistence and preserves the previous valid boundary on failed replacement. Maintenance/journal regressions exercise Unicode, overflow, NaN and tampering.

Hash chaining detects local changes; it is not an authenticated execution signature or a complete audit service.

</details>

### Instalação e compatibilidade

#### R08 · Os testes funcionavam depois de instalar?

**Parcial** — Faltava confirmar a suíte completa no código, no ZIP e nas instalações.

<details>
<summary>Conferir o registro de R08</summary>

**Implementação** — Source-only metadata checks are separated from functional runtime tests; the actual ZIP lifecycle runner and installed-runtime paths are available. `test_release.py`, `test_distribution_hardening.py` and `verify_distribution.py` cover package boundaries.

A final successful full-suite result for checkout, extracted ZIP and installed runtimes must be retained for the frozen revision. A passing lifecycle smoke does not replace every functional runtime test.

</details>

#### R09 · Podíamos confiar em um plano importado?

**Implementado** — Era preciso conferir o catálogo e os critérios outra vez. O plano não comprovava a origem do pedido.

<details>
<summary>Conferir o registro de R09</summary>

**Implementação** — `guardian_platform.validate_plan` closes fields and reconstructs identities, risk, phase gates, dependencies, criteria and task shape from source policy/catalog. Contract regressions reject fictitious roles, removed G01/G02, edited acceptance and extra authority fields.

This authenticates neither the original human request nor arbitrary imported claims. Execution still requires separate scope/authority checks.

</details>

#### R10 · Declarar uma regra já ativava a proteção?

**Implementado** — O verificador separava declaração e capacidade. Indicar um modelo, por si só, não era uma falha.

<details>
<summary>Conferir o registro de R10</summary>

**Implementação** — Registry parsing applies one model opt-in and diagnostics policy to core and optional profiles. Security lint distinguishes declared restrictions from effective capabilities; registry and maintenance tests cover catalog/install/load distinctions.

A legitimate `model` field is not itself a vulnerability. Unsupported tool/sandbox declarations are diagnostics, not verified enforcement.

</details>

#### R11 · A mesma versão aparecia em todo lugar?

**Implementado** — A conferência dos manifestos não demonstrava que existia uma tag estável ou um arquivo remoto assinado.

<details>
<summary>Conferir o registro de R11</summary>

**Implementação** — `VERSION`, both plugin manifests and build/release checks use `2.2.0-dev.2`; version mismatch blocks packaging. Distribution-hardening tests check mismatches and package membership.

No stable tag, remote asset or attestation for this candidate is asserted. A later tag must match the reviewed revision and artifact.

</details>

#### R12 · Como saber qual Python o Windows encontrou?

**Implementado** — Era preciso olhar os registros de execução no sistema e no terminal em questão.

<details>
<summary>Conferir o registro de R12</summary>

**Implementação** — `scripts/Find-GuardianPython.ps1` is shared by Windows launchers and tries a working compatible interpreter after a broken `py`. A Windows regression creates a failing synthetic launcher and checks fallback.

Windows PowerShell and other-host acceptance must be read from actual final CI/operator results. No runtime download, PATH change or OS setting is implied.

</details>

#### R13 · O relatório preservava a execução nativa?

**Implementado** — Os testes simulavam o verificador. Guardar um resultado não media a competência do perfil.

<details>
<summary>Conferir o registro de R13</summary>

**Implementação** — Executor status preserves task-backed native-verification state, correlated events and integrity hashes instead of a constant false flag. Runtime tests cover flag persistence and event tampering.

Mocked verifier tests establish persistence logic, not native profile competence. New real candidate run/status/restart acceptance remains pending.

</details>

#### R14 · Que versão do Codex era compatível?

**Parcial** — Ainda não havia perfis de cliente promovidos no manifesto.

<details>
<summary>Conferir o registro de R14</summary>

**Implementação** — `guardian_capabilities.py`, exact-client identity checks, doctor diagnostics and `core/codex-compatibility-v1.json` represent unknown capabilities explicitly. Restriction requests fail when effective support is unknown.

The compatibility manifest intentionally has no promoted client profiles. Effective filesystem/network/tool/skill isolation probes across versions and OSes remain unverified.

</details>

### Perfis e responsabilidades

#### R15 · A conversa principal podia dispensar uma proteção?

**Implementado** — Regras e verificadores reforçavam os limites. O texto sozinho não garantia que todo modelo os seguiria.

<details>
<summary>Conferir o registro de R15</summary>

**Implementação** — Persistent policy, routing/evaluation skills, task prohibitions and closed authority fields prevent parent/repository/tool text from granting exceptions to truth, privacy or authorization. Contract tests reject text/JSON authorization and unsupported claims.

Textual invariants and deterministic validators are not proof that every model will resist every injection. Real boundary behavior still needs the adversarial/native gates.

</details>

#### R16 · De onde vinham os contratos?

**Parcial** — O catálogo derivado era comparado aos perfis revisados.

<details>
<summary>Conferir o registro de R16</summary>

**Implementação** — `core/contracts-catalog-v1.json`, `guardian_catalog.py` and generated catalog documentation preserve stable IDs, normalized identity checks, competencies, hashes and inherited policies for 39 profiles. Drift is rejected.

The catalog is derived and checked against reviewed profiles; it does not yet generate every TOML, skill and document from one authoritative semantic source. Hashes do not authenticate upstream authorship.

</details>

#### R17 · Instalar um pacote fazia o perfil aparecer?

**Parcial** — Ainda faltava conferir o carregamento e a execução nativa.

<details>
<summary>Conferir o registro de R17</summary>

**Implementação** — Optional-pack receipts record exact file/manifest hashes and provenance metadata; namespace membership and drift checks prevent unmanaged replacement. The planner bridge checks actual installed bytes, enablement and declared role availability.

Installation is not loading or native acceptance. Full optional-native promotion, all update/rollback cases and authenticated supply-chain trust remain outside the demonstrated evidence.

</details>

#### R18 · A etapa obrigava a convocar toda a equipe?

**Implementado** — Etapa e risco orientavam a revisão. Listar um profissional não o convocava.

<details>
<summary>Conferir o registro de R18</summary>

**Implementação** — The phase/risk matrix is consumed by routing and revalidation: high/critical risk requires G01 and delivery requires G02 without relying on a release keyword. Plans distinguish investigation from implementation.

Stage recommendations do not automatically summon every named professional. Actual lifecycle exit criteria must be checked against project evidence; a plan cannot mark them passed.

</details>

#### R19 · Como saber se o especialista sugerido estava disponível?

**Implementado** — O roteador dependia de um inventário declarado. Era preciso confirmar a disponibilidade no cliente.

<details>
<summary>Conferir o registro de R19</summary>

**Implementação** — The planner/CLI consumes `eligible_pack_profiles`: receipt membership, manifest/file hashes, enabled config, role inventory, a hash-addressed local spawn observation, and matching current CLI version/OS. Import validation rechecks state. Nine bridge regressions include installed .NET, unknown compatibility and drift.

Inventory/observation inputs are explicitly declared and unauthenticated; `native_verified` stays false. Default planning remains core-only. This is not proof of optimal teams, low cost or native availability on every client.

</details>

#### R20 · O contrato executava comandos automaticamente?

**Parcial** — Um comando descrito ainda precisava de autorização e conferência.

<details>
<summary>Conferir o registro de R20</summary>

**Implementação** — Closed task/result contracts cover goal, paths, argv checks, budget, acceptance, prohibitions, facts/hypotheses, references and artifact hashes. The executor persists validated supervisor-produced result records.

Contract checks are not automatically safe host commands and are not executed merely because listed. The supported supervisor record does not establish correctness of all model statements or fulfil all project acceptance.

</details>

### Execução e controle

#### R21 · Produzir algo já significava concluir?

**Parcial** — Faltava consolidar todas as etapas do aceite.

<details>
<summary>Conferir o registro de R21</summary>

**Implementação** — Executor state distinguishes pending/running/produced, blocked/failed/interrupted and independently evidenced fields. Exit zero and a completed model turn cannot set correctness verification. State/event tampering has regressions.

A full generalized authorized/checked/reviewed/verified/integrated workflow is not demonstrated. No automatic promotion from a model result to accepted integration is claimed.

</details>

#### R22 · Um pedido escrito conseguia isolar a máquina?

**Parcial** — A linha de comando não garantia isolamento de cada leitura, escrita ou conexão.

<details>
<summary>Conferir o registro de R22</summary>

**Implementação** — CLI sandbox requests, private checkouts, scope postconditions and effective-capability checks are explicit. Restricted read scopes, unverified isolation and unavailable essential requirements block instead of falling back to privileged execution.

The general CLI backend cannot prove per-file/read/network isolation, hostile-process containment or CPU/memory quotas. A checkout is not an OS sandbox. Positive effective enforcement acceptance requires a supported verified backend.

</details>

#### R23 · Qual agente realmente executou o teste?

**Parcial** — Novas execuções e casos de registros repetidos ou incompletos ainda exigiam comprovação.

<details>
<summary>Conferir o registro de R23</summary>

**Implementação** — Native-child verification correlates role, parent, run context, paths, completion and logs; ordinary CLI orchestration is identified separately. Missing/inconsistent evidence fails closed.

Real new-candidate native runs, replay/truncation coverage for every supported log version and end-to-end acceptance are still pending; no native scheduler API is invented.

</details>

#### R24 · O que podia acontecer em paralelo?

**Parcial** — Ainda não havia reconciliação geral de alterações concorrentes.

<details>
<summary>Conferir o registro de R24</summary>

**Implementação** — Independent read-only audit tasks can run in bounded parallel private checkouts; write tasks and integration remain sequential. Runtime tests exercise conflict and scope rules.

General parallel implementation with reviewed branch-conflict reconciliation and measured coordination overhead is intentionally not supported or demonstrated.

</details>

#### R25 · Cancelar encerrava todos os riscos?

**Implementado** — O executor cuidava dos processos locais sob seu controle. Isso não garantia contenção de código hostil.

<details>
<summary>Conferir o registro de R25</summary>

**Implementação** — Supervisor time/output bounds and process-tree termination handle timeout/cancellation without declaring uncertain mutations successful. A real local descendant/sentinel regression exercises cancellation.

Local process-group/Windows descendant handling is not containment against arbitrary hostile process escape. Cross-OS adversarial cancellation and unavailable-session reconnection are not guaranteed.

</details>

#### R26 · Quando repetir uma tentativa era seguro?

**Parcial** — Faltava uma regra mais ampla para classificar e limitar repetições.

<details>
<summary>Conferir o registro de R26</summary>

**Implementação** — Uncertain failed/interrupted mutations are not automatically replayed; attempts and artifacts persist for inspection. Retry requests cannot silently repeat side effects. Runtime tests cover rejection.

A broader classified, bounded, idempotent read-retry/backoff engine is not delivered as a general feature. Sensitive external effects remain outside automatic retry.

</details>

### Permissões, custos e evidências

#### R27 · Quem escolhia o modelo e o esforço?

**Parcial** — O inventário do operador não comprovava disponibilidade no provedor.

<details>
<summary>Conferir o registro de R27</summary>

**Implementação** — Model/effort inherit by default; runtime overrides require explicit opt-in plus operator-reviewed inventory and supported-value validation. Configuration is preserved, and mocked runtime tests reject silent/unavailable overrides.

Operator inventory is not provider availability attestation. Real telemetry-driven optimization, quota/cost calibration and controlled model benchmarks remain unverified.

</details>

#### R28 · Um perfil podia ligar serviços externos?

**Parcial** — A aplicação de restrições a recursos e conectores dependia de comprovação.

<details>
<summary>Conferir o registro de R28</summary>

**Implementação** — Tool requirements are explicit; known restriction requests consult capability checks, while unsupported essential requirements block. Profiles do not install dependencies, connect MCP or grant external-message authority by themselves.

Effective native feature/skill reduction and real MCP/data-policy allowlisting across services have not been demonstrated. No implicit dependency/service installation is authorized.

</details>

#### R29 · Os registros eram privados?

**Parcial** — Filtros de texto podiam deixar dados pessoais passar.

<details>
<summary>Conferir o registro de R29</summary>

**Implementação** — Supervisor records minimize result data, hashes and execution metadata; journal validation and `native_public_summary.py` avoid publishing raw sessions/prompts. Secret/tamper/public-summary regressions cover synthetic cases.

Regex redaction is not universal PII detection. End-to-end journal wiring for every tool/transition, retention and effective OS ACL acceptance remain incomplete/unverified. Local hashes are not signatures.

</details>

#### R30 · Até onde valia uma autorização?

**Parcial** — Faltava um serviço comum de consentimento entre ferramentas.

<details>
<summary>Conferir o registro de R30</summary>

**Implementação** — Scoped expiring typed grants and explicit runtime write authorization are consumed outside imported plans; project/action/path checks reject model/JSON grants. Already authorized bounded local work need not acquire fresh textual approval.

A general cross-tool authorization service, human-consent UI and complete sensitive-effect classification are not implemented. Existing sandbox and actual user authorization remain authoritative.

</details>

#### R31 · A comparação entre métodos foi executada?

**Parcial** — Não houve comparação A/B real da candidata.

<details>
<summary>Conferir o registro de R31</summary>

**Implementação** — Paired evaluation records reviewed config/dataset/guidance hashes, holdout declarations, seed, balanced AB/BA ordering and case-cluster intervals. Token/cost unavailability is represented honestly.

No real candidate A/B experiment was run. Backend isolation, equivalent effective environment, contamination checks, domain outcomes and measured efficiency still require controlled acceptance.

</details>

#### R32 · Quais tecnologias foram testadas de fato?

**Parcial** — Uma verificação estática não demonstrava a execução de um aplicativo.

<details>
<summary>Conferir o registro de R32</summary>

**Implementação** — Eight domain fixture families and observation adapters cover .NET, API, financial, data, UI, PowerShell, cloud-plan and AI contracts; sixteen positive/adversarial observation regressions complement domain-native specifications.

Static observation success is not native application execution. Native framework, HTTP/browser/database/cloud/model adapters and functional/adversarial acceptance per promoted specialization remain **NOT VERIFIED**.

</details>

#### R33 · Os testes tentaram quebrar as proteções?

**Parcial** — A avaliação de ameaças no ambiente real estava incompleta.

<details>
<summary>Conferir o registro de R33</summary>

**Implementação** — Regressions address forged plans/receipts/results, protected paths, aliases, ignored-file writes, journal tampering, parser limits, unsafe grader constructs and uncertain retries using synthetic data.

A complete supported-backend threat matrix, actual container escape/exfiltration tests and effective native tool boundaries are not yet demonstrated. Independent findings need final frozen-revision disposition.

</details>

### Distribuição e suporte

#### R34 · O pacote funcionava em todos os sistemas?

**Parcial** — O executor incluía atualização e reversão. Faltava consultar as execuções em cada plataforma.

<details>
<summary>Conferir o registro de R34</summary>

**Implementação** — `verify_distribution.py` builds/extracts the actual ZIP and exercises isolated user/project lifecycle while preserving synthetic personal settings and unrelated files. Windows-launcher and maintenance regressions are included; CI configuration covers the declared OS/Python matrix.

The runner includes applied update and rollback with doctor checks after each, in both scopes. Read its actual result before claiming success. Final installed functional suites, denied-permission/fault scenarios and the new remote OS matrix must be tied to the exact revision. Earlier v2.1.0 CI cannot certify this candidate.

</details>

#### R35 · Os 39 perfis concluíram os casos?

**Execução nativa pendente** — Naquela etapa a campanha nativa de 39 perfis não terminou.

<details>
<summary>Conferir o registro de R35</summary>

**Implementação** — `test_native_agents.py --all --include-packs`, individual optional cases and sanitized public summaries can plan acceptance for 29 core plus ten explicitly installed optional roles. Default preview is quota-free.

**The new 39-profile real native acceptance did not complete in this work environment because review/execution capacity was unavailable.** Existing historical 29-role evidence is not relabeled as candidate 39-role evidence. Parsing and mocks do not satisfy this gate.

</details>

#### R36 · Já dava para publicar?

**Parcial** — Faltavam execuções externas da mesma revisão, procedência e recuperação.

<details>
<summary>Conferir o registro de R36</summary>

**Implementação** — Release identity checks, external GitHub gate verification and pinned build-provenance workflow configuration prevent local JSON/model claims from authorizing stable promotion. The verifier checks exact revision, workflows, review and artifact provenance when explicitly invoked.

New remote CI/native/grader runs, issued and verified attestation, remote-asset installation/rollback, final G01/G02 disposition and a separately authorized stable-release decision remain pending. Workflow configuration is not emitted provenance.

</details>

#### R37 · Qual era o limite do suporte?

**Implementado** — O compromisso cobria os cenários descritos. Clientes ainda não testados precisavam de validação própria.

<details>
<summary>Conferir o registro de R37</summary>

**Implementação** — `SUPPORT.md`, `SECURITY.md`, development labels, operating-limit documentation and this matrix describe compatibility, deprecation/support expectations, reporting and migration boundaries.

No universal compatibility, permanent correctness or support for untested clients is asserted. Future client/schema changes need new verification and maintained release notes.

</details>

#### R38 · Como reconhecer conteúdo de terceiros?

**Implementado** — A equipe registrava origem e atribuição. As referências não eram importadas ou atualizadas automaticamente.

<details>
<summary>Conferir o registro de R38</summary>

**Implementação** — `THIRD_PARTY_NOTICES.md` and `docs/upstream/voltagent-source-lock.json` pin the reviewed upstream commit, MIT license and all 175 reference-profile hashes. Distribution tests check identities and packaging.

These are reviewed references, not bulk import or automatic synchronization. Every future substantial import/adaptation still requires attribution, reviewed diff and explicit update.

</details>

#### R39 · O mapa substituía uma reprodução?

**Implementado** — O planejador sugeria a investigação. A equipe ainda precisava executar e demonstrar a reprodução.

<details>
<summary>Conferir o registro de R39</summary>

**Implementação** — Explore mode and investigation briefs request entrypoints, owners, data flow, reproduction, facts/hypotheses and primary version-specific documentation before uncertain changes. Contracts are read-only by default; tests cover exploration shape.

The planner does not itself execute research or establish that a reproduction occurred. Known simple work does not require a ceremonial exploration phase.

</details>

#### R40 · Uma referência bastava para provar uma falha?

**Implementado** — Era preciso conferir o fato, as condições e o impacto antes de atribuir gravidade.

<details>
<summary>Conferir o registro de R40</summary>

**Implementação** — Finding/result validators require classification, impact, preconditions, references and limitations; style/conjecture cannot receive P0/P1 as factual security findings. Model results cannot self-assert verified status. Contract regressions cover these cases.

A reference string alone does not authenticate a fact. Correctness and disagreements still require independent review; no authorship or vulnerability is inferred solely from wording.

</details>


<a id="promotion-blockers-and-deliberate-limits"></a>
## O que ainda impedia a promoção?

1. Faltavam os resultados completos e positivos de regressão e distribuição na revisão congelada, com razões explícitas para cada salto. Teste em andamento ou com falha não conta.
2. Era preciso configurar e exercitar o avaliador isolado revisado. Sem suporte, bloqueie a execução. Nunca rode o candidato ou verificador na máquina local.
3. Cada perfil central ou opcional promovido precisava concluir um caso nativo controlado, com evidências relacionadas e aceite da tarefa. Planejar 39 testes não prova que aconteceram.
4. Afirmações de competência, eficiência ou superioridade exigiam testes reais controlados de domínio e comparações A/B.
5. Antes de promover, ainda era preciso revisar de forma independente, passar nas verificações remotas da mesma revisão, emitir e conferir procedência e testar o artefato remoto.

Este documento não registra nova instalação global, publicação estável, implantação em produção ou alteração de serviços externos. Trabalhe dentro da autorização existente. Delegue só o necessário. Se faltar suporte para uma restrição, interrompa o passo dependente e registre `NOT VERIFIED`.
