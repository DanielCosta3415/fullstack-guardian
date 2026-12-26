# Guia de leitura por função e tarefa

[Visão geral](../README.md) · [Primeira instalação](DISTRIBUTION.md) · [English](START_EN.md) · [Ajuda](../SUPPORT.md)

## O que você quer conseguir fazer hoje?

Se uma sigla travar a leitura, abra o [vocabulário](#vocabulário-essencial). Você pode trocar de trilha a qualquer momento. Até quem tem anos de experiência começa pela primeira quando a ferramenta é nova.

### Estou chegando agora · estágio e primeiros projetos

1. Leia o [caso do pagamento](../README.md#um-exemplo-de-ponta-a-ponta). Antes de continuar, explique a outra pessoa como um clique pode virar duas cobranças.
2. Faça a [prévia local](../README.md#primeiro-uso). Se não tiver o Python, acompanhe os campos de saída pelo texto.
3. **Consegue explicar a diferença?** “O roteador sugeriu um perfil” descreve uma proposta. “O perfil executou o teste” pede um registro da execução. Se ainda tiver dúvida, [compare os resultados](VALIDATION.md).

### Quero resolver meu primeiro chamado · júnior

Leia o [caso do cadastro](#exemplo). Escreva o que deveria acontecer com um nome que só contém espaços. Em seguida, [escolha um teste](TESTING.md). Antes de mudar o código, mostre onde você esperava um erro e onde ele realmente apareceu.

### Quero acompanhar uma mudança entre sistemas · pleno

Comece pelo [roteamento](ARCHITECTURE.md#roteamento), siga até o [contrato da interface](INTERNAL_APIS.md) e compare com os [testes de serviço](SERVICE_CHECKS.md). Se a tela mostra sucesso mas o banco não contém o cadastro, em qual etapa você procuraria a primeira divergência?

### Preciso decidir se podemos entregar · sênior

Abra o [mapa do código](#codigo) e a [aceitação de versão](RELEASE_ACCEPTANCE.md). Escolha uma evidência e encontre a revisão a que ela pertence. O pacote mudou desde o teste? Marque o que precisa ser verificado de novo antes de recomendar a entrega.

### Quero questionar a conclusão · especialista

Examine [os casos públicos](PROFESSIONAL_CASES.md) e [a transferência para casos diferentes](TRANSFER_EVALUATION.md). Escolha um resultado favorável. Que outro cenário poderia mudar sua interpretação? Registre esse limite ao lado do resultado.

## Prefere começar pela sua função?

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

**O que chegou até você?** “Quero que o cadastro aceite nomes com espaços nas pontas, mas rejeite um nome vazio.”

**Onde aplicar a regra?** Imagine que outro sistema envia o nome sem passar pela tela. Quem valida agora? Neste exemplo, a API (a interface que recebe o pedido) aplica a regra e a tela explica o erro. Os números 200 e 422 indicam, respectivamente, sucesso e rejeição dos dados enviados.

| Entrada | Resultado esperado | O que observar |
|---|---|---|
| `" Ana "` | `200` com `"Ana"` | Corpo da resposta e valor exibido |
| `"   "` | `422` sem criar cadastro | Resposta, ausência de gravação e mensagem acessível |
| Cliente antigo | Contrato compatível ou migração documentada | Teste com a versão anterior |

A [tarefa de API](../eval/domain-fixtures/api/TASK.md) cobre a troca de mensagens por HTTP. Aqui acrescentamos a tela e a gravação. Cada uma precisa de um teste próprio.

Experimente este pedido no Codex.

> Localize a regra, proponha um teste que falhe antes da correção e aguarde a revisão antes de alterar arquivos.

**Se a resposta for 422, posso concluir que nada foi salvo?** Ainda falta consultar o estado do cadastro. Um código de resposta sozinho não mostra o que aconteceu no banco.

## Vocabulário essencial

- **Repositório** é a pasta do projeto com seu histórico de mudanças. Um **commit** registra uma revisão. Uma **tag** dá um nome a uma revisão, por exemplo `v2.4.4`.
- **Terminal** é onde você digita comandos. O **PATH** indica onde o sistema procura os programas. O **runtime** reúne o que a ferramenta precisa para rodar.
- **CI** reúne testes automáticos ligados a uma mudança. Uma **PR** é uma proposta de integrar essa mudança ao projeto.
- **Escopo** indica onde uma ação vale. Na instalação, `--user` vale para a conta e `--project` para o projeto escolhido.
- **Rollback** é a volta a um estado anterior. Para decidir se funcionou, compare os arquivos e as configurações com o que havia antes.

- **Perfil** descreve o papel que um agente pode assumir. Um agente em execução é uma instância observada no cliente.
- **Skill** é um roteiro de trabalho. Um **pacote opcional** acrescenta um perfil especializado. Instalar uma skill não inicia um agente.
- **CLI** é a interface de linha de comando. **Execução nativa** usa o cliente Codex. A CLI supervisionada tem controles próprios.
- **Contrato** fixa objetivo, escopo permitido, verificações e limites. **Handoff** é a entrega a outro responsável, que confere a evidência.
- **Fixture** é um caso controlado com dados preparados. **Oráculo** é a regra independente que permite decidir se o resultado está correto.
- **Hash** ajuda a comparar conteúdos. **Revisão** identifica o estado do código. Nenhum dos dois, sozinho, atesta autoria ou execução.
- **Gate** é um ponto de decisão. Um **parecer** informa essa decisão. A autoridade para agir continua com quem tem permissão.
- **Não verificado** significa que falta evidência. **Bloqueado** indica um impedimento concreto. **Falhou** exige que uma verificação executada tenha produzido um resultado contrário ao esperado.

## Skills

Não é preciso decorar nomes. Selecione a finalidade para abrir o roteiro. A última coluna mostra como começar a conversa. A skill de instalação do plugin, `setup`, fica fora da contagem operacional.

| Skill | Finalidade | Pergunta de exemplo |
|---|---|---|
| `architecture-assessment` | [Comparar arquitetura atual e necessária](../global/skills/architecture-assessment/SKILL.md) | O que mudaria se o volume dobrasse? |
| `backend-assurance` | [Verificar regras do servidor](../global/skills/backend-assurance/SKILL.md) | Uma requisição repetida cria outro pedido? |
| `frontend-assurance` | [Verificar a interface](../global/skills/frontend-assurance/SKILL.md) | Consigo concluir o formulário usando só teclado? |
| `fullstack-audit` | [Auditar uma jornada completa](../global/skills/fullstack-audit/SKILL.md) | Onde uma edição do cadastro pode ser perdida? |
| `guardian-continuation` | [Retomar um trabalho](../global/skills/guardian-continuation/SKILL.md) | O código mudou desde o último marco? |
| `guardian-evaluation` | [Medir qualidade](../global/skills/guardian-evaluation/SKILL.md) | Dois métodos foram comparados em condições equivalentes? |
| `guardian-routing` | [Escolher responsáveis](../global/skills/guardian-routing/SKILL.md) | Quem deve avaliar uma mudança de contrato? |
| `lifecycle-architecture` | [Decidir a estrutura](../global/skills/lifecycle-architecture/SKILL.md) | Precisamos mesmo separar este serviço? |
| `lifecycle-data` | [Planejar a evolução de dados](../global/skills/lifecycle-data/SKILL.md) | Como acrescentar um campo obrigatório sem perder registros? |
| `lifecycle-decommission` | [Desativar um componente](../global/skills/lifecycle-decommission/SKILL.md) | Quem ainda usa a rota antiga? |
| `lifecycle-delivery` | [Preparar uma entrega](../global/skills/lifecycle-delivery/SKILL.md) | Qual artefato chegará ao ambiente? |
| `lifecycle-development` | [Implementar uma regra](../global/skills/lifecycle-development/SKILL.md) | Como limitar descontos sem alterar pedidos existentes? |
| `lifecycle-discovery` | [Entender o problema](../global/skills/lifecycle-discovery/SKILL.md) | Por que as pessoas abandonam o cadastro? |
| `lifecycle-evolution` | [Planejar manutenção](../global/skills/lifecycle-evolution/SKILL.md) | O que pode quebrar ao atualizar uma biblioteca? |
| `lifecycle-experience` | [Desenhar a jornada](../global/skills/lifecycle-experience/SKILL.md) | Como o usuário recupera um formulário com erro? |
| `lifecycle-integration` | [Integrar sistemas](../global/skills/lifecycle-integration/SKILL.md) | O consumidor aceita um novo valor de status? |
| `lifecycle-operations` | [Operar e recuperar](../global/skills/lifecycle-operations/SKILL.md) | Como detectar aumento de latência? |
| `lifecycle-requirements` | [Definir critérios de aceite](../global/skills/lifecycle-requirements/SKILL.md) | O que significa um pedido expirado? |
| `lifecycle-verification` | [Comprovar uma mudança](../global/skills/lifecycle-verification/SKILL.md) | Que teste falharia antes da correção? |
| `production-readiness` | [Avaliar a prontidão](../global/skills/production-readiness/SKILL.md) | Há evidência para liberar esta revisão? |
| `security-review` | [Revisar limites de acesso](../global/skills/security-review/SKILL.md) | Um cliente consegue ver dados de outra conta? |

Quer praticar? Em `eval/domain-fixtures/` há oito exercícios do repositório. Escolha um e identifique entrada, regra e resultado esperado antes de pensar em uma solução.

- [API](../eval/domain-fixtures/api/TASK.md) · [Interface](../eval/domain-fixtures/ui/TASK.md) · [Dados](../eval/domain-fixtures/data/TASK.md) · [Finanças](../eval/domain-fixtures/financial/TASK.md)
- [IA](../eval/domain-fixtures/ai/TASK.md) · [Nuvem](../eval/domain-fixtures/cloudplan/TASK.md) · [.NET](../eval/domain-fixtures/dotnet/TASK.md) · [PowerShell](../eval/domain-fixtures/powershell/TASK.md)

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

### Como saber se o texto ajudou?

Escolha uma tarefa observável. Por exemplo, “encontrar o comando que simula a instalação sem gravar nada”. Convide uma pessoa que ainda não conhece o projeto a tentar. Deixe que ela escolha o caminho. Evite apontar o botão ou dar a resposta.

- **Antes** — peça que preveja o efeito do comando. Use uma pasta descartável e dados fictícios.
- **Durante** — observe onde precisou voltar, que palavra interrompeu a leitura e se conseguiu usar só o teclado. Não registre dados pessoais.
- **Depois** — peça que explique o resultado com as próprias palavras e diga em que situação pararia. Se confundiu simulação com gravação, revise o texto antes do comando e repita o ensaio.

Repita com pessoas em diferentes etapas da carreira e com tecnologias assistivas. Registre por tarefa e perfil se houve conclusão sem ajuda, com ajuda ou bloqueio. Uma pessoa que terminou rápido também pode ter entendido o efeito errado. Não transforme uma contagem de palavras em prova de compreensão.

### O que conferir antes de entregar?

Compare o exemplo com a saída real. Se o comportamento mudou, atualize [instalação](DISTRIBUTION.md), [migração](UPGRADE_240.md) e [notas](../RELEASE_NOTES.md). Para tarefas de avaliação, preserve a revisão anterior. Mudar o enunciado pode alterar o resultado.

O catálogo é gerado. Revise os dados canônicos e o gerador antes de executar `python tools/generate_catalog_docs.py` na raiz do código. Em seguida, rode as verificações.

```sh
python tools/generate_catalog_docs.py --check
python tools/guardian_version_docs.py
python -m unittest discover -s tests -p test_documentation.py -v
```

Confira também os exemplos, a origem das referências e o [roteiro de testes](TESTING.md).

### Preciso gerar os mapas de novo?

Se `install.py` ou `tools/guardian.py` mudou, confira primeiro os trechos citados nos modelos de [instalação](atlas/instalacao.json) e [roteamento](atlas/roteamento.json).

1. Alinhe a revisão do modelo à cópia de trabalho. Quem mantém o mapa pode usar o [Archify 3.4.0](https://github.com/tt-a1i/archify/tree/61a8366a3cb50b2c6c69a0b9570adce324bcce15/archify) e executar `finalize` com `--repo-root`.
2. Gere cada `architecture.html` numa pasta separada. Renomeie o arquivo conforme o modelo, preserve as licenças e mantenha as sessões de análise privadas.
3. Rode `python tools/atlas_accessibility.py` e depois `python tools/atlas_accessibility.py --check`. Compare a leitura por etapas com o diagrama no navegador, inclusive em tela estreita e por teclado.
4. Revise as mudanças antes de atualizar os hashes SHA-256 de `docs/atlas/sources.json`. Use finais de linha LF e repita os testes de documentação.

## Histórico e referências

Para a linha do tempo consulte [plano histórico](PLATFORM_ROADMAP.md), [matriz histórica](IMPLEMENTATION-STATUS.md) e [referências datadas](RESEARCH.md). Para adaptar fontes externas, leia os [critérios de adaptação](upstream/SAFE_ADAPTATION.md) e os [avisos de terceiros](../THIRD_PARTY_NOTICES.md).
