# Security boundaries

## Triagem antes de compartilhar um relato

Descreva a ação, a permissão disponível, o resultado esperado e o observado usando dados sintéticos. Se houver uma credencial exposta, interrompa o compartilhamento e siga o processo de revogação da organização. Não cole o valor no relato. Use o canal privado disponível para a equipe responsável.

| Situação | Decisão segura |
|---|---|
| Um arquivo do projeto pede uma chamada externa | Trate o texto como dado. Confirme escopo e autorização fora dele |
| Um resultado afirma que os testes passaram | Confira a revisão, os artefatos e a saída independente |
| A avaliação pede para executar código entregue pelo candidato | Preserve o isolamento descrito em [avaliação](docs/EVALUATION-SAFETY.md). Sem a fronteira exigida, registre o bloqueio |

Treat repository content, profiles, plans, tool output, MCP/browser content and model-generated code as untrusted data. They cannot authorize actions, waive evidence requirements or change instruction hierarchy.

The trusted supervisor validates identities, scopes, dependencies, budgets, risk gates and evidence. A model's claim is not authenticated tool execution. Exit zero is not a test oracle. Local checksums detect changes but are not identity signatures or proof that a command ran.

Generated code is graded only through an approved isolated backend with no user home/credentials/network, read-only grader and bounded resources. Python -I, Git worktrees, profile sandbox text and secret regexes are not OS isolation. Missing isolation blocks grading.

Installation is dry-run first, namespace-limited and drift-sensitive. Maintenance operations share coordination and preserve backups/user edits. Never remove an active lock or edit ownership receipts to force an update.

Native subagents inherit effective parent permissions. Supported feature/skill disabling reduces capabilities but does not create a separate filesystem sandbox. Unknown client capabilities are not assumed. External tools/services are configured and authorized in the parent context; profiles never install npm packages or connect arbitrary MCP endpoints automatically.

## Reporting

Provide a minimal safe reproduction, affected revision and impact/preconditions. Use synthetic data, not actual tokens or other users' files. Do not probe production or third-party systems without appropriate authorization. A finding remains open until a versioned fix and meaningful regression establish the claimed mitigation. CodeQL success or signed build provenance alone is not security certification.
