# O Guardian não respondeu como você esperava?

[Início](README.md) · [Instalação e recuperação](docs/DISTRIBUTION.md) · [Relato privado](SECURITY.md)

Comece pelo **primeiro erro**. Se o terminal não encontrou o Python, por exemplo, você ainda não chegou ao instalador. Reinstalar o Guardian nessa situação não vai corrigir o comando.

## Diagnóstico rápido

### O comando abre a loja ou não existe

No Windows, rode `where.exe python`. No macOS ou Linux, use `command -v python3`. Confira a versão do interpretador encontrado com `python --version` ou `python3 --version`. Você precisa do Python 3.11 ou superior.

### A prévia do Windows não encontra um arquivo

No mesmo terminal, confira `git --version` e `python --version`. Se você acabou de mudar o PATH, abra outro terminal e repita. O PATH é a lista de pastas onde o sistema procura comandos.

Se uma política bloquear o script, preserve a política e consulte o [guia para Windows](docs/BROWSER_CHECKS.md).

### O diagnóstico não encontra o recibo

Onde você instalou? O recibo identifica os arquivos que o instalador gerencia. Compare `--project`, `--user`, `--home` e a variável `CODEX_HOME` com o [destino original](docs/DISTRIBUTION.md). Repita `--doctor` no mesmo escopo. Se os arquivos divergirem, pare antes de reinstalar.

### Apareceram 29 perfis. Faltam dez?

A prévia com `--all` lista os 29 centrais. Acrescentar `--include-packs` mostra também dez opcionais. [Compare as prévias](docs/VALIDATION.md) e depois confira os pacotes instalados e os papéis disponíveis na conversa. A lista prevista não prova que todos foram carregados.

### O teste nativo parou no meio

Guarde o resultado da tentativa. Anote o primeiro erro e separe os casos concluídos dos que ficaram sem execução. Confira pré-requisitos e cota antes de tentar novamente. Se o cliente não informar o saldo, registre que ele é desconhecido.

## Como pedir ajuda sem expor dados?

Você pode adaptar este exemplo fictício.

> Uso Windows e Python 3.12. Instalei no projeto. Rodei o diagnóstico por usuário e ele não encontrou o recibo. Ao repetir no projeto, o que devo conferir?

Inclua `VERSION`, versão do Codex, comando sem dados privados, código de saída e primeiro erro. Remova credenciais, nomes de conta, caminhos pessoais e pedidos privados. Não publique registros brutos de sessão. Se suspeitar de exposição, [use o fluxo de segurança](SECURITY.md).

## Support contract

**Qual ambiente é alvo dos testes?** O núcleo estático, registro, planejamento, pacotes e instalador têm como alvo Windows, Linux e macOS com Python 3.11 a 3.13. Confira a execução de integração contínua (CI) da revisão em questão. Essa matriz não cobre todo cliente nativo.

**O que exige uma conta?** A delegação nativa requer Codex local autenticado, colaboração e perfis personalizados compatíveis, além de registros legíveis da versão usada. A execução que consome cota exige adesão explícita.

**E se eu usar a linha de comando?** O executor da CLI é separado. Conferir os arquivos ao final não transforma uma pasta de trabalho do Git em ambiente isolado. Se a aplicação estrita das regras estiver indisponível ou as permissões forem desconhecidas, interrompa a ação dependente.

Avaliar código gerado sem confiança exige isolamento verificado. Sem esse recurso, marque `BLOCKED`. Não recorra ao Python da máquina para executar a avaliação.

Modelos, esforço, provedores, contas e permissões seguem o contexto herdado, salvo autorização explícita e compatível. Respeite as regras do projeto e da organização. Nenhum perfil autoriza implantação em produção, troca de credenciais ou comunicação externa.

## Maintenance

1. Confira a versão em `VERSION`. Uma versão de desenvolvimento pode ainda não ser estável. Fixe as revisões e compare as mudanças antes de atualizar.
2. Revise os perfis antes de regenerar o catálogo. Se os hashes mudarem, refaça as verificações de compatibilidade e execução nativa.
3. Simule instalação, atualização, remoção ou reversão antes de aplicar. Investigue conflitos e travas antigas sem apagá-los às cegas.

Para publicar uma versão estável, exija testes da revisão exata, revisão independente G01, decisão G02 aplicável, procedência válida e evidência de aceitação nativa. Liste os ambientes sem verificação e os testes pulados.

Mudou um contrato de forma incompatível? Documente a migração e publique uma nova versão. Antes de descontinuar suporte, explique a alternativa ou a limitação.
