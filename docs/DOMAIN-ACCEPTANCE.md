# O que o teste funcional realmente executou?

**Uma pilha de tecnologia foi realmente executada?** Escolha um domínio, leia seus pré-requisitos e distinga três resultados. Uma ferramenta ausente bloqueia o ensaio. Um comportamento contrário ao esperado reprova o caso. Um sucesso cobre apenas a operação observada.

[Guia por função](GUIA.md)

Pense em uma transferência. Se o crédito falhar depois do débito, o dinheiro volta? Para observar isso de verdade, `tools/guardian_domain_native.py` provoca uma falha em uma base descartável. O executor só aceita casos sintéticos revisados e delimitados nos oito domínios. Você não pode fornecer código ou declarar sucesso por conta própria.

Na raiz do repositório, com Python 3.11 ou superior, experimente os comandos abaixo.

```sh
python -B tools/guardian_domain_native.py --temp-dir /short/disposable/path --out domain-acceptance.json
python -B -m unittest discover -s tests -p test_domain_native.py -v
```

Escolha um diretório temporário gravável, de preferência com caminho curto no Windows. O executor remove ao final os bancos de dados, arquivos de compilação e perfis temporários de navegador que criou ali.

**Como ler a saída?** `BLOCKED` indica ambiente ausente ou acesso negado pelo sistema e retorna código diferente de zero. `FAILED` indica que o comportamento violou uma condição esperada. Consulte hashes da fonte, resultados individuais, escopo e limites no relatório local. Ele não inclui documentos pessoais, credenciais ou sessões. Também não assina nem autentica outro ambiente.

## Escolha uma pergunta para investigar

| Domínio | O que você observa | Pré-requisitos e limites |
|---|---|---|
| .NET (3) | Como o programa reage ao estouro numérico? Compila C# localmente, calcula com `long`, captura o estouro verificado e acompanha o cancelamento. | SDK .NET com referências `net8.0`. Sem fontes NuGet, auditoria ou downloads. Não cobre ASP.NET. |
| API (5) | Como o servidor trata espaços, nome vazio, tipo errado, campo desconhecido e JSON malformado? Envia requisições HTTP a `127.0.0.1` em porta escolhida pelo sistema. | Permita a escuta local. Sem serviço externo ou implantação. Autenticação, carga e TLS ficam de fora. |
| Finanças (7) | A transferência em unidades mínimas conserva os saldos? Testa repetição idêntica e conflitante, rejeição de fração e booleano, saldo insuficiente e reversão após falha de crédito. | SQLite do Python, saldos sintéticos. Sem garantia de idempotência distribuída, concorrência entre serviços ou conformidade regulatória. |
| Dados (3) | Se surgir uma chave duplicada na migração, o esquema e as linhas voltam ao estado anterior? Confira as linhas reais e a origem intacta. | SQLite do Python. Outros bancos, grandes volumes e recuperação de produção ficam de fora. |
| Interface (4) | A árvore de acessibilidade mostra Email e Save? O teste usa Enter com endereço inválido e válido e confere a resposta dinâmica. | Node e Chrome, Edge ou Chromium instalado. Veja os limites abaixo. |
| PowerShell (3) | `WhatIf` evita criar arquivos e preserva um existente? A aplicação explícita escreve os bytes previstos? | `pwsh` ou Windows PowerShell, função revisada `SupportsShouldProcess`. Sem comprovação da confirmação interativa ou segurança de scripts elevados. |
| Plano de nuvem (5) | A política aceita leitura limitada e rejeita ação curinga, acesso público, ação destrutiva e campo desconhecido? | JSON local, sem credenciais, provedor ou mudança de infraestrutura. Não valida a semântica do Terraform ou do provedor. |
| IA (4) | A busca determinística extrai um fato com citação, ignora instrução recuperada, exclui um marcador privado sintético e se abstém sem provas? | Sem chamada de modelo. Não comprova resistência de um LLM à injeção de instruções nem testa RAG implantado. Rótulos de origem não provam procedência criptográfica. |

No ensaio de interface, o Chromium abre um perfil descartável com isolamento ativo e canais anônimos do protocolo CDP. Não usa downloads, extensões, perfis existentes nem `--no-sandbox`. O teste bloqueia requisições da página e usa proxy local inativo e mapeamento DNS. Isso limita o navegador sem certificar isolamento de rede do sistema, leitores de tela ou conformidade WCAG integral.

## O que aconteceu no ensaio inicial do Windows?

Passaram **34 verificações nos oito adaptadores**, sem bloqueios ou falhas. Os 15 testes portáteis de regressão também passaram sem saltos na execução nativa autorizada separadamente. Em ambiente restrito, a suíte portátil pode pular rede local ou navegador. A CLI de aceite retorna erro se qualquer adaptador pedido ficar bloqueado.

Os arquivos `TASK.md`, aplicativos de exemplo e `oracle.json` recebem `NOT VERIFIED` até que se verifiquem as tarefas de edição por modelo. `guardian_domain_checks.py` valida observações estáticas. Execução nativa dos agentes e avaliação A/B de modelos também exigem suas próprias provas.

**Faltou uma dependência?** Solicite a instalação pelo processo autorizado do ambiente e repita o comando. Guarde o relatório. O executor não instala ferramentas, recebe código externo ou reduz o isolamento. Nunca substitua os casos por código de modelo para rodá-lo na máquina local.

<a id="windows-cli-restriction-probe"></a>
## Como verificar a restrição da CLI no Windows?

Use `python -B tools/guardian_client_probe.py --out NEW_EMPTY_DIRECTORY` em uma pasta nova e vazia. Essa verificação separada não consome cota. Ela chama `codex sandbox` com perfil sintético nomeado via `-P` e configuração TOML via `-c`. Consulte o [guia de permissões](https://learn.chatgpt.com/docs/permissions) e o [esquema](https://learn.chatgpt.com/docs/config-schema.json).

O perfil mantém requisitos gerenciados. Nega leitura e gravação de arquivos sintéticos externos e acesso de comandos à rede. Restringe a leitura ao ambiente mínimo e à pasta do Python, com gravação no espaço sintético.

A CLI Windows **0.163.0-alpha.10.2** aceitou a sintaxe e recusou o início com `Restricted read-only access requires the elevated Windows sandbox backend`. Como interpretar?

- `UNSUPPORTED` vale para o isolamento estrito do sistema de arquivos nesse mecanismo. O processo filho não iniciou. As demais capacidades ficaram `unknown`. Uma negação isolada tampouco certificaria todo o ambiente.
- Início bloqueado ou incompatível retorna código diferente de zero. Compartilhe somente o `report.json` público, com diagnósticos tratados e hashes. Revise localmente e mantenha fora da publicação a pasta descartável `private/` com saídas brutas e caminhos.
- A ferramenta não altera perfis globais, contas, firewall ou mecanismos do sistema. Habilitar outro mecanismo no Windows exige operação autorizada separada.
