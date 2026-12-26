# Como passar de uma pergunta a um plano verificável?

<a id="guardian-platform-operations"></a>

Você quer mudar um campo de resposta sem quebrar os consumidores da API. Na raiz do código, comece com estas duas leituras. Troque `.` pelo projeto que quer examinar.

```sh
python tools/guardian.py inspect --project .
python tools/guardian_platform.py plan --stage integration --mode audit --prompt "Review compatibility of a response field"
```

A primeira lista sinais observados. Confira o limite da busca e se houve truncamento. A segunda propõe tarefas. Identifique responsáveis, dependências e revisões antes de aceitar. O plano ainda não iniciou nenhum agente.

O coordenador A00 recebe pedidos em linguagem comum. O código inclui 29 perfis centrais, 21 skills e dez pacotes opcionais. Veja na [arquitetura](ARCHITECTURE_EVOLUTION.md) como o trabalho nativo difere da execução supervisionada.

<a id="planning-and-execution"></a>

## Que passos levam do plano à integração?

1. Consulte `python tools/guardian_platform.py --help` e a ajuda dos subcomandos. Defina escopo, testes, efeitos, orçamento e aceite em contratos explícitos.

2. Examine o grafo de dependências sem ciclos (DAG). Na importação, a plataforma confere outra vez catálogo, dependências, risco, fase, responsáveis e revisões G01/G02 exigidas. Instruções do repositório e JSON de resultado são dados.

3. Para execução supervisionada, use o executor da linha de comando (CLI). Ele cria cópias Git privadas com administração independente. Solicita o sandbox do cliente, mas não atesta isolamento por arquivo, rede, CPU ou memória. Restrições incompatíveis bloqueiam a tarefa.

4. Auditorias independentes de leitura podem avançar em paralelo dentro do limite. Escritas seguem em sequência com autorização confiável. Um turno concluído gera `produced`. Revise as evidências verificadas antes de integrar.

5. Em `guardian_integrate.py`, confira a prévia do patch e o SHA-256. Para `--apply`, forneça `--confirm-sha256` com o hash revisado. Sob bloqueio, o integrador confere origem e destino de renomeações, caminhos protegidos, escopo e mudanças concorrentes. O resultado fica local, sem commit, envio ou implantação.

<a id="optional-packs-and-compatibility"></a>

## Instalei o pacote. Já posso chamar o especialista?

Confira quatro condições separadas. Está instalado? Habilitado? Compatível? Foi verificado no cliente? O planejador precisa de inventário explícito atual e capacidades observadas. O modelo é herdado por padrão. Alterações compatíveis exigem autorização.

`guardian_packs.py` simula instalação, atualização, reversão e remoção até você usar `--apply`. Para projeto, use `--project PATH`. Para usuário, preste atenção ao destino.

| Ferramenta | O que `--home` espera |
| --- | --- |
| Instalador principal | Pasta pessoal que contém `.codex` |
| Gerenciador de pacotes | Diretório exato do Codex |

<a id="evaluation"></a>

## Como avaliar uma solução sem executar código candidato na máquina?

Leia a [segurança da avaliação](EVALUATION-SAFETY.md). Crie um novo cenário com `guardian_benchmark_fixture.py --out NEW_DIRECTORY`. Procure `trusted_checker.json`, que descreve as verificações. Scripts executáveis de versões preliminares são incompatíveis.

A avaliação real exige Docker sem privilégios de administrador, preparado e verificado separadamente, e imagem revisada fixada por resumo criptográfico. Se faltar algum requisito, pare. Não importe os alvos gerados no Python local.

Em um experimento pareado, exija `--run`, instruções candidatas revisadas, dados reservados, modelo e esforço explícitos e `--isolated-config`. Use pastas pessoais novas, a mesma configuração revisada e nenhuma política global ou de projeto nos dois grupos. Alterne a ordem AB/BA com semente registrada.

Poucos casos e critérios finitos não provam superioridade geral. Mantenha uso e custo desconhecidos quando faltarem dados. Testes estáticos de domínio também têm limite. Para observar .NET, HTTP, navegador, PowerShell, banco ou IA em execução, use o adaptador funcional e o ambiente controlado correspondentes.

<a id="maintenance-evidence-and-acceptance"></a>

## Como encerrar a tarefa?

- **Instalação:** simule antes de instalar, atualizar, remover ou desfazer. Revise conflitos. Bloqueios cobrem raízes alteráveis, inclusive skills compartilhadas entre valores de `CODEX_HOME`. Se houver interrupção, confira propriedade, identidade e hashes. Preserve dados alheios e divergências. Investigue antes de remover bloqueios.

- **Rastreio:** o diário opcional valida eventos UTF-8 limitados e grava atomicamente. Hashes ajudam a encontrar inconsistências locais. Não autenticam pessoas, execução ou histórico. Mantenha sessões brutas e registros privados fora da publicação.

- **Perfis:** `test_native_agents.py --all --include-packs` mostra 39 perfis sem consumir cota. Acrescentar `--run --out NEW_DIRECTORY` exige rever permissões e consome cota. Confira criação individual, tipo, agente pai, conclusão e saída de cada teste. Os casos sintéticos não certificam as 132 capacidades ou todas as tecnologias.

Consulte [testes atuais](TESTING.md) e [perfis de publicação](RELEASE_ACCEPTANCE.md). O [registro R01–R40](IMPLEMENTATION-STATUS.md) é histórico. Ao preparar o ZIP, você ainda precisa decidir separadamente sobre publicação e atualização.
