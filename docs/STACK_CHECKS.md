# A ferramenta faltou ou o comportamento mudou?

<a id="explicit-native-stack-regression-checks"></a>

Um teste .NET terminou com erro. Antes de investigar o código, descubra se o SDK chegou a compilar o cenário. Registre ambiente e primeira divergência. Para ensaios mais amplos, veja a [aceitação de domínio](DOMAIN-ACCEPTANCE.md).

[Guia por função](GUIA.md)

## Qual comando devo escolher?

A primeira linha mostra a prévia. A segunda executa as três tecnologias. A última concentra o teste no PowerShell. Escolha uma pasta nova onde você tenha autorização para gravar. O verificador preserva relatórios existentes.

```powershell
python -B tools/guardian_stack_checks.py
python -B tools/guardian_stack_checks.py --run --out work/stack-run-001
python -B tools/guardian_stack_checks.py --run --stack powershell --out work/ps-run-001
```

`guardian_stack_checks.py` executa só os cenários fixos e revisados de `eval/stack-fixtures`. Os testes comuns com `unittest` simulam o protocolo. A compilação .NET exige execução explícita.

O verificador trabalha com cenários fixos. Não executa código candidato nem chama modelos. Também não instala ferramentas, abre navegadores, contata provedores ou muda configurações globais do Codex.

<a id="discriminating-scenarios"></a>

## Que diferença procurar em cada tecnologia?

| Tecnologia | Comportamento observado | O que ainda exige outro ambiente |
| --- | --- | --- |
| Node.js | Campo ausente ou nulo após serializar JSON, enumeração estrita ou tolerante, navegação de formulário inválido e preservação do texto digitado | Consumidores HTTP, frameworks, DOM, acessibilidade, tecnologia assistiva e interface real |
| .NET 8 com SDK e framework instalados | Injeção de dependências rejeita captura `singleton → transient → scoped`. A fábrica cria instâncias distintas e descartadas. Cancelar antes da gravação em memória impede o efeito. Depois da gravação, preserva a confirmação. | Banco real, Entity Framework, interrupções ASP.NET, gravação distribuída, provedores e produção |
| PowerShell 7 | Nomes literais com colchetes, `WhatIf` sem alteração, cancelamento antes da escrita e rejeição de redirecionamento em diretório ancestral | Outros tipos de redirecionamento do Windows, concorrência hostil, isolamento do sistema e scripts administrativos gerais |

Cada tecnologia tem um controle correto e quatro variantes defeituosas. Uma variante só demonstra o defeito esperado quando falha **na verificação prevista e com código 1**.

- **`FAILED`** indica divergência de asserção. Compare o identificador observado com o previsto.
- **`BLOCKED`** indica ferramenta ou protocolo indisponível. Erro de importação, tempo esgotado ou código 1 por outra causa não contam como detecção.

No teste PowerShell, uma junção no Windows ou um link simbólico compatível aponta para outra pasta dentro do próprio cenário. Não há limpeza recursiva. Se o sistema negar a criação, o controle registra `NOT_AVAILABLE` nesse item. A variante específica sai com código 3 e fica `BLOCKED`. Mantenha o sandbox. Só repita em outro ambiente se houver autorização para ele.

### O que o verificador prepara?

Ele limita os arquivos, verifica links, copia os cenários e volta a comparar os bytes após executar. Consulta versões e passa os argumentos diretamente, sem shell. Quando aplicável, desliga perfis, pré-carregamento do Node, telemetria, inclusão automática de caminhos, geração de certificados ASP.NET e servidores de compilação.

Para .NET, cria diretórios próprios de CLI, pacotes e cache. Desativa importações `Directory.Build` dos diretórios acima, limpa as fontes NuGet e dispensa `PackageReferences`. Restaura offline e usa `build --no-restore`. Se faltar SDK ou pacote de referência, registra bloqueio sem baixar substitutos.

<a id="evidence-and-scope"></a>

## O que guardar no relatório?

Confira os SHA-256 do cenário e do verificador, versões reais, códigos de saída e IDs que falharam ou ficaram indisponíveis. Separe o êxito do controle da rejeição esperada das variantes. Guarde as saídas e erros localmente, pois podem conter caminhos pessoais.

Os cenários não fazem chamadas externas. O ambiente determina o isolamento de arquivos e rede. Navegador, modelos, produção e isolamento do sistema continuam sem verificação. Testes sintéticos delimitados não certificam competência profissional, avaliação privada ou superioridade.

**Exemplo histórico.** No Windows, a primeira tentativa registrou bloqueio de redirecionamento e uma premissa incorreta no cenário `WhatIf`. A equipe corrigiu a premissa e preservou a exigência.

A execução autorizada final com Node 24.11.0, SDK .NET 10.0.403 para net8.0 e PowerShell 7.6.5 confirmou as 15 variantes, incluindo a junção real. Repita para outra revisão ou ambiente.

<a id="primary-references-used"></a>

## Onde conferir os conceitos?

- [Asserções estritas do Node 24.11.0](https://nodejs.org/download/release/v24.11.0/docs/api/assert.html) para diferenciar tipos.
- [Restauração .NET](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-restore) para conferir fontes e restauração implícita.
- [Injeção de dependências .NET](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/guidelines) para entender escopos e captura por singleton.
- [CmdletBinding no PowerShell 7.6](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute?view=powershell-7.6) para `SupportsShouldProcess` e confirmação.

As referências explicam as escolhas dos cenários. Elas não instalam dependências, concedem autoridade ou comprovam conformidade geral.
