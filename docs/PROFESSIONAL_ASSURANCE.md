# Como você confere a entrega de um especialista?

**O que um contrato exige do especialista?** Comece pelo resultado que a equipe precisa aceitar. Por exemplo, ao revisar uma API, identifique consumidores, mudança observável e teste de compatibilidade. Vincule cada conclusão a uma obrigação do contrato e ao artefato entregue.

[Guia por função](GUIA.md)

Os contratos respondem aos achados N01–N18 da [auditoria histórica](COMPLETION-STATUS.md). Um perfil pode estar implementado e até carregar no cliente. Ainda falta mostrar o que consegue fazer em uma tarefa e em quais condições.

<a id="contracts-and-planning"></a>
## Antes de distribuir o trabalho, que obrigação você quer cumprir?

Imagine que uma API passe a exigir o idioma do usuário. Quem verifica o impacto internacional? S07 cobre internacionalização (i18n). G01 e G02 investigam e revisam, sem implementar.

Compare os 39 contratos de `core/professional-contracts-v1.json` com as 132 entradas da taxonomia de capacidades. Palavras de roteamento ajudam a encontrar perfis. Uma ferramenta obrigatória, condicional ou opcional ainda precisa estar disponível e autorizada.

A sessão principal assume A00, interpreta contexto, obrigações e riscos e pode resolver tarefas simples diretamente. O roteador sugere a menor equipe relevante. Confirme cada responsável de etapa ou explique a escolha de não delegar. Palavras-chave sozinhas não garantem interpretação correta.

Planos importados recompõem vínculos, pontos de controle, risco e orçamento. Cada tarefa inclui a proposta de obrigação derivada do pedido e as obrigações explícitas pertinentes. Confira a cobertura. O plano vincula o hash do contrato completo e os campos do resultado.

Mudou a missão, o método, a capacidade ou a entrega? Refaça o plano mesmo que o checkpoint continue igual. Consulte `guardian.py route --help` e `guardian_platform.py plan --help` para etapas e arquivo de intenção revisado.

<a id="results-and-integration"></a>
## A tarefa terminou. Você já pode integrá-la?

1. **Confira os 12 campos.** Tarefa, agente, versão, obrigações, artefatos, fatos, hipóteses, decisões, verificações, incógnitas, riscos e repasse. A CLI exige esse formato fechado. Cite caminhos relativos e hashes reais. Deixe explícito o que falta.
2. **Confira a execução.** Quem produziu não pode declarar verificação ou aceitar o próprio repasse. O supervisor compara a saída estruturada com eventos da CLI, bytes e verificações autorizadas.

   Argumentos, diretório relativo e resultados observados de forma independente precisam coincidir. Saída ausente, arquivo alterado, obrigação bloqueada ou risco material novo impedem a verificação. O operador informa a identidade dos revisores, sem autenticar credenciais profissionais.
3. **Escolha o modo.** O padrão é supervisionado, mesmo quando falta o fluxo. O modo manual exige `--mode manual --acknowledge-unverified` e o hash exato do patch revisado. Recusa reclassificar uma execução supervisionada e registra `NOT_VERIFIED_BY_SUPERVISOR`. Nenhum modo cria commit, envia ou implanta.

<a id="evaluation-layers"></a>
## Qual teste responde à sua pergunta?

- **Os controles funcionam?** Confira contratos estáticos e regressões.
- **O perfil executou?** O teste nativo básico confirma identidade, conclusão e verificações relacionadas. No esquema 2, o defeito preparado precisa provocar a asserção esperada. Código 1 genérico não basta.
- **Resolveu o caso público?** O executor estruturado prevê 39 perfis com duas tentativas novas por perfil. Os 103 cenários abertos para especialistas ficam em outra camada.
- **O julgamento é adequado?** Um especialista independente precisa avaliar os artefatos reais. Ter um enunciado não comprova aprovação.
- **Generaliza?** Casos privados reservados e avaliação calibrada por especialistas exigem processo próprio. A comparação A/B depende da decisão do usuário sobre autenticação isolada.

`test_native_qualification.py` mostra a prévia sem gastar cota. Com `--run --out NEW_DIRECTORY` usa autenticação existente e modelo herdado. Instala núcleo e pacotes apenas em projeto descartável. A supervisão confere origem, perfil, tentativa, criação, conclusão, modelo, JSON final e condições posteriores.

As respostas de referência ficam fora do projeto filho. Permissões herdadas de leitura não garantem isolamento pelo sistema. O conjunto é público e os registros JSON não autenticam credenciais.

Registre revisão, perfil, modelo, executor, tecnologias, conjunto e repetições. Preserve erros, falta de cota, sessões ausentes e divergências. Se um caso for ambíguo, crie outra versão. Não ajuste a referência para aprovar uma resposta nem transfira um resultado entre commits.

Antes da execução, a validação aceita um subconjunto de JSON Schema com objetos fechados, campos obrigatórios, tipos escalares, listas e enumerações. Rejeita regras sem suporte, esquemas inválidos, referência de tipo incompatível e booleanos no lugar de inteiros.

**Exemplo histórico.** No commit `bd23370`, conjunto 1.0.0, houve 78 sessões filhas confirmadas e 71 acertos exatos. Em 34 de 39 casos, as duas tentativas acertaram. Duas revisões independentes dos 39 cenários encontraram leituras concorrentes nos cinco casos divergentes e ambiguidades até em acertos.

A versão 1.1.0 esclareceu sujeito, unidades, premissas e valores exigidos ou observados para o futuro. Preservou todas as respostas de referência, as 103 propostas abertas e as falhas históricas. Novas execuções medem regressões públicas.

<a id="cooperation-and-scope"></a>
## Como encerrar uma divergência?

Associe a entrega final aos requisitos, confira os repasses e use provas para decidir. Serialize escritas compartilhadas. Leituras independentes podem ocorrer em paralelo dentro dos limites reais. Se ferramenta ou isolamento forem incertos, bloqueie a parte dependente e continue o trabalho independente autorizado. Carregue apenas as skills e o contexto necessários.

Limite a qualificação ao trabalho medido e reavalie após mudanças relevantes. Quantidade de perfis e esforço do modelo não provam competência em toda a área nem garantem comportamento futuro em produção.
