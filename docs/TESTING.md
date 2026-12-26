# Testes do Guardian 2.4.3

## Escolha o menor teste que responde à pergunta

Execute a partir da raiz do código. A coluna final delimita o que cada sucesso permite afirmar.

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

Para uma mudança pequena, selecione primeiro a regressão relevante. A suíte completa pode levar dezenas de minutos. O verificador com `--suite` limita a etapa interna a 2.400 segundos. A descoberta direta acima não usa esse temporizador externo. Preserve a saída completa e diferencie uma interrupção de uma reprovação.

**Modelo de registro.** Informe revisão, sistema, versão do Python, comando, casos previstos e observados, duração, falhas e lacunas. Uma execução interrompida após 18 sucessos significa 18 casos observados e restante pendente.

## Cobertura e histórico

Consulte [os comandos e limites de cada ambiente](UPGRADE_240.md). Os resultados de versões anteriores abaixo são históricos.

Execute `python -m unittest discover -s tests -v`, `python tools/guardian.py validate` e `python tools/guardian.py eval`. A suíte inclui instalador, preservação de configurações, ciclo de vida, proteção de caminhos, roteamento, relatório e empacotamento.

Os 29 papéis foram executados individualmente em casos controlados na preparação original Windows. A release 2.1.0 acrescenta smoke nativo em instalação de projeto nova (A00, IAM, G01, G02). Consulte [VALIDATION](VALIDATION.md) e [evidência sanitizada](evidence/windows-native.json).

`python tools/test_native_agents.py` não consome quota. Com `--run --out DIRETORIO_NOVO`, a suíte executa o smoke; `--run --all --out DIRETORIO_NOVO` exige todos os 29 agentes em sessões distintas. Somente as execuções nativas com `--run` usam a conta Codex autenticada e consomem cota. Não fazem parte do CI sem credenciais.

Exit 0 de um script que apenas imprime uma fixture não valida comportamento de aplicação. Defeitos intencionais devem falhar nos casos AUDIT; correções BUILD precisam passar após as mudanças.

Cloud, produção, recuperação real, navegador e todas as 132 capacidades de projetos reais continuam dependentes de verificação apropriada. A matriz do GitHub testa código e instalação com Python em cada OS, não a execução do modelo em todos os clientes.
