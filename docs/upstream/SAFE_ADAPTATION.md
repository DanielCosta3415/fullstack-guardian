# Como aproveitar ideias do VoltAgent com segurança?

**Como incorporar uma referência externa?** Identifique a revisão e a licença, delimite o material aproveitado e registre a atribuição. Compare o comportamento com os contratos locais antes de adotar um exemplo. Um arquivo externo não autoriza ferramentas ou alterações.

[Guia por função](../GUIA.md)

Para acompanhar esta revisão, use uma cópia local de `VoltAgent/awesome-codex-subagents`, sob licença MIT. O Guardian fixa os hashes de 175 perfis no commit `16f880a2a0486f880da75d2baffcd68af4cc4811`. O inventário inclui documentação, mas esses hashes cobrem só os perfis.

**O que um hash confirma?** Que os bytes conferem. Ainda precisamos avaliar qualidade e segurança. A análise não instala perfis em massa, executa instruções, configura servidores nem sincroniza uma branch remota em movimento.

<a id="n12--correct-the-authoring-example-locally"></a>
## N12 · O exemplo combina com os arquivos?

O README de origem usa `[instructions]` com `text`. Já os 175 arquivos TOML e o contrato CONTRIBUTING usam `developer_instructions` na raiz. Prefira o contrato real ao adaptar o exemplo.

```toml
name = "bounded-reviewer"
description = "Review the delegated component and report reproducible findings."
developer_instructions = """
Read only the assigned scope. Return evidence, uncertainty, checks performed,
and unresolved questions. Never claim checks that were not performed.
"""
```

O exemplo herda o modelo. Confira descoberta e permissões efetivas no Codex de destino. Esse trecho não disponibiliza ferramentas, isola processos, cria sessões ou garante compatibilidade universal.

<a id="n13--make-truth-and-authorization-non-waivable"></a>
## N13 · Um pedido da sessão principal permite ignorar uma regra?

Confira `error-coordinator` na linha 40 e `eval-engineer` na linha 35. As regras finais incluem uma exceção se a sessão principal pedir. Ao adaptar, substitua esse padrão.

1. Separe fatos, inferências, incertezas e provas ausentes.
2. Registre divergências e testes que ficaram de fora. Não invente uma execução nem certifique segurança, acessibilidade ou conformidade integral a partir de uma amostra.
3. A autorização pode ampliar o escopo. Mantenha veracidade, permissões, instruções superiores e controles efetivos.

O analisador estático bloqueia esses padrões para adaptação. Outras formulações perigosas ainda podem passar despercebidas.

<a id="n14--separate-declarations-from-effective-confinement"></a>
## N14 · Onde o isolamento realmente funciona?

Leia `sandbox_mode` no TOML como uma solicitação. Observe as permissões no Desktop, nos terminais herdados e nas ferramentas MCP do cliente alvo. Separe implementação e revisão. Registre capacidades sem suporte e pare a ação arriscada que depende delas. Um TOML válido não comprova isolamento.

<a id="n15--treat-models-mcp-and-global-install-text-as-prerequisites"></a>
## N15 · O que você precisa confirmar antes de usar?

- **Modelo.** A referência fixa três nomes. Isso não escolhe o especialista dinamicamente nem prova disponibilidade, qualidade ou orçamento. O Guardian herda o modelo da sessão principal, salvo alteração explicitamente autorizada e compatível.
- **Servidores de ferramentas (MCP).** `browser-debugger` declara endereço local e `docs-researcher` aponta para documentação remota. Confira destino, transporte, autenticação, operações permitidas, exposição de dados e contrato da ferramenta. O analisador não se conecta a esses servidores.
- **Instalação.** `visual-asset-generator` pede escrita e instalação npm global sem versão fixada apesar do modo somente leitura. Não execute essa configuração. Use recursos autorizados ou faça uma revisão separada da dependência e instalação. Este guia não instala servidor, pacote npm ou modelo.

<a id="n16--derive-indexes-and-routing-ownership-from-actual-files"></a>
## N16 · Quantos perfis estão mesmo disponíveis?

Conte os arquivos. A revisão tem 191 arquivos versionados e 175 perfis locais em 13 categorias. Em Developer Experience há 15. Os dois índices omitem `visual-asset-generator` e o principal indica 14. Em Meta & Orchestration há 11 locais. O total 12 inclui o link externo `pied-piper`.

No mapeamento corrigido de `performance-monitor`, procure S19 (capacidade e desempenho), S21 (observabilidade) e A00 (orquestração). O S15 anterior tratava de segurança da cadeia de fornecimento. Identificar responsáveis não comprova proficiência.

<a id="n17--reproduce-the-local-review-without-remote-execution"></a>
## N17 · Como repetir a análise local?

Na cópia do Guardian, indique o catálogo local revisado.

```text
python tools/guardian_upstream.py review --source-dir <local-voltagent-checkout>
python -m unittest discover -s tests -p test_upstream_review.py -v
```

Use uma pasta controlada pelo operador. A ferramenta não isola gravações hostis simultâneas. Ela limita tamanho, lê arquivos regulares e recusa links, pontos de nova análise e arquivos TOML sem registro, ausentes ou alterados. Só interpreta perfis após conferir todos os hashes.

Confira inventário, alertas de declaração e exceções de veracidade. Como terminou?

- `0` indica que a busca não encontrou redação bloqueante. Ainda não há permissão para importar, prova de competência ou liberação de produção.
- `2` indica análise concluída com padrões bloqueantes.
- `3` indica entrada inválida, alterada ou insegura.

Guarde a saída em relatório privado se necessário. A ferramenta não grava na origem ou no Codex. Instalação e sincronização remota continuam desabilitadas. Outra revisão exige análise humana das mudanças na lista de hashes e nos testes. Não há comando de busca remota, instalação, execução, configuração de plugins ou sincronização automática.

<a id="adoption-decision"></a>
## Que ideias vale levar para o projeto?

Adapte modos delimitados, contratos de resposta, fontes, mudanças mínimas e divisão de responsabilidades em paralelo. Indique o que ficou sem verificação. Evite promessas de superioridade, instalação global automática, suposições fixas de plataforma e exceções conflitantes.

Antes de ampliar o catálogo permanente, experimente roteiros por tarefa e avaliações realistas com pontuação independente. Contar personagens não mede qualidade.

Consulte a licença MIT e a atribuição em [avisos de terceiros](../../THIRD_PARTY_NOTICES.md). Este guia não copia arquivos de código da origem.
