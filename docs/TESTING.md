# Testes do Guardian 2.4.4

Você alterou uma frase do guia. Precisa chamar 39 agentes para conferir se um link ainda funciona?

Para links internos e exemplos documentados, na raiz do código, use `python -B -m unittest discover -s tests -p test_documentation.py -v`. Depois leia a página como se fosse seu primeiro contato com o projeto. Um destino existente ainda pode apontar para a seção errada.

[Guia por função](GUIA.md) · [Validação dos agentes](VALIDATION.md) · [Migração](UPGRADE_240.md)

## Escolha o menor teste que responde à pergunta

Leia a primeira coluna e escolha uma linha. A última coluna mostra até onde o resultado permite ir.

| Pergunta | Comando | Alcance |
|---|---|---|
| O inventário é coerente? | `python tools/guardian.py validate` | 29 perfis centrais, 21 skills, 132 capacidades e 12 macrodomínios |
| Os perfis gerados estão alinhados? | `python tools/guardian_catalog.py` | 39 definições no catálogo |
| A documentação gerada mudou? | `python tools/generate_catalog_docs.py --check` | Compara a saída do gerador com `docs/CATALOG.md` |
| A versão está sincronizada? | `python tools/guardian_version_docs.py` | Títulos controlados, manifestos e início das notas. Não revisa o sentido de cada frase |
| A rota atende aos casos de regressão? | `python tools/guardian.py eval` | Cenários definidos na base |
| O pacote funciona localmente? | `python tools/verify_installed_runtime.py --temp-dir ./work/check` | Cinco verificações sem chamar modelos |
| A suíte Python está verde? | `python -B -m unittest discover -s tests -v` | Testes descobertos no ambiente atual. Registre omissões, falhas, erros e tempo |
| Os agentes realmente executaram? | [Validação nativa](VALIDATION.md) | Exige execução autorizada e evidência de cada sessão |

### A execução parou. Falhou?

Imagine que você viu 18 sucessos e o terminal fechou. Registre **18 casos observados e o restante pendente**. Para chamar algo de regressão, identifique o caso que falhou, o resultado esperado e a diferença encontrada.

A suíte completa pode levar dezenas de minutos. No verificador com `--suite`, a etapa interna tem limite de 2.400 segundos (40 minutos). A descoberta direta com `unittest` acima não usa esse temporizador externo. Guarde a saída completa em local apropriado.

Ao compartilhar o resultado, responda a estas perguntas.

1. **Onde?** Anote a revisão, o sistema e a versão do Python.
2. **Como?** Guarde o comando, os casos previstos e a duração.
3. **O que aconteceu?** Separe sucessos, falhas, erros, casos ignorados e itens que faltou executar. Remova dados privados antes de compartilhar.

### O teste teria detectado o defeito?

Um script que apenas imprime um exemplo pode sair com código zero mesmo com a aplicação quebrada. Compare um controle correto com um defeito conhecido. Em `AUDIT`, o teste deve revelar a falha prevista. Em `BUILD`, execute outra vez após a correção e confira o novo comportamento.

## Cobertura e histórico

Para conferir o código, use `python -m unittest discover -s tests -v`, `python tools/guardian.py validate` e `python tools/guardian.py eval`. A suíte inclui instalador, preservação de configurações, ciclo de vida, proteção de caminhos, roteamento, relatórios e empacotamento. Confira [comandos e limites por ambiente](UPGRADE_240.md).

### Quando o teste usa minha cota?

| Se você executar… | O que esperar |
| --- | --- |
| `python tools/test_native_agents.py` | Prévia sem chamadas de modelo. |
| O mesmo comando com `--run --out DIRETORIO_NOVO` | Teste básico real com conta Codex autenticada. Exige autorização e consome cota. |
| O mesmo comando com `--run --all --out DIRETORIO_NOVO` | Execução real dos 29 perfis centrais em sessões distintas, também com consumo de cota. |

A integração contínua (CI) sem credenciais testa código e instalação nas combinações de sistema e Python. Para avaliar um modelo em determinado cliente, observe uma execução nesse cliente. Nuvem, produção, recuperação real, navegador e as 132 capacidades em projetos reais exigem verificações específicas.

### Posso aproveitar os resultados antigos?

Use-os como referência. A preparação original no Windows exercitou os 29 papéis individualmente em casos controlados. A versão 2.1.0 acrescentou uma verificação nativa em instalação nova de projeto com A00, IAM, G01 e G02. Veja a [validação](VALIDATION.md) e a [evidência sem dados privados](evidence/windows-native.json). Registre sua revisão à parte.
