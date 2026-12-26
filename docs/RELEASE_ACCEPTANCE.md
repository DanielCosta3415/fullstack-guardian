# Como decidir se uma versão pode sair?

**O que falta para publicar uma versão?** Fixe a revisão, o ZIP e a política. Se o conteúdo mudar após os testes, identifique as evidências invalidadas e refaça as verificações afetadas. Um ZIP preparado localmente não representa uma publicação.

[Guia por função](GUIA.md)

Imagine que você corrigiu só o número da versão no manifesto depois dos testes. Pode aproveitar a aprovação anterior? A mudança gera outro commit. Vincule cada resultado ao commit final e ao ZIP exato. Compilar o pacote ou receber parecer local de IA não promove a versão a estável.

<a id="release-profiles"></a>
## Qual política o operador escolheu?

- `strict` continua sendo o padrão compatível. Exige aprovação humana da proposta de mudança (PR) e execução nativa remota dedicada.
- `operator-autonomous` depende de uma escolha explícita do operador que exclui essas duas atividades. Registre essa decisão. A [política autônoma](AUTONOMOUS_RELEASE_POLICY.md) exige execução local comprovada de 39 perfis e pareceres nativos independentes G01 e G02.

Ambas mantêm integração contínua (CI), avaliador isolado e procedência assinada do ZIP exato como requisitos remotos. Se faltar infraestrutura, a ferramenta não muda de política.

<a id="required-release-evidence-for-strict"></a>
## Se você usa `strict`, o que precisa reunir?

1. Matriz completa de CI e testes reais do ambiente instalado no commit final.
2. Teste nativo local dos 39 perfis com verificações nos diretórios reais dos casos. Em seguida, artefato do fluxo nativo explícito no mesmo commit, sem dados privados. Observações públicas de raciocínio estruturado são outra avaliação.
3. Aceite do avaliador isolado sem pular testes do mecanismo.
4. G01 e G02 independentes, mais aprovação humana atual, autorizada e independente da PR.
5. Procedência da compilação via GitHub OIDC verificada para o ZIP baixado e o commit.
6. Instalação, atualização, reversão e remoção desse pacote remoto em layouts descartáveis de usuário e projeto, preservando configurações existentes.
7. Decisão explícita do operador.

Use `tools/guardian_release_gate.py --verify-external` para conferir fluxos, artefatos, revisões e procedência assinada do GitHub. Nunca fabrique aprovação em JSON, simule uma pessoa independente ou apresente registros locais como execução remota.

<a id="requirement-matrix-and-decision-receipt"></a>
### Como interpretar o recibo?

`core/release-policy-matrix-v1.json` define os requisitos de `inspect`, da verificação externa e da saída `requirement_receipt`. Linhas ausentes, duplicadas ou enfraquecidas são rejeitadas. Leia a obrigação, o método e as referências concretas antes de interpretar o estado.

| Estado | Como ler |
|---|---|
| `verified_external` ou `verified_local` | Confira a prova externa ou local indicada. |
| `not_verified` | A comprovação continua pendente. |
| `manual` | A ferramenta não verificou o item. Exija a prova manual, mesmo se o modelo alegar sucesso. |
| `not_applicable` | Confira o motivo da exclusão na política escolhida. |

**Armadilha frequente.** A verificação externa passou, mas a CLI saiu com código 2. Uma chamada antiga de `strict` pode verificar fluxos remotos, revisão humana e procedência sem os dois pareceres. Nesse caso você verá `external_checks_passed=true`, `policy_acceptance_passed=false` e `independent_G01_G02` em `pending_verifier_checks`.

Nas duas políticas informe `--advisory-review G01.json --advisory-review G02.json`. Vincule sessão e declarações como descreve a [política autônoma](AUTONOMOUS_RELEASE_POLICY.md). Pareceres incompletos, repetidos, antigos, sem resposta final vinculada ou aprovação JSON importada falham. Os registros locais continuam mutáveis pela mesma conta. A escolha de política não autentica pessoas nem amplia o isolamento.

`policy_acceptance_passed` cobre apenas `AUTOMATED_VERIFIER_REQUIREMENTS_ONLY`, todas as verificações locais e externas da matriz escolhida. Já `complete_release_acceptance_passed` fica falso enquanto houver obrigações manuais pendentes.

Guarde com a versão as provas do teste local preliminar em `strict`, da instalação e recuperação do ZIP remoto assinado nas duas políticas e da decisão do operador. A CI testa pacotes próprios. Ainda é preciso testar a recuperação do ZIP baixado. O verificador não autentica decisões manuais, publica ou autoriza produção.

<a id="native-runner-provisioning"></a>
## Como preparar a máquina de execução nativa?

Registre primeiro o fluxo manual na branch padrão do repositório. Dispará-lo antes disso em outra branch não resolve. Evite integrar mudanças alheias só para preparar o fluxo.

Use uma máquina Windows dedicada, descartável e autenticada, com etiqueta `guardian-native`, commit revisado, login Codex autorizado e acesso previsto ao repositório. O registro, a máquina virtual e o login precisam de autorização e ciclo de vida próprios.

Não copie `auth.json` do desenvolvedor para o executor hospedado nem o armazene como segredo do repositório. Não registre uma estação pessoal como executor persistente de repositório público durante a instalação. Consulte [execução manual](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) e [segurança dos executores](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).

<a id="artifact-preparation-and-verification"></a>
## Como verificar o arquivo que o leitor vai baixar?

1. Dispare `release.yml` explicitamente na branch revisada. Isso prepara um artefato assinado sem publicar uma versão no GitHub.
2. Baixe `guardian-release` em uma pasta nova. Confira a atestação do GitHub com repositório, hash da fonte e fluxo assinante. Antes de extrair, verifique a lista de arquivos, todos os hashes do manifesto e o CRC.
3. Use `tools/verify_distribution.py` do pacote baixado com `--temp-dir` curto dentro da área de trabalho. Teste usuário, projeto e dez pacotes em locais descartáveis. A instalação global real permanece intacta.
4. Guarde ID do fluxo, commit, hash do artefato, manifesto e relatório.

A construção canônica usa bytes versionados de uma cópia limpa. Conversões de fim de linha CRLF podem alterar o hash mesmo com Git limpo. Nunca transfira a assinatura da CI para outro ZIP local.

<a id="global-update-and-rollback"></a>
## E se precisar voltar à versão anterior?

Simule o instalador do pacote aceito. Preserve recibo, configuração pessoal e backups. O instalador reconhece diferenças antigas de cabeçalho ou quebra de linha das políticas v2.0 e v2.1 apenas com instruções idênticas e não vazias. Pare e revise se o sentido mudou, os marcadores estão incorretos ou houve edição de arquivo gerenciado ou configuração.

Os bytes pessoais fora do bloco continuam intactos. A reversão transacional restaura o arquivo anterior inteiro, inclusive a formatação.

Só aplique a atualização global após decisão de lançamento e permissão do sistema de arquivos. Rode diagnóstico, catálogo e avaliação. Confira a propriedade dos pacotes opcionais e a descoberta nativa real dos perfis. Ganchos globais exigem opção explícita e análise de confiança nativa. Instalar agentes ou skills não os ativa automaticamente.

<a id="qualification-and-product-claims"></a>
## O que você pode dizer sobre competência?

Use `guardian_professional_review.py` para artefatos e critérios dos 103 cenários públicos. Separe sugestões de IA, pareceres externos sem autenticação e verificações objetivas. Um JSON não autentica uma pessoa nem prova especialização.

Uma avaliação privada requer conta e sistema controlados por avaliador independente e casos secretos. Comparação A/B real exige autenticação isolada explícita. Sem esses recursos, mantenha as conclusões pendentes.

<a id="explicit-independent-reviewer-without-repository-write-access"></a>
## O revisor precisa poder escrever no repositório?

Em `strict` o operador pode repetir `--trusted-reviewer LOGIN` para identificar contas confiáveis nessa execução. Não há conta pessoal padrão. Conversa, PR, JSON local e artefatos não atribuem confiança. Veja como indicar o revisor.

```powershell
python tools/guardian_release_gate.py --verify-external --repo OWNER/REPO --revision EXACT_COMMIT --artifact EXACT.zip --ci-run CI_ID --native-run NATIVE_ID --grader-run GRADER_ID --pr-number PR_ID --trusted-reviewer LOGIN --advisory-review G01.json --advisory-review G02.json
```

Substitua `LOGIN` pela conta escolhida pelo operador e os demais parâmetros pelos valores da revisão. Aponte os dois arquivos de parecer para os registros verificados. A opção reconhece uma revisão existente no GitHub mesmo com associação `NONE`, sem precisar de permissão de escrita. Ela não convida, concede acesso, solicita revisão, envia mensagens ou cria aprovação.

Confira estas condições antes de concluir.

- A conta é `User`, diferente do autor da PR mesmo ignorando maiúsculas. Precisa ter registrado `APPROVED` no commit exato. A sintaxe do login é validada antes da rede. As autorizações `OWNER`, `MEMBER` e `COLLABORATOR` continuam disponíveis.
- Vale a última decisão de cada conta. Revisão descartada ou pedido de alteração revoga a aprovação anterior. Um pedido autorizado pendente bloqueia o aceite mesmo com outra aprovação. Comentários não aprovam nem resolvem pedidos.
- Robôs, autoaprovação e revisão de commit antigo não contam, mesmo em conta nomeada.

Escolher alguém qualificado e independente cabe ao operador. A lista só identifica a conta e a diferença em relação ao autor. Mantenha as provas da revisão e resultados dos fluxos, aceite nativo individual, avaliador isolado e procedência do ZIP. A publicação exige decisão separada.
