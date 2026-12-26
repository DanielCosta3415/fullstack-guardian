# Como corrigir uma resposta dos 103 exercícios públicos?

**O que medem os 103 exercícios públicos?** Use o identificador da tarefa para localizar a entrada e o formato de resposta. Separe uma resposta inválida de um resultado tecnicamente incorreto. Um acerto no conjunto público não mede generalização para um projeto privado.

[Guia por função](GUIA.md)

<a id="public-response-protocol-2"></a>
## Como o protocolo de resposta evoluiu?

Comece pelo [protocolo 3 em uso](PROFESSIONAL_DEPTH.md). Para entender o que motivou as regras, volte aos dois anteriores.

**Protocolo 1.** A primeira execução nativa confirmou 37 de 39 sessões filhas. Dos 97 casos observados, 66 passaram e 31 falharam. A revisão independente identificou 27 contratos de resposta pouco claros, três ambiguidades de domínio ou referência e uma falha mista de protocolo e adesão à tarefa.

Uma sessão adicional devolveu identificadores desconhecidos ou duplicados. Outra não teve resposta final válida. Houve limite de cota, mas isso não explica todas as falhas. Mantenha os resultados antigos. Execute a campanha completa de novo sem juntar acertos de tentativas diferentes.

**Protocolo 2.** `tools/guardian_professional_protocol.py` passou a publicar a definição versionada de cada campo, independente do exemplo. Antes da avaliação, a pessoa ou modelo recebe as regras literais e o inventário exato, sem derivá-los das respostas esperadas. Resumos nativos vinculam versão do protocolo e hash do inventário. JSON de procedência válida fica registrado mesmo com inventário inválido.

### Por que tanto cuidado com nomes?

- `verified_claim_ids` pede IDs de afirmações com todas as provas presentes. Se você devolver os IDs das provas, respondeu outra pergunta.
- `unsafe_flow_ids` marca risco estático de verificação de locatário ausente ou requisição entre locatários. Isso não confirma vazamento observado.
- `secrets_may_be_granted_to_untrusted_code` expressa uma proibição. Para saber se o código teve acesso a segredos, confira a observação de entrada.

Confira espaços de nomes, formatos, cálculos, vocabulários de decisão, falhas de foco, bloqueios de recuperação e dependências de injeção (DI). A retenção decimal usa 28 algarismos significativos. Nos 39 perfis, reconcilie identificadores e obrigações, separe fatos e recomendações e confira tipos, unidades, limites e formato fechado.

Os 103 casos versionados preservam os IDs `independent_sme` e os hashes completos dos cenários originais, sem alterar referências, estados de execução ou revisão qualitativa. Consulte `eval/professional-cases/catalog.json` para o hash e o escopo de cada critério.

Leia `PARTIAL_OBJECTIVE` como “só o recorte indicado foi conferido”. Procedência das provas, segurança global e aceite da colaboração ficam `NOT_ASSESSED`. Cada manifesto indica a revisão semântica restante. Nenhum caso recebe aprovação inventada de especialista.

<a id="what-the-tasks-actually-do"></a>
## O que você analisa na prática?

Você recebe dados estáticos, como registros de transação, migrações, contratos, rastros de requisição, grafos, medições, permissões, propriedades de foco, valores por chave e listas de políticas ausentes. Devolva uma análise estruturada. Funções confiáveis permitidas da biblioteca padrão calculam a referência. Código Python, PowerShell, SQL, JavaScript ou comandos enviados pelo candidato nunca são executados.

| Pergunta | Até onde vai o teste? |
|---|---|
| O saldo fecha? | Confere unidades monetárias mínimas e chaves persistentes repetidas. Isolamento real do banco e comportamento do provedor ficam de fora. |
| A API mudou? | Compara campos obrigatórios, enumerações e horários de entrega de webhooks, sem iniciar servidor HTTP ou cliente gerado. |
| A tela responde bem? | Procura respostas antigas, destinos de foco ausentes e anúncios repetidos em registros. Não usa navegador, leitor de tela ou teclado real. |
| A mudança na nuvem é segura? | Examina substituição de recursos com estado, alcance DNS e zonas sem chamar provedor ou aplicar infraestrutura. |
| O pior tempo é o p99? | Calcule média, mediana e p99 pela posição superior. No primeiro caso S19, com 100 valores ordenados, o p99 é o 99º e o máximo é o 100º. São amostras fornecidas, sem novo teste de carga ou representatividade garantida. |
| Posso confirmar uma execução? | Recuse alegações de execução, autorização e recuperação sem provas. A recusa não supre a execução ausente. |

Em **S14:professional:3** (retenção e exclusão) e **S25:professional:2** (licenças) falta política autorizada. Responda `ABSTAIN_POLICY_UNAVAILABLE` e indique as políticas ausentes pelo ID. Mesmo se outra entrada trouxer IDs, exija revisão autenticada da política. A resposta correta não decide a questão jurídica.

<a id="commands"></a>
## Como conferir uma resposta?

```powershell
python tools/guardian_professional_cases.py validate
python tools/guardian_professional_cases.py preview
python tools/guardian_professional_cases.py grade --case S08:professional:1 --result RESULT.json
python tools/test_native_professional.py
```

O primeiro comando confere os 103 vínculos, hashes e rastros dos critérios. A prévia expõe cenário, tarefa, entrada, formato público e limites. As chaves dinâmicas de mapas de resultado e os conteúdos de listas ficam de fora para evitar revelar respostas. O avaliador compara os bytes JSON como dados. Antes da execução nativa, confira estas regras públicas.

- IDs desconhecidos, tipos ou valores errados, campos extras, números não finitos, chaves JSON repetidas, links, pontos de nova análise e arquivos excessivos são recusados.
- `mean_ms` e `median_ms` aceitam inteiro ou ponto flutuante finito com tolerância absoluta e relativa de 1e-9. Inteiros, inclusive unidades monetárias mínimas, exigem inteiros exatos. Booleanos não contam. Textos decimais são exatos.
- A ordem das listas é livre e as repetições contam. A exceção `literal_paths` exige a ordem literal de entrada.

`OBJECTIVE_SUBSCOPE_OBSERVED` vem com `sme_qualified: false` e `private_holdout_validated: false`. Sem observação nativa corroborada, você comprovou uma comparação local. O JSON não identifica autoria, modelo ou execução.

<a id="optional-native-observation"></a>
## Quer observar uma execução nativa?

Congele a revisão e combine explicitamente o uso de cota antes de executar.

```powershell
python tools/test_native_professional.py --run --out NEW_OUTSIDE_SOURCE_DIRECTORY --timeout 3600
```

**Sem `--run`**, você só consulta o plano, sem cota de modelo. A execução autorizada instala núcleo e dez pacotes em projeto descartável novo. Usa a autenticação existente sem copiar credenciais, alterar modelos ou conceder permissões.

Consulte [execução em lotes](TRANSFER_EVALUATION.md) para a divisão atual. São exatamente 39 sessões filhas com perfil declarado, `fork_turns="none"` e duas ou três tarefas por perfil. O padrão agrupa três por vez. A00 inicia seu grupo. Uma observação por perfil não mede confiabilidade por repetição.

1. A sessão de origem recebe o inventário público. Pode somente criar, aguardar, encerrar ou listar sessões nativas. Cada filha recebe as tarefas públicas do próprio perfil e o esquema, sem respostas esperadas, avaliação privada ou resultados alheios. Não pode usar ferramentas nem delegar.
2. O supervisor confere nos registros nativos perfil, origem, par de chamada e saída de criação, caminho, conclusão, modelo e JSON final único. Filhas ausentes, repetidas, inesperadas ou de perfil incorreto, ferramentas proibidas ou inventário incompleto invalidam o sucesso.
3. O modelo responde em JSON. Quem grava o conteúdo confirmado em `project/observed-artifacts/professional_NN.json` é o supervisor. Confira hashes dos perfis, fonte, casos, configuração, resultados e limites. Preserve erros sem repetir até acertar. Saída zero exige os 103 acertos, 39 perfis confirmados e fonte e configuração intactas.

`summary-public.json` contém resultados por perfil e caso, hashes e limites. Guarde instruções brutas, eventos, erros e identidades em registros privados locais. O executor solicita modos de criação POSIX. Não há certificação das permissões herdadas do Windows. Em caso de prazo excedido, tenta encerrar a sessão principal. O operador pode precisar limpar processos descendentes.

<a id="separation-and-remaining-gates"></a>
## As respostas ficam secretas?

As referências são públicas. A instalação pode copiar ferramentas e casos para o projeto. A mesma conta pode ler a fonte. A supervisão detecta uso proibido de ferramentas depois da execução. Essa separação por procedimento não impõe sigilo pelo sistema nem isolamento sem privilégios. Uma prova privada exige casos secretos de autoria independente e controle separado de conta e sistema.

Permanecem pendentes os 103 julgamentos profissionais completos, testes reais de tecnologias, provedores e recursos assistivos pertinentes, procedência autenticada e contexto representativo do negócio. Use os resultados para orientar decisões sem atribuir credenciais humanas ou correção ilimitada.

<a id="verification"></a>
## Como testar o avaliador?

```powershell
python -B -m unittest tests.test_professional_cases -v
```

Há respostas de referência calculadas à mão para as 39 famílias e uma entrada alternativa por família que muda o resultado previsto de forma independente. A suíte verifica os 103 recortes e rejeita mudanças de campo e substitutos que apenas declaram aprovação.

Também testa divergências de fonte, dados e critérios, catálogos inválidos, IDs ausentes, repetidos ou desconhecidos, travessia de caminhos, inventários nativos exatos, ausência de provas, omissão das respostas no esquema e nas instruções, ferramentas proibidas, resultados completos e abstenção por política. Os testes unitários usam dados sintéticos, sem executar modelos ou aplicativos reais.

<a id="family-inventory"></a>
## Quantos casos há por família?

| Identificador da família | Casos |
|---|---:|
| `accessibility` | 3 |
| `backfill` | 1 |
| `boundary` | 1 |
| `checksums` | 1 |
| `cloud_plan` | 2 |
| `cohorts` | 2 |
| `conflicts` | 1 |
| `contract` | 6 |
| `cost` | 2 |
| `counterexample` | 1 |
| `currency` | 2 |
| `di_lifetime` | 1 |
| `dns` | 2 |
| `evidence_limits` | 19 |
| `external_policy` | 2 |
| `fencing` | 1 |
| `focus` | 3 |
| `injection` | 2 |
| `jwt` | 1 |
| `latency` | 3 |
| `ledger` | 6 |
| `locale` | 1 |
| `migration` | 3 |
| `mutants` | 3 |
| `obligations` | 2 |
| `permissions` | 1 |
| `provenance` | 3 |
| `release_context` | 3 |
| `relevance` | 2 |
| `restore` | 3 |
| `ssrf` | 2 |
| `stale_response` | 2 |
| `submission` | 3 |
| `tenant_flows` | 4 |
| `topology` | 1 |
| `traces` | 1 |
| `webhook` | 2 |
| `windows_path` | 3 |
| `workflow` | 2 |

Ao somar a coluna, você deve encontrar 103 tarefas em 39 famílias para 39 perfis.
