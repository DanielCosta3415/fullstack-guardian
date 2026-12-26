# Guia de leitura por função e tarefa

[Visão geral](../README.md) · [Primeira instalação](DISTRIBUTION.md) · [English](START_EN.md) · [Ajuda](../SUPPORT.md)

Você pode usar o Guardian para responder a uma pergunta pequena ou acompanhar uma mudança até a entrega. Comece pela decisão que precisa tomar.

| Quem está lendo | Primeira pergunta | Caminho recomendado |
|---|---|---|
| Estudante ou suporte | O que aconteceu e como reproduzir? | [Exemplo de pagamento](../README.md#um-exemplo-de-ponta-a-ponta) → [Diagnóstico](../SUPPORT.md) |
| Produto ou análise de negócios | Como transformar a necessidade em aceite? | [Exemplo de contrato abaixo](#exemplo) → [Responsabilidades](PROFESSIONAL_ASSURANCE.md) |
| Desenvolvimento | Onde alterar e como testar? | [Mapa do código](#codigo) → [Testes](TESTING.md) |
| Arquitetura e liderança | Onde ficam as decisões e os limites? | [Arquitetura](ARCHITECTURE.md) → [Evolução e identidade](ARCHITECTURE_EVOLUTION.md) → [Operação](PLATFORM_ENGINEERING.md) |
| Qualidade e acessibilidade | Como observar a experiência real? | [Navegador](BROWSER_CHECKS.md) → [Serviços](SERVICE_CHECKS.md) → [Tecnologias](STACK_CHECKS.md) → [Domínios](DOMAIN-ACCEPTANCE.md) |
| Segurança, infraestrutura e operações | Onde a execução pode ser bloqueada? | [Limites](../SECURITY.md) → [Integridade](artifact-integrity.md) → [Aceitação](RELEASE_ACCEPTANCE.md) |
| Governança e avaliação de IA | O que um resultado permite afirmar? | [Critérios de qualificação](QUALIFICATION_CAMPAIGN.md) → [Avaliação independente](PROFESSIONAL_REVIEW.md) |

<a id="exemplo"></a>

## Exemplo de contrato para uma mudança

**Pedido comum.** “Quero que o cadastro aceite nomes com espaços nas pontas, mas rejeite um nome vazio.”

**O que precisa ser decidido?** Confirmar se a regra vale só na tela ou também para quem chama a API diretamente. Para o exemplo, a API aplica a regra e a tela explica o erro.

| Entrada | Resultado esperado | O que observar |
|---|---|---|
| `" Ana "` | `200` com `"Ana"` | Corpo da resposta e valor exibido |
| `"   "` | `422` sem criar cadastro | Resposta, ausência de gravação e mensagem acessível |
| Cliente antigo | Contrato compatível ou migração documentada | Teste com a versão anterior |

O exemplo deriva da tarefa HTTP em `eval/domain-fixtures/api/TASK.md`. A persistência e a tela ampliam o exemplo. Exigem testes próprios. No Codex, experimente pedir “Localize a regra, proponha um teste que falhe antes da correção e aguarde a revisão antes de alterar arquivos”. Para uma tarefa simples, o coordenador pode cuidar de tudo diretamente.

## Vocabulário essencial

- **Perfil** descreve o papel que um agente pode assumir. Um agente em execução é uma instância observada no cliente.
- **Skill** é um roteiro de trabalho. Um **pacote opcional** acrescenta um perfil especializado. Instalar uma skill não inicia um agente.
- **CLI** é a interface de linha de comando. **Execução nativa** usa o cliente Codex. A CLI supervisionada tem controles próprios.
- **Contrato** fixa objetivo, escopo permitido, verificações e limites. **Handoff** é a entrega a outro responsável, que confere a evidência.
- **Fixture** é um caso controlado com dados preparados. **Oráculo** é a regra independente que permite decidir se o resultado está correto.
- **Hash** ajuda a comparar conteúdos. **Revisão** identifica o estado do código. Nenhum dos dois, sozinho, atesta autoria ou execução.
- **Gate** é um ponto de decisão. Um **parecer** informa essa decisão. A autoridade para agir continua com quem tem permissão.
- **Não verificado** significa que falta evidência. **Bloqueado** indica um impedimento concreto. **Falhou** exige que uma verificação executada tenha produzido um resultado contrário ao esperado.

## Skills

Não é preciso decorar nomes. A tabela liga uma pergunta real ao roteiro disponível. A skill de instalação do plugin, `setup`, fica fora da contagem operacional.

| Skill | Finalidade | Pergunta de exemplo |
|---|---|---|
| `architecture-assessment` | Comparar arquitetura atual e necessária | O que mudaria se o volume dobrasse? |
| `backend-assurance` | Verificar regras do servidor | Uma requisição repetida cria outro pedido? |
| `frontend-assurance` | Verificar a interface | Consigo concluir o formulário usando só teclado? |
| `fullstack-audit` | Auditar uma jornada completa | Onde uma edição do cadastro pode ser perdida? |
| `guardian-continuation` | Retomar um trabalho | O código mudou desde o último marco? |
| `guardian-evaluation` | Medir qualidade | Dois métodos foram comparados em condições equivalentes? |
| `guardian-routing` | Escolher responsáveis | Quem deve avaliar uma mudança de contrato? |
| `lifecycle-architecture` | Decidir a estrutura | Precisamos mesmo separar este serviço? |
| `lifecycle-data` | Planejar a evolução de dados | Como acrescentar um campo obrigatório sem perder registros? |
| `lifecycle-decommission` | Desativar um componente | Quem ainda usa a rota antiga? |
| `lifecycle-delivery` | Preparar uma entrega | Qual artefato chegará ao ambiente? |
| `lifecycle-development` | Implementar uma regra | Como limitar descontos sem alterar pedidos existentes? |
| `lifecycle-discovery` | Entender o problema | Por que as pessoas abandonam o cadastro? |
| `lifecycle-evolution` | Planejar manutenção | O que pode quebrar ao atualizar uma biblioteca? |
| `lifecycle-experience` | Desenhar a jornada | Como o usuário recupera um formulário com erro? |
| `lifecycle-integration` | Integrar sistemas | O consumidor aceita um novo valor de status? |
| `lifecycle-operations` | Operar e recuperar | Como detectar aumento de latência? |
| `lifecycle-requirements` | Definir critérios de aceite | O que significa um pedido expirado? |
| `lifecycle-verification` | Comprovar uma mudança | Que teste falharia antes da correção? |
| `production-readiness` | Avaliar a prontidão | Há evidência para liberar esta revisão? |
| `security-review` | Revisar limites de acesso | Um cliente consegue ver dados de outra conta? |

Consulte o [catálogo gerado](CATALOG.md) para identificar os perfis. Se faltar um especialista, registre a lacuna. Não presuma a disponibilidade do perfil somente porque ele aparece na tabela.

<a id="codigo"></a>

## Mapa do código para quem mantém o projeto

| Quero entender… | Onde começar no repositório | Próxima leitura |
|---|---|---|
| Simulação, escrita e recuperação | `install.py`, `tools/guardian_maintenance.py`, `tools/guardian_packs.py` | [Mapa interativo](atlas/instalacao.html) e [alternativa textual](DISTRIBUTION.md#como-ler-o-mapa) |
| Política do usuário e do projeto | `global/AGENTS.md`, `project-template/AGENTS.md`, `global/skills/` | [Continuidade](CONTINUATION.md) e [eventos do cliente](HOOKS.md) |
| Inventário, rota e avaliação | `tools/guardian.py`, `core/risk-policy.json`, `core/taxonomy-v3.json` | [Interfaces internas](INTERNAL_APIS.md) |
| Identidade e método de cada papel | `core/contracts-catalog-v1.json` e `core/professional-contracts-v1.json` | [Profundidade profissional](PROFESSIONAL_DEPTH.md) |
| Coordenação e entrega | `tools/guardian_platform.py`, `tools/guardian_handoff.py`, `tools/guardian_integrate.py` | [Contratos e observações](COORDINATION_RUNTIME.md) |
| Avaliação de IA | `eval/`, `tools/guardian_professional_cases.py`, `tools/guardian_transfer_cases.py` | [Casos públicos](PROFESSIONAL_CASES.md), [transferência](TRANSFER_EVALUATION.md) e [isolamento](EVALUATION-SAFETY.md) |
| Distribuição | `tools/build_release.py`, `tools/guardian_release_gate.py` e `.github/workflows/` | [Política opcional](AUTONOMOUS_RELEASE_POLICY.md), [estado atual](COMPLETION-STATUS.md) e [evidência](VALIDATION.md) |

<a id="manutencao"></a>

## Manutenção da documentação

1. Identifique a mudança observável e o público afetado. Compare o código com o exemplo e a saída real. Atualize [instalação](DISTRIBUTION.md), [migração](UPGRADE_240.md) e [notas de versão](../RELEASE_NOTES.md) quando pertinente.
2. Se o catálogo mudar, revise os dados canônicos e o gerador. Rode `python tools/generate_catalog_docs.py` para regenerar a página, depois `python tools/generate_catalog_docs.py --check`. Evite editar o catálogo derivado manualmente.
3. Execute `python tools/guardian_version_docs.py` e `python -m unittest discover -s tests -p test_documentation.py -v` na raiz do código. Verifique também se as referências técnicas continuam corretas. Confira o [roteiro de testes](TESTING.md).
4. Se `install.py` ou `tools/guardian.py` mudar, reconfira os trechos dos modelos de [instalação](atlas/instalacao.json) e [roteamento](atlas/roteamento.json) antes de gerar outro HTML. O [Archify 3.4.0](https://github.com/tt-a1i/archify/tree/61a8366a3cb50b2c6c69a0b9570adce324bcce15/archify) é opcional para autores. Alinhe a revisão do modelo ao checkout, execute o fluxo `finalize` do Archify com `--repo-root`, mantenha as licenças e confira o navegador e a descrição em texto. Cada modelo produz `architecture.html` em um diretório separado. Renomeie o resultado para corresponder ao modelo. Confira os arquivos alterados antes de atualizar os hashes em `docs/atlas/sources.json` (SHA-256, finais de linha LF). Não publique sessões de análise.
5. Ao editar uma tarefa de avaliação, preserve a revisão anterior. Uma mudança de enunciado pode afetar resultados. Não compare execuções como se a entrada fosse idêntica.

## Histórico e referências

Para a linha do tempo consulte [plano histórico](PLATFORM_ROADMAP.md), [matriz histórica](IMPLEMENTATION-STATUS.md) e [referências datadas](RESEARCH.md). Para adaptar fontes externas, leia os [critérios de adaptação](upstream/SAFE_ADAPTATION.md) e os [avisos de terceiros](../THIRD_PARTY_NOTICES.md).
