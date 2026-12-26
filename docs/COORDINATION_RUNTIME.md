# O teste foi feito no arquivo que você recebeu?

<a id="evidence-bound-coordination"></a>

Alguém testou A e entregou B. Antes de integrar, compare revisão, hash e verificações exigidas. Se houver diferença, peça um novo teste sobre B.

[Guia por função](GUIA.md)

O coordenador interpreta o pedido antes de consultar o roteador. O roteador sugere perfis. Cabe ao coordenador decidir e delegar. Os adaptadores opcionais deste guia processam dados locais com a biblioteca padrão do Python. O instalador os copia para o runtime. Usá-los não instala hooks globais, muda configurações ou intercepta todas as delegações do Desktop.

<a id="native-handoff-intake-m07"></a>

## M07 · Como conferir uma entrega antes do aceite?

Peça ao produtor um registro como o exemplo. Confira `FIELDS` e `validate_handoff` em `tools/guardian_handoff.py` para o formato exato. Os marcadores entre sinais de menor e maior representam valores que você precisa preencher.

```json
{"schema_version":1,"run":"synthetic-run","task":"fix","revision":"<40-or-64-lowercase-hex>","contract_sha256":"<64-hex>","producer":"S08","consumer":"G01","obligations":["fix"],"artifacts":[{"path":"src/service.py","sha256":"<64-hex>","obligations":["fix"]}],"checks":[{"id":"regression","artifact_sha256":"<same-artifact-digest>","obligations":["fix"]}],"unknowns":[],"status":"produced"}
```

Prepare o contexto do supervisor **separadamente**. Ele tem exatamente estes campos.

| Grupo | Campos e finalidade |
| --- | --- |
| Identificação | `run`, `task`, `revision`, `contract_sha256` vinculam execução, tarefa, revisão e contrato. |
| Responsáveis | `expected_producer` e `expected_consumer` identificam quem entrega e quem recebe. |
| Escopo | `obligations` e `required_checks` fixam antecipadamente o trabalho exigido. Cada teste traz `id`, `artifact_sha256` e `obligations`. |
| Evidência | `observations` reúne resultados realmente observados, separados das declarações do produtor. |

Em `run` use um rótulo sintético. Deixe identificadores de conta e tokens de sessão fora dos arquivos. Guarde correlações nativas necessárias em privado. Um rótulo igual não autentica a sessão.

Cada observação contém exatamente `id`, `run`, `task`, `revision`, `artifact_sha256`, `passed` (booleano) e `observer` (distinto do produtor). Se o teste funcional falhou, passar no analisador de estilo não o substitui.

Execute `python tools/guardian_handoff.py inspect --project PROJECT --handoff HANDOFF.json --context SUPERVISOR.json`. A inspeção revê bytes, contexto, cobertura e vínculos de cada teste.

- **Falta evidência?** Mantenha `produced`. Pendências bloqueantes impedem aceite. Descreva limitações informativas no relatório, sem inventar um teste vazio.

- **Tudo confere?** O consumidor designado avalia a adequação. Para decidir, substitui `inspect` por `consume` e acrescenta `--consumer G01 --decision accept --reason checks-reviewed`, ou escolhe `reject` com motivo. O produtor não se declara `verified` nem aceita a própria entrega.

- **Vai usar o resultado?** Inspecione novamente. O aceite não integra, autoriza nem autentica criptograficamente. Se uma entrega mudar, `invalidated_tasks` propaga a revogação aos dependentes no grafo sem ciclos, preservando tarefas independentes.

<a id="proportional-autonomy-m08"></a>

## M08 · Preciso pedir nova autorização?

Considere uma leitura sensível já autorizada. Mantenha a revisão independente e prossiga dentro do escopo. Uma nova gravação em produção, ação privilegiada ou externa ou instalação de dependência exige autoridade efetiva para esse efeito.

`guardian_policy.assess_action` distingue consequência no domínio, efeito da ação, `Grant` do supervisor no processo, permissões observadas e confiança nas evidências. JSON importado não cria um `Grant`. Uma permissão desconhecida bloqueia a alteração ou verificação que dela dependa. Um booleano Python não prova isolamento do sistema.

Planos de auditoria e exploração descrevem leituras. Construção e correção propõem trabalho sem atribuir escopo nem autorizar execução. O coordenador pode ajustar o orçamento dentro do pedido, mantendo verificações obrigatórias e lacunas visíveis.

<a id="client-observations-m09"></a>

## M09 · O cliente oferece o que o plano exige?

1. Observe a sessão atual. `guardian_capabilities.runtime_context` associa cliente, versão, sistema, perfis nativos, hashes observados, IDs de ferramentas e resumo da configuração efetiva. Arquivos instalados não bastam.

2. Registre as capacidades com `bind_observation`. A validade padrão é uma hora e o máximo é um dia. Atualize após qualquer mudança de hash, até de apresentação. Uma mudança visual por si só preserva identidade e permissões.

3. Na CLI, use `--context CONTEXT.json --observations FEATURES.json`. Para conferir o registro salvo, acrescente `--check-bound` e, conforme necessário, `--require-role`, `--require-tool` e `--require-feature`. Guarde a saída apenas em pasta local revisada. `--probe` sozinho lê a versão da CLI, sem chamar modelo nem consultar credenciais.

4. `require_runtime_dependencies` recusa contexto diferente, registros vencidos ou futuros, papéis e ferramentas ausentes e recursos obrigatórios desconhecidos. Relatórios antigos só de versão servem para diagnóstico.

Antes de delegar um plano estruturado, o coordenador usa `guardian_platform.py preflight --plan PLAN.json --observation BOUND.json --context CURRENT.json --tool-bindings BINDINGS.json`. O comando compara cada tarefa e contrato profissional com o catálogo e a observação atual. Associe cada capacidade abstrata a uma lista de IDs reais.

**Exemplo:** poder abrir um terminal não comprova isolamento de arquivos ou rede. Confira restrições como recursos no ponto de execução. Se o recurso estiver `unsupported` ou `unknown`, bloqueie a tarefa dependente. Faça o mesmo com perfil ausente ou desatualizado, delegação desconhecida ou ferramenta ausente. Avalie as demais separadamente.

Os perfis herdam permissões do responsável. Confirme reduções de permissão no cliente real antes de usar opções TOML. O teste de dependências não autoriza execução nem garante isolamento ou correção. Veja a [documentação de subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents), consultada em 2 de novembro de 2026.

<a id="small-teams-and-useful-metrics-m10"></a>

## M10 · Quem precisa participar e o que medir?

**Equipe.** `python tools/guardian_coordination.py team --input TEAM.json` recebe apenas `obligations`, `candidates`, `mandatory_roles` e `max_agents`. Para cada candidato, informe `id`, `covers` e `available` booleano observado. A heurística elimina redundâncias, preserva revisões obrigatórias, aponta lacunas e rejeita excesso de orçamento. Confira a seleção. A menor equipe possível nem sempre é a adequada.

**Etapas paralelas.** `waves` recebe `tasks` (ID, dependências e contrato fechado) e `max_parallel`. Tarefas independentes podem avançar juntas. Escritas sobrepostas, inclusive caminhos equivalentes por capitalização, precisam de etapas separadas. Ciclos e dependências ausentes dão erro. Confira permissões e testes antes de executar.

**Medições.** `metrics` aceita um registro numérico com rótulos de tarefas, IDs de obrigações, tempo, chamadas, retrabalho, aceite e, opcionalmente, tokens e custo com tipo (`unknown`, `estimate` ou `billed`) e moeda. Separe moedas e tipos. Dados ausentes ficam desconhecidos. Só conte uma obrigação aceita após o aceite de todas as tarefas que contribuíram.

Essas observações locais não equivalem a faturas ou avaliações autenticadas. Exclua pedidos, respostas brutas, identificadores de conta e credenciais. Confira APIs e esquemas em `test_native_handoff.py` e `test_coordination_improvements.py`.
