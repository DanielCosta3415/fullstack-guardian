# Como comparar duas soluções sem executar código na sua máquina?

**Onde avaliar uma solução produzida pelo modelo?** Trate a solução como entrada não confiável. A validação de formato pode ocorrer como leitura de dados. A execução requer o ambiente isolado descrito abaixo. Não execute o candidato na máquina local para contornar um bloqueio.

[Guia por função](GUIA.md)

O avaliador nunca executa um verificador externo nem importa o código gerado no computador local. `python -I` sozinho não isola o sistema. Se encontrar verificadores executáveis antigos, regenere os casos com `python tools/guardian_benchmark_fixture.py --out <new-directory>`.

<a id="preconditions-for-real-grading"></a>
## O ambiente está pronto?

Peça ao administrador que prepare Docker em modo **rootless** (sem administrador), cgroup v2 com limites efetivos e imagem Python local revisada. Defina `GUARDIAN_GRADER_IMAGE` com `repository@sha256:<64 hex characters>`. Tags mutáveis são recusadas. O avaliador não instala Docker, inicia serviços, baixa imagens, muda permissões ou eleva privilégios.

Execute `python -c "from tools.guardian_grader_sandbox import probe; print(probe())"`. Recebeu `available: false`? Registre **NOT VERIFIED** e pare.

### O que o diagnóstico confere?

- Serviço sem privilégios, filtro seccomp integrado e hash da imagem local.
- Contêiner de prova com usuário 65534, processo 1 em espaço de processos privativo, seccomp ativo, proibição de novos privilégios e nenhuma capacidade efetiva.
- Raiz somente leitura e rede limitada ao próprio ambiente. Máximos de 128 MiB de memória, 32 processos e 0,5 CPU. Se o cgroup não aplicar os limites, a avaliação fica bloqueada.

Sem esse mecanismo, os testes locais de isolamento e correção podem ser pulados. O aceite hospedado obrigatório rejeita qualquer salto. Confira o relatório da revisão.

Os testes separam rejeição pela árvore sintática (AST) e isolamento real. Uma prova privada de escrita em área somente leitura testa diretamente o sistema. Outra usa uma função pura aceita com ciclo infinito para verificar o limite de tempo dentro do contêiner.

### O que entra no contêiner?

Cada vetor recebe um contêiner novo. Só entra uma cópia limitada e validada do alvo. Um invólucro privado mantém o diretório de entrada 0555 e um `target.py` 0444 legível pelo usuário do contêiner sem mudar permissões da fonte. Originais vizinhos, respostas esperadas, pasta pessoal, credenciais, socket do Docker e rede ficam de fora.

A entrada é somente leitura e links são recusados. Todas as capacidades são removidas, com `no-new-privileges`. A gravação usa `tmpfs` de 8 MiB sem execução. A saída capturada tem limite de 64 KiB. Cancelamento ou prazo excedido força a remoção do contêiner nomeado no servidor. Se não houver confirmação, pare e mantenha a cópia privada para recuperação pelo operador.

A implementação do Docker e a imagem revisada continuam na base de confiança. Fixar o hash identifica a imagem sem garantir segurança. O serviço hospedado descartável não cria ponte ou regras NAT. Cada avaliação usa `--network=none`.

**Sua organização exige AppArmor confinado ou controle obrigatório de acesso?** Mantenha a avaliação bloqueada. Este mecanismo usa `apparmor=unconfined` pelas [limitações do Docker rootless](https://docs.docker.com/engine/security/rootless/troubleshoot/#known-limitations). O seccomp integrado é obrigatório. O avaliador não altera AppArmor global nem perfis do sistema.

<a id="oracle-contract-and-intentionally-limited-target-language"></a>
## Quem decide se a resposta está certa?

O **oráculo** guarda a resposta esperada com o supervisor. No JSON de `schema_version: 2`, cada caso lista verificações nomeadas e vetores limitados. Cada vetor informa arquivo Python de nível superior, função, argumentos JSON e valor ou exceção esperada.

Imagine receber `true` quando a tarefa exige o inteiro `1`. O avaliador distingue esses tipos. Exige o conjunto exato e completo, verifica todos os vetores e rejeita chaves repetidas, números não finitos, documentos múltiplos e término anormal ou por prazo. `turn.completed`, `exit 0`, uma declaração do modelo ou campo `passed` não pontuam sozinhos.

### Por que aceitar tão pouco Python?

Código arbitrário pode alterar o avaliador no mesmo processo ou forjar resultados. Antes da execução, só passam funções puras revisadas estruturalmente. A lista permitida inclui operações de tipos e coleções e métodos comuns de texto, listas e conjuntos.

Ficam de fora importações, atributos privados ou internos de execução, chamadas arbitrárias, efeitos no módulo, substituição de funções internas, `SystemExit`, `os._exit`, sucesso impresso e introspecção do ambiente.

- A fonte tem limite de 16 KiB antes da leitura. Um auxiliar interrompível analisa até 4.096 nós e profundidade 64 em até três segundos, sem executar o alvo.
- Em POSIX, o auxiliar recebe até dois segundos de CPU. Linux limita ainda o espaço de endereços a 256 MiB. Em Windows e macOS, os orçamentos de entrada limitam estruturalmente a memória, sem comprovação de limite por Job Object.

Código sem suporte fica **NOT VERIFIED**. Não há isolamento universal para Python nem alternativa mais permissiva. Casos adversariais inéditos, comportamentos e invariantes de mutação fora dos vetores permanecem em aberto.

<a id="paired-experiment-controls"></a>
## O que manter igual em um experimento A/B?

1. Para uma comparação real, use `--run`, modelo e esforço explícitos, orientação revisada, conjunto versionado com `split: holdout` e `--isolated-config` apontando para pasta com `config.toml`. Não copie `auth.json`. Uma chave de API explicitamente configurada no ambiente pode autenticar a CLI.
2. Use raízes Git limpas e controladas sem políticas `AGENTS.md`, `.agents` ou `.codex`. Exclua perfis e skills globais. Cada amostra recebe HOME, USERPROFILE e CODEX_HOME novos e cópia da configuração revisada.
3. Embaralhe os casos com `--seed` e alterne AB/BA. Mantenha modelo, esforço e hashes de configuração e dados iguais. Registre hashes das orientações, verificador e eventos, modelo solicitado, repetições, tokens observados e duração. O nome solicitado não atesta a revisão resolvida pelo provedor. Não invente custo.
4. Cancelamento, excesso de saída ou prazo encerram as árvores de processos da CLI. As cópias de trabalho são removidas em blocos `finally` sem integrar mudanças à fonte dos casos.

O analisador reamostra grupos por caso com bootstrap, semente 0 e 2.000 reamostragens. Repetir o mesmo caso não cria evidências independentes. Poucos casos reservados, diferenças de instruções e variações do provedor limitam conclusões causais ou de superioridade geral. Separe desenvolvimento e avaliação reservada, preserve falhas e revise antes de promover políticas.

<a id="domain-corpus"></a>
## E se a tarefa usar outra tecnologia?

`eval/domain-fixtures/catalog.json` reúne .NET, API, finanças, dados, interface, PowerShell, planos de nuvem e IA. Há entradas defeituosas e contratos esperados independentes fora da área proposta para o modelo.

O caso financeiro em Python puro pode usar o mecanismo restrito acima. Para .NET, HTTP, navegador, PowerShell e SQLite, consulte [adaptadores nativos e aceite de domínio](DOMAIN-ACCEPTANCE.md) e os resultados da revisão. Nuvem verifica política offline e IA faz busca determinística. Os casos não validam modelos ou provedores ao vivo nem autorizam implantação ou transação financeira real.
