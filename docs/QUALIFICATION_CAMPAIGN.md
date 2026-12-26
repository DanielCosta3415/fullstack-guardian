# Como saber se já vale ampliar o uso?

**Que evidências justificam ampliar o uso?** Comece por uma tarefa representativa e defina o critério de interrupção. Se o ensaio local passar mas faltarem observações independentes, registre o resultado local e deixe a decisão de ampliar o uso em aberto.

[Guia por função](GUIA.md)

Imagine que o navegador detectou uma falha de foco. Quem encontrou o problema, o agente ou um teste preparado? O sucesso de uma implementação confiável mede o teste. Confira separadamente as cinco perguntas abaixo.

<a id="evidence-layers"></a>
## Qual evidência responde à sua pergunta?

| Pergunta | O que observar | Limite |
|---|---|---|
| O perfil executou? | Perfil real, sessão de origem, conclusão e resultados pedidos | Competência no domínio inteiro continua aberta |
| Transferiu o raciocínio? | Sessões novas, entradas variadas, respostas só no supervisor, formatos exatos e todas as tentativas | Ainda falta avaliação privada ou uso real da tecnologia |
| A tecnologia funcionou? | Motor ou navegador real, casos fixos confiáveis, controles válidos aceitos e defeitos esperados rejeitados pelo motivo certo | Outros projetos e agentes precisam de provas próprias |
| A equipe trabalhou em conjunto? | Produtor e consumidor distintos, obrigações fixas, testes recentes e desafios de omissão, reutilização e revogação | Identidade autenticada e isolamento pelo sistema ficam de fora |
| A versão pode avançar? | CI da revisão exata, procedência, G01/G02, recuperação e arquivos pessoais preservados | Sem certificação profissional universal |

Abra `docs/audit-role-remediation.json` e localize o ID entre os 67 itens originais. Para encerrar um item, cubra todo o critério no ambiente exigido e obtenha revisão distinta. Mesmo com 39 respostas válidas, os 63 critérios pendentes precisam de avaliação individual.

<a id="available-evaluation-entrypoints"></a>
## Qual ferramenta escolher?

- **Serviços.** `tools/guardian_service_checks.py` usa casos confiáveis de SQLite, HTTP local e operações criptográficas. Consulte [testes de serviços](SERVICE_CHECKS.md).
- **Interface.** `tools/guardian_browser_checks.py` abre um navegador real em ambiente novo. Eventos sintéticos de composição não exercitam o método de entrada do sistema (IME). Observar DOM e teclado não comprova o uso de leitor de tela. Veja [testes de navegador](BROWSER_CHECKS.md).
- **Repetição.** `tools/guardian_transfer_cases.py` e `tools/test_native_transfer.py` variam casos públicos e observam sessões novas por perfil. Leia [transferência](TRANSFER_EVALUATION.md) antes de consumir cota de modelo.
- **Cooperação.** Use `tools/test_native_agents.py` para o ensaio nativo básico, `tools/guardian_handoff.py` para aceite pelo consumidor e revogação de provas e `tools/guardian_coordination.py` para equipe e agendamento.

Onde houver prévia, comece por ela. A opção explícita de execução só permite o escopo local documentado. Trate respostas como dados. Elas não acrescentam comandos executáveis, privilégios, ferramentas ou destinos. Preserve erros de rede, dependências ausentes, travamentos e prazos excedidos. Nenhum deles demonstra que o teste detectou o defeito preparado.

<a id="repetition-and-independence"></a>
## Posso repetir só os erros?

Para relatar a campanha, fixe antes os casos, repetições, semente e regra de aceite. Não monte um conjunto favorável repetindo só falhas. Separe erros observados, resultados ausentes, verificações inconclusivas e falhas de leitura estrutural.

Informe acertos e total por perfil. Uma amostra pequena tem grande incerteza mesmo com todos os acertos. Repetir modelo e casos não comprova independência. Um gerador público com semente não cria prova privada. A revisão por outra IA ajuda a conferir resultados, sem substituir acreditação externa ou referência humana. Rankings exigem comparação equivalente.

Preserve modelo, esforço e autenticação habituais. Não troque conta, credencial, modelo ou esforço para escapar de um limite.

<a id="rollout-boundary"></a>
## Quando atualizar a instalação global?

Nesta campanha o operador escolheu `operator-autonomous`. A política admite pareceres distintos de IA G01/G02 e execuções nativas locais corroboradas em lugar da revisão humana e da máquina Codex remota dedicada. Mantém CI, integridade, procedência, recuperação, isolamento e relato fiel.

1. Simule a atualização atual e preserve configurações e perfis não gerenciados, byte a byte. Guarde material de reversão.
2. Aplique só a alteração gerenciada autorizada. Execute diagnóstico e testes globais e nativos reais. Um ensaio dentro do projeto continua limitado ao projeto.
3. Informe revisão, perfis, estado dos pacotes opcionais, escopo e pendências. Guarde relatórios e observações mutáveis na área local ignorada do projeto ou em pasta de saída explícita. Exclua do pacote sessões brutas, arquivos de autenticação, instruções pessoais e identificadores de conta.
