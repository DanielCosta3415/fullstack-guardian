# Vou automatizar uma tarefa. Que interface devo usar?

<a id="internal-python-boundaries-and-compatibility"></a>

Prefira a linha de comando (CLI) e fixe a revisão usada. O Guardian combina Python da biblioteca padrão, instruções e dados. As funções importáveis servem ao próprio repositório. Elas podem mudar junto com os testes e os módulos que as chamam. Evite importar detalhes de implementação em perfis.

[Guia por função](GUIA.md)

<a id="boundaries"></a>

## Quem escreve este resultado? Quem depende dele?

Imagine remover um campo do inventário. O comando local continua funcionando, mas o plano que lê o campo pode quebrar. Use as tabelas para localizar o consumidor antes de editar.

### Descoberta e planejamento

| Módulo | Entradas internas | O que preservar |
| --- | --- | --- |
| `guardian` | `inspect_project`, `route`, `validate`, `evals` | Descoberta por nomes em leitura e esquema superior exato do inventário. O coordenador avalia sugestões. |
| `guardian_professional` | `load_contracts`, `get_contract`, `checkpoints_for`, `result_template`, `validate_result` | IDs estáveis e requisitos profissionais. Formato válido não autentica chamadas. |
| `guardian_catalog` | `validate_catalog`, `generated_outputs`, `eligible_pack_profiles` | Artefatos iguais às fontes revisadas. Para pacotes, observe instalação, configuração e inventário. Confira carregamento à parte. |
| `guardian_registry` | `discover` | Rejeite chaves incompatíveis e caminhos inseguros. Declarações não provam acesso nem isolamento. |
| `guardian_coordination` | `recommend_team`, `execution_waves`, `summarize_metrics` | Sugestões de cobertura, escritas separadas e métricas. Sem criar agentes, mudar modelos ou conceder permissões. |
| `guardian_platform` | `execution_readiness` | Compare perfis, ferramentas e restrições com o contexto observado antes de delegar. A autorização é separada. |

### Execução e revisão

| Módulo | Entradas internas | O que preservar |
| --- | --- | --- |
| `guardian_contracts` | `default_contract`, `validate_task_contract`, `validate_result`, `validate_finding` | Esquemas fechados. Verifique autoridade e procedência separadamente. |
| `guardian_policy` | `Grant`, `authorize_action` | Autorização prévia do supervisor limitada pelo sandbox. Planos e agentes não concedem acesso. |
| `guardian_runtime` | Inventário, escopo, artefatos e observações do executor | Inclua metadados Git e bytes. Controle do processo não garante isolamento. |
| `guardian_workflow` | `inspect`, `check`, `review`, `verify` | Separe produção, teste, revisão e verificação. Mudanças invalidam o estado anterior. |
| `guardian_integrate` | Inspeção e integração confirmada | Exija confirmação do patch exato e autorização. Sem commit, envio ou implantação implícitos. |
| `guardian_handoff` | `validate_handoff`, `inspect_handoff`, `consume_handoff`, `invalidated_tasks` | Supervisor define contexto. Compare testes e entrega atual. Exija consumidor distinto. Sem autenticação nem interceptação universal. |

### Ambiente e evidências

| Módulo | Entradas internas | O que preservar |
| --- | --- | --- |
| `guardian_capabilities` | `capability_report`, `probe_version`, `require_capabilities`, `model_policy` | Não deduza comportamento pela versão. Recurso desconhecido bloqueia a ação dependente. |
| `guardian_capabilities` | `runtime_context`, `bind_observation`, `require_runtime_dependencies` | Confira cliente, versão, configuração, perfis e ferramentas. Recuse dependências ausentes ou vencidas. |
| `guardian_trace`, `guardian_checkpoint` | Registro, inspeção, gravação e CLI | Dados locais limitados com soma de integridade. Sem autenticação, monitoramento de conta ou reinício automático. |
| `guardian_fingerprint` | `fingerprint`, `assess_evidence_binding`, CLI `doctor` | Combine revisão e hashes dos arquivos reais. Compare a qualificação de cliente, modelo e tecnologia à parte. |

<a id="existing-private-helper-coupling"></a>

## Uma dependência privada já é um defeito?

A auditoria de `f20bb5a` contou 18 pontos de importação de nomes privados. A contagem inclui alternativas de importação direta e por pacote. Um mesmo recurso pode aparecer várias vezes.

- Catálogo, pacotes e contratos profissionais compartilham verificações de caminhos e leituras limitadas do registro.
- Executor e planejamento da avaliação usam o mesmo leitor de resumos da plataforma.
- Integração, fluxo e recuperação compartilham estado, Git, bloqueios e hashes de planos do executor.
- A avaliação reutiliza os controles Git e de escopo do executor.

Teste esses consumidores juntos. Extraia um módulo se o comportamento e o uso justificarem a mudança. Preserve as chamadas anteriores ou migre-as na mesma revisão. As alternativas de importação devem manter o comportamento sem ocultar falhas de validação.

<a id="evolution-procedure"></a>

## Como mudar uma interface com segurança?

1. Localize chamadas, alternativas da CLI e cópias instaladas.
2. Confira esquemas, identidade da fonte, permissões e evidências afetados.
3. Faça a menor mudança necessária. Separe ajustes visuais de novos privilégios.
4. Execute regressões e casos que precisam bloquear. Regenere o catálogo apenas pelo gerador previsto.
5. Registre testes antigos como históricos. Uma execução anterior dos 39 perfis, um caso público ou um JSON válido não substitui o teste atual.

**Confira seu raciocínio.** Renomear o título de um perfil pode invalidar o hash. Isso não muda automaticamente o ID, o nome nativo, os modos, as ferramentas exigidas ou as permissões.
