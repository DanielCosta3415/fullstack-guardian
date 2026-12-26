# 2.4.3 — Instalação, arquitetura e validação documentadas

- [Guia por função](docs/GUIA.md) com exemplos de uso das 21 skills, glossário e [início rápido em inglês](docs/START_EN.md).
- [Instalação e recuperação](docs/DISTRIBUTION.md) e [roteamento](docs/ARCHITECTURE.md) com mapas interativos locais, alternativas em texto e referências ao código. O Archify foi usado na autoria. Não é uma dependência do Guardian.
- A prévia de 29 perfis centrais e a de 39 com pacotes opcionais têm escopos explícitos. O diagnóstico local não comprova execução de modelos.
- Novos testes verificam links internos, índice de skills, prévias, integridade dos mapas e intervalos das citações.
- A redação dos templates, das skills e dos enunciados de avaliação mudou. Preserve os resultados antigos vinculados à revisão original.

Para migrar da 2.4.2, simule a atualização no mesmo escopo, revise conflitos antes de aplicar e repita o diagnóstico. Atualize separadamente os pacotes opcionais instalados. Consulte o [guia de migração](docs/UPGRADE_240.md).

# 2.4.2 maintenance release - Windows test isolation and portable runtime discovery

[Install or update](docs/DISTRIBUTION.md) · [Migration checks](docs/UPGRADE_240.md) · [Acceptance evidence](docs/RELEASE_ACCEPTANCE.md)

Read entries from newest to oldest. A candidate label records the status when that section was written. Verify the actual tag, commit and archive before deployment. The package version and the professional contract version are separate identifiers.

- Preserve empty environment values inherited by Git across five test mocks.
- Prefer PowerShell 7 in the interpreter fallback regression and check both
  the broken Python launcher and the absence of a usable interpreter.
- Add scripts/Guardian.cmd for a local Windows preview or an explicit browser
  check. Locate installed Codex dependencies without installing software,
  changing execution policy, editing persistent PATH or creating junctions.
- Preserve existing installer timeouts. Previous workarounds outside Guardian
  remain user-owned and are not removed by an update.
- Store ZIP entries with fixed Unix metadata and without compression to
  reproduce the same bytes across Windows and Linux builds.

# 2.4.1 candidate — deployment routing and invoice form verification

- Route Portuguese deployment references such as “no deploy em produção” to G02.
  English exclusions such as “no deployment to production” still suppress deployment routing.
- Require an enabled, labelled amount field and a native submit button associated
  with the same form in the S05 exercise. Reject hidden or inert controls.
- Match delayed CLI receipts to the original cell and wait request before
  accepting an edit between checks.

# 2.4.0 candidate — verification, routing and reproducible distribution

Implements GS-01 through GS-15. See [migration and validation](docs/UPGRADE_240.md).
New audit reports use guardian-audit-2. Validate existing plans again before
execution. Historical observations do not qualify changed code. No publication,
installation, professional qualification or production authorization is implied.

# 2.3.0 candidate — audit remediation and bounded professional evaluation

Adds opt-in trusted real-browser and local service checks, role-specific varied
transfer cases with fresh native repetitions, and an explicit five-part
qualification/rollout campaign. Native observation pairing now rejects explicit
reasoning-effort overrides as well as model overrides. Scope limits distinguish
fixture results, role performance, real AT/IME/provider observations, statistical
uncertainty and independent review; no universal certification is inferred.

Global native preflight accepts valid exact source/installed versions beyond the
old 2.2 prefix while retaining ownership, profile and byte checks. Transfer
summaries use closed public error codes and keep exceptional details private.
The legacy Windows browser adapter gates its own Node process into an exclusive
Job Object before fixture execution, drains only that owned tree, and bounds
cleanup of its newly created profile. ACL summary tests retain the actual single
observation rather than requiring two time-dependent probes to be identical.

Implements the November audit's twelve architectural fronts and a traceable
sixty-seven-item role evolution ledger: canonical Git artifact seals including
modes/base/index/patch; evidence-minimum readiness; generated typed capability
summaries; explicit strict/autonomous verification matrices; enriched versioned
professional contracts and discriminating public controls; native handoff intake;
risk/effect/authorization separation; expiring client/profile/tool observations;
small-team/conflict-free-wave planning and numeric metrics; responsibility-aware
inventory; and revision/content fingerprints. Historical installation migration
fixtures check all 39 profiles, edited-file conflicts and exact rollback.

The public development harness executes trusted local fixtures and faulty
controls, not arbitrary candidate code. Real browser/AT, application frameworks,
provider infrastructure, native model competence, SME qualification and private
holdout remain separate evidence requirements. See `docs/PROFESSIONAL_DEPTH.md`,
`docs/COORDINATION_RUNTIME.md` and `docs/audit-role-remediation.json` for exact
scope. These source changes do not publish a release or update global installs.

## Professional presentation names

Standardizes Portuguese professional presentation names across the 29 core roles and ten optional specialists. Stable `guardian_*` identifiers, routing, capabilities, professional contracts, model inheritance and permissions are preserved. The canonical profiles and core titles contain the approved names; a versioned display-name map and generated catalog documentation detect naming drift. This source change does not itself publish a new versioned release or modify existing installations.

# 2.2.1 — native evidence stream ordering correction

The schema-2 native fixture verifier tolerates complete JSON stdout metadata before or after the expected stderr assertion. It still requires the exact seeded invariant and command/cwd/result binding, rejects incidental or conflicting exceptions, and preserves BUILD before/after acceptance. Defensive regressions cover stream ordering, echo-only metadata, malformed suffixes, incompatible errors and command binding.

The original 2.2.0 global batch executed all 39 roles but its strict verifier accepted 38 because one correctly reproduced assertion preceded buffered JSON. That original result remains unchanged. Patch acceptance and any new native results must be recorded against this patch's actual revision; no historical run is relabelled. Agent contracts, professional fixtures, model inheritance and operator policy are unchanged.

# 2.2.0 — autonomous operator acceptance and durable continuation

Adds an explicitly selected operator-autonomous release policy with corroborated local native39 and distinct G01/G02 agent reviews in place of human PR approval and dedicated remote Codex execution. Strict compatibility, actual CI, isolated grader and exact signed ZIP provenance remain. Native criteria are regenerated from pinned source and actual session/check/profile bindings are verified; imported summaries alone cannot approve a release.

Adds 103 versioned professional artifact tasks across 39 roles, data-only allowlisted oracles, manually calculated family goldens and contrasts, and a native 39-child/103-artifact observation harness. These measure named objective subscopes and safe abstention, not full SME qualification, live framework execution or a private holdout. The new continuation skill and schema2 checkpoints preserve task/evidence/source/index state and explicit operator policy through interruptions without credentials, account monitoring or automatic wakeup.

Public response protocol 2 specifies all 112 fields across 39 families before execution, separates claim/evidence namespaces and observations from normative decisions, and preserves the failed protocol1 development run. All 39 professional profiles now require exact obligation/identifier reconciliation and final checks of facts, types, units, boundaries and output contracts. Decimal projections use a fixed context; temporary-root tests support macOS aliases and managed instruction tests read explicit UTF-8 on Windows.

Publishing and global installation require actual final-revision acceptance and normal permissions; this version label is not evidence that rollout has already occurred. Historical candidates below retain their original scope and outcomes.

# 2.2.0-rc.1 - release acceptance candidate (historical policy)

Fixes native smoke input delivery through UTF-8 stdin and an explicit workspace. Adds guarded migration for legacy policy-heading/EOL drift, preserving semantic edits as conflicts and retaining byte-exact rollback. Adds blind professional-review intake for the 103 public case designs; imported reviews never authenticate human expertise or grant qualification. This candidate still requires actual external native workflow, human review and provenance/recovery gates before stable promotion.

# 2.2.0-dev.4 — professional assurance candidate

Implements the N01–N18 audit response: 39 role-specific professional contracts and generated profiles/checkpoints, typed capability/tool policies, intent/obligation and lifecycle coverage, contract-bound results and supervised integration by default, a 142-case development qualification corpus, strict seeded-failure oracles, a two-trial native professional harness, opt-in trust-preserving advisory hooks, and a hash-locked upstream adaptation linter/guide. Open SME scenarios, private holdout and production readiness are not inferred from implementation or synthetic tests. Stable/global installation remains a separate reviewed action.

Native compatibility fixes deliver the public case inventory through UTF-8 stdin and resolve only the running Python interpreter's symlink when registering hooks. Corpus 1.1.0 clarifies all 39 typed case contracts after independent ambiguity reviews, preserves the original oracle values and historical observations, and rejects invalid artifact schemas or incompatible oracles before model execution. See docs/PROFESSIONAL_ASSURANCE.md for the original 34/39 repeated-case result and its limits.

# 2.2.0-dev.3 — completion candidate

Adds canonical generation of profiles/metadata, supervised acceptance transitions, bounded read retries, journal retention/privacy diagnostics, pack rollback, executable domain adapters, real Windows client probing, installed-runtime functional suites, call-correlated native acceptance, and explicit hosted-rootless grading. Current evidence and unresolved external gates are in docs/COMPLETION-STATUS.md. This is a development candidate; no stable promotion is inferred.

# 2.2.0-dev.2 — hardening candidate

Implements typed contracts, phase/risk gates, explicit eligibility and current inventory checks, capability/policy integration, safe process supervision, private Git checkouts, read-only parallel audits, guarded integration, namespace recovery, shared-root locking, bounded journals, isolated declarative grading, paired evaluations, domain observation contracts, distribution regressions and explicit release gates.

This candidate has not been promoted to stable. Consult docs/IMPLEMENTATION-STATUS.md for actual evidence and limitations. Native acceptance and Docker-backed isolation are not inferred from file presence or a unit test. Existing global installations are not changed by this source update.

# Notas da release

## v2.2.0-dev.1 — Prévia de desenvolvimento (não publicada)

- **Não é a versão estável 2.1.0 nem uma release de produção.**
- Acrescenta skills por etapa do ciclo de vida, playbooks especializados, dez packs opcionais, orquestração CLI supervisionada, avaliação local opt-in e recuperação do instalador.
- Os testes da CI verificam o código em ambientes isolados; a execução nativa no Windows autenticado ainda requer validação separada.
- O PR em rascunho preserva `main`. O uso da prévia requer escolha explícita e revisão de segurança.

# Notas da release

## v2.1.0 — 2026-10-14

Primeira distribuição pública preparada para instalação global preservadora, com marketplace e configuração guiada.

- Mantém 29 especialistas, oito skills e 132 capacidades.
- Empacota uma única skill de onboarding; as skills operacionais são instaladas globalmente.
- Integra registro dos agentes e política de coordenação sem impor modelo, provedor ou credenciais.
- Adiciona manutenção com recibo, backups, atualização, desinstalação e rollback; simulação é o padrão.
- Adiciona lançadores Windows e POSIX que usam Python existente, sem downloads automáticos.
- Adiciona CI multiplataforma e empacotamento com SHA-256.
- Incorpora correções anteriores de instalação e auditoria.

### Evidências e limites

A linha v2.0 foi validada em Windows: 29 execuções individuais de agentes, 23 testes unitários e 20 cenários de roteamento. A v2.1.0 validou o instalador e plugin em destinos isolados, smoke nativo de quatro perfis e uma suíte ampliada de instalação, integridade e roteamento. Veja [VALIDATION](docs/VALIDATION.md) e os checks vinculados à tag; não confunda validação estática com execução de modelo.

Clientes antigos, sessões efêmeras, ambientes cloud sem executor local e políticas organizacionais podem limitar a delegação ou a instalação. Uma nova sessão é necessária para recarregar políticas.
