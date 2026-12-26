# Instalar, conferir e remover o Guardian

[Início](../README.md) · [Guia por função](GUIA.md) · [Diagnóstico](../SUPPORT.md) · [Mapa interativo](atlas/instalacao.html)

## Escolha um destino

| Quero… | Escopo | Onde ficam os arquivos por padrão |
|---|---|---|
| Explorar a ferramenta | Nenhuma instalação | Rode `python tools/guardian.py validate` na pasta do código |
| Usar apenas em um projeto existente | `--project ../meu-projeto` | `.guardian/`, `.codex/`, `.agents/skills/` e o bloco de instruções em `AGENTS.md` do projeto |
| Usar na minha conta | `--user` | `~/.codex/guardian-system/`, `~/.codex/agents/`, `~/.agents/skills/` e instruções em `~/.codex/AGENTS.md` |

Escolha uma linha. A instalação por projeto cria arquivos que o Git pode detectar. Revise a política da equipe antes de compartilhá-los. A instalação na conta pode afetar outros projetos. Preserve uma cópia das personalizações existentes.

## Obter o código e preparar o terminal

Use o ZIP de uma release revisada ou um checkout Git. Para reproduzir a base 2.4.3 pelo Git, use os comandos abaixo. Para avaliar alterações ainda não publicadas, use a pasta da revisão em análise.

```sh
git clone --branch v2.4.3 --depth 1 https://github.com/DanielCosta3415/fullstack-guardian.git
cd fullstack-guardian
python --version
python install.py --help
```

O núcleo usa Python 3.11+ e a biblioteca padrão. Não exige `pip install`. Ferramentas das aplicações analisadas são independentes. No Windows, tente `py -3 --version` se o lançador existir. Em macOS ou Linux, experimente `python3 --version`. Use o mesmo interpretador nos comandos seguintes. Para verificar código e revisões, tenha Git no PATH.

**Pelo plugin.** Se seu cliente e sua organização oferecem marketplace por GitHub, adicione `DanielCosta3415/fullstack-guardian`, instale `fullstack-guardian` e invoque `setup`. A skill usa o instalador incluído. Não é necessário baixar outra cópia. Remover o plugin não desinstala a integração criada pelo instalador. Consulte [plugins](https://developers.openai.com/plugins/build/plugins) e [subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## Simular antes de aplicar

Execute os exemplos a partir da raiz da distribuição. Substitua `../meu-projeto` por uma pasta **existente, diferente da raiz do Guardian**. Use aspas se houver espaços.

```sh
python install.py --project "../meu-projeto"
```

O resumo tem `operation`, `apply`, `changes` e `files`. Confira `apply: false` e a operação. O número de arquivos varia com a revisão. Se o instalador bloquear um conflito, compare os arquivos antes de tentar novamente. `--adopt` serve para legado idêntico e revisado, sem autorizar a substituição de arquivos divergentes.

Apenas após conferir o destino e o plano, efetive a instalação escolhida.

```sh
python install.py --project "../meu-projeto" --apply
```

Para a conta, substitua `--project "../meu-projeto"` por `--user` em todas as etapas, incluindo o diagnóstico. Os lançadores `powershell -File installer/Install.ps1 --user` e `bash install.sh --user` também simulam por padrão. Se a política local bloquear um script, use o instalador Python permitido pela organização. Preserve a política de execução.

<a id="conferir-a-instalacao"></a>

## Conferir a instalação

```sh
python install.py --project "../meu-projeto" --doctor
```

- **Recibo ausente**. Verifique se está usando a mesma conta, pasta e escopo da instalação.
- **Arquivos alterados**. Confira o caminho indicado e guarde a edição local. Não apague o recibo para forçar a operação.
- **`verified_files` e `warnings`**. Confira os avisos de configuração mesmo com saída bem-sucedida. O diagnóstico compara os arquivos gerenciados e a política esperada.
- **`native_loading: NOT_VERIFIED`**. Esse é o limite do diagnóstico local. Abra uma nova conversa no projeto e confira o inventário real do cliente. Para evidência de execução, siga a [validação nativa](GLOBAL-NATIVE-VALIDATION.md).

## Adicionar uma especialidade

Os dez pacotes são opcionais. Exemplo para uma equipe que precisa do especialista .NET em um projeto já configurado. Primeiro veja a prévia.

```sh
python tools/guardian_packs.py install --pack dotnet --project "../meu-projeto"
```

Acrescente `--apply` só após a revisão. O mesmo utilitário aceita `update`, `rollback` e `uninstall` em lugar de `install`. Verifique os perfis do cliente numa nova sessão. A presença da pasta `packs/` ou um plano com 39 nomes não estabelece disponibilidade.

**Atenção ao destino alternativo.** Com `--user`, o `--home` de `install.py` recebe a pasta da conta. O de `guardian_packs.py` recebe a pasta Codex exata. Para a conta de teste `../ensaio`, seriam `../ensaio` e `../ensaio/.codex`, respectivamente. Se `CODEX_HOME` estiver definido e não houver `--home` explícito no instalador, a raiz Codex muda, mas as skills continuam na pasta da conta.

## Atualizar ou desfazer

Mantenha o recibo `guardian-install.json` e os backups em `guardian-backups/` na raiz Codex escolhida. Simule **somente uma** operação com o mesmo destino usado na instalação.

| Objetivo | Comando de prévia para conta | Depois de aplicar |
|---|---|---|
| Atualizar a partir da revisão desejada | `python install.py --user --update` | Execute `--doctor` e revise pacotes opcionais separadamente |
| Voltar à transação anterior registrada | `python install.py --user --rollback` | Verifique o estado anterior e o recibo, se existir |
| Remover arquivos gerenciados | `python install.py --user --uninstall` | Verifique o que foi preservado, inclusive arquivos adotados |

Só acrescente `--apply` à operação escolhida após revisar a prévia. Não execute as três em sequência. O rollback precisa de recibo e backup válidos. Não conte com um rollback após remover o recibo. Em caso de interrupção, preserve os registros e consulte [suporte](../SUPPORT.md).

## Como ler o mapa

Abra [instalacao.html](atlas/instalacao.html) localmente em um navegador. O GitHub pode mostrar apenas o código do HTML. O [modelo do diagrama](atlas/instalacao.json) referencia `install.py` na revisão apresentada. Nenhum componente do Archify é necessário para instalar o Guardian.

1. A linha de comando valida escopo e operação. O instalador identifica os destinos e confere a propriedade dos arquivos.
2. A simulação termina com o resumo. Com `--apply`, o instalador usa bloqueios de manutenção, preserva originais e registra a transação antes de gravar.
3. Na instalação, ele grava arquivos e recibo. Se uma gravação lançar uma exceção, tenta restaurar o estado anterior. Uma interrupção abrupta pode exigir recuperação.
4. `--doctor` é uma operação separada. Ela compara o estado persistido com o esperado.

## Distribuir uma revisão

Consulte [aceitação](RELEASE_ACCEPTANCE.md) e [integridade](artifact-integrity.md). O ZIP, seu SHA-256 e a revisão examinada precisam corresponder. Inspecione a lista de arquivos e a procedência antes de publicar. A preparação de um pacote não publica uma release nem atualiza instalações existentes. Preserve a privacidade de sessões e dados de clientes.
