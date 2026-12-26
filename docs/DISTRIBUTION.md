# Instalar, conferir e remover o Guardian

[Início](../README.md) · [Guia por função](GUIA.md) · [Diagnóstico](../SUPPORT.md) · [Mapa interativo](atlas/instalacao.html)

**Você quer experimentar o Guardian antes de mexer na sua configuração?** Obtenha o código, abra o terminal na pasta que contém `install.py` e rode `python tools/guardian.py validate`. Se a validação passar, você conferiu o catálogo de origem. Sua conta continua como estava.

## Escolha um destino

Até onde o Guardian deve acompanhar você? Escolha uma linha e mantenha o mesmo destino até o diagnóstico.

| Quero… | Escopo | Onde ficam os arquivos por padrão |
|---|---|---|
| Explorar a ferramenta | Nenhuma instalação | Rode `python tools/guardian.py validate` na pasta do código |
| Usar apenas em um projeto existente | `--project ../meu-projeto` | `.guardian/`, `.codex/`, `.agents/skills/` e o bloco de instruções em `AGENTS.md` do projeto |
| Usar na minha conta | `--user` | `~/.codex/guardian-system/`, `~/.codex/agents/`, `~/.agents/skills/` e instruções em `~/.codex/AGENTS.md` |

Em um projeto, o Git pode mostrar arquivos novos. Confira com a equipe quais devem ser compartilhados. Na conta, as mudanças podem alcançar outros projetos. Guarde uma cópia das suas personalizações antes de instalar.

## Obter o código e preparar o terminal

Escolha **uma** maneira de começar.

### Já baixou o ZIP?

Use o arquivo de uma versão revisada, confira a procedência e extraia o conteúdo. Entre na pasta de `install.py`. Execute apenas as duas últimas linhas do exemplo abaixo. Se está avaliando uma mudança ainda não publicada, use a pasta da revisão em análise.

### Prefere Git?

Com Git no PATH, a sequência abaixo obtém a versão 2.4.4, entra na pasta e confere o interpretador e a ajuda.

```sh
git clone --branch v2.4.4 --depth 1 https://github.com/DanielCosta3415/fullstack-guardian.git
cd fullstack-guardian
python --version
python install.py --help
```

Procure **Python 3.11 ou superior** e as opções do instalador. O núcleo usa a biblioteca padrão e dispensa `pip install`. Cada aplicação analisada pode ter dependências próprias.

Se `python` não funcionar, teste `py -3 --version` no Windows com o inicializador disponível ou `python3 --version` no macOS e Linux. Use o mesmo interpretador nos próximos passos.

### Veio pelo plugin?

Se seu cliente e sua organização oferecem marketplace por GitHub, adicione `DanielCosta3415/fullstack-guardian`, instale `fullstack-guardian` e invoque `setup`. A skill usa o instalador incluído. Não precisa baixar outra cópia.

Remover o plugin deixa a integração instalada. Para removê-la também, veja [como desfazer](#atualizar-ou-desfazer). Consulte [plugins](https://developers.openai.com/plugins/build/plugins) e [subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## Simular antes de aplicar

Vamos usar um projeto como exemplo. Na raiz da distribuição, substitua `../meu-projeto` por uma pasta **existente e diferente da raiz do Guardian**. Mantenha as aspas nos caminhos com espaços.

Se escolheu instalar na conta, substitua `--project "../meu-projeto"` por `--user` em todas as etapas, inclusive no diagnóstico.

```sh
python install.py --project "../meu-projeto"
```

### Como sei se já instalou?

Procure `apply: false`. Você viu apenas o plano. Confira `operation`, a quantidade de alterações (`changes`) e de arquivos (`files`). Os números variam conforme a revisão.

**Encontrou um conflito?** Pare e compare os dois arquivos. `--adopt` serve para reconhecer conteúdo legado idêntico e revisado. Ele não permite sobrescrever uma versão diferente.

Quando confirmar o destino e aceitar o plano, aplique.

```sh
python install.py --project "../meu-projeto" --apply
```

Os lançadores `powershell -File installer/Install.ps1 --user` e `bash install.sh --user` também simulam por padrão. Se a política local bloquear um script, preserve essa política e use o instalador Python permitido pela organização.

<a id="conferir-a-instalacao"></a>

## Conferir a instalação

```sh
python install.py --project "../meu-projeto" --doctor
```

| O que apareceu? | O que fazer agora? |
| --- | --- |
| Recibo ausente | Confirme a conta, a pasta e o escopo usados na instalação. |
| Arquivo alterado | Confira o caminho e preserve a edição local. Mantenha o recibo. |
| `verified_files` e `warnings` | Confira a contagem e leia os avisos mesmo se o comando terminar com sucesso. O diagnóstico compara arquivos gerenciados e política. |
| `native_loading: NOT_VERIFIED` | Abra uma nova conversa e confira o inventário do cliente. Para observar execução, escolha [teste de projeto](VALIDATION.md) ou [validação global](GLOBAL-NATIVE-VALIDATION.md). |

## Adicionar uma especialidade

Imagine que a equipe vai trabalhar com .NET. Você pode acrescentar esse especialista ao projeto sem instalar os outros nove pacotes opcionais. Comece pela prévia.

```sh
python tools/guardian_packs.py install --pack dotnet --project "../meu-projeto"
```

Revise o resultado. Só então acrescente `--apply`. Para atualizar, desfazer ou remover o pacote, substitua `install` por `update`, `rollback` ou `uninstall`. Confira o inventário em uma nova sessão. A pasta `packs/` ou um plano com 39 nomes ainda não demonstra disponibilidade.

### Por que os dois comandos pedem pastas diferentes?

Com `--user`, o parâmetro `--home` tem um significado próprio em cada ferramenta.

| Ferramenta | Destino | Exemplo |
| --- | --- | --- |
| `install.py` | Pasta pessoal | `../ensaio` |
| `guardian_packs.py` | Pasta exata do Codex | `../ensaio/.codex` |

Se `CODEX_HOME` estiver definido e o instalador não receber `--home` explícito, a raiz Codex muda. As skills continuam na pasta da conta.

## Atualizar ou desfazer

Guarde o recibo `guardian-install.json` e a pasta `guardian-backups/` na raiz Codex escolhida. Simule **uma única operação**. A tabela usa a conta como exemplo. Para um projeto, volte a usar `--project` com a pasta original.

| Objetivo | Comando de prévia para conta | Depois de aplicar |
|---|---|---|
| Atualizar a partir da revisão desejada | `python install.py --user --update` | Execute `--doctor` e revise pacotes opcionais separadamente |
| Voltar à transação anterior registrada | `python install.py --user --rollback` | Verifique o estado anterior e o recibo, se existir |
| Remover arquivos gerenciados | `python install.py --user --uninstall` | Verifique o que foi preservado, inclusive arquivos adotados |

Depois da revisão, acrescente `--apply` só à linha escolhida. Executar as três em sequência terminaria com uma remoção. A reversão precisa de recibo e backup válidos. Se houve interrupção, preserve os registros e procure [suporte](../SUPPORT.md).

## Como ler o mapa

Abra [instalacao.html](atlas/instalacao.html) localmente no navegador. No GitHub você pode ver apenas o código. O [modelo do diagrama](atlas/instalacao.json) referencia `install.py` na revisão apresentada. Instalar o Guardian dispensa o Archify.

Ao seguir o desenho, procure o ponto em que a simulação termina.

1. A linha de comando valida escopo e operação. O instalador identifica destinos e propriedade dos arquivos.
2. A simulação termina no resumo. Com `--apply`, o instalador usa bloqueios de manutenção, preserva originais e registra a transação antes de gravar.
3. Na instalação, grava arquivos e recibo. Se a escrita lançar uma exceção, tenta restaurar o estado anterior. Uma interrupção abrupta pode exigir recuperação.
4. Em outra chamada, `--doctor` compara o resultado gravado com o esperado.

## Distribuir uma revisão

O ZIP, a soma SHA-256 e a revisão examinada correspondem? Confira a lista de arquivos e a procedência nos guias de [aceitação](RELEASE_ACCEPTANCE.md) e [integridade](artifact-integrity.md). Preparar o pacote mantém inalteradas a publicação e as instalações existentes. Preserve a privacidade das sessões e dos dados dos clientes.
