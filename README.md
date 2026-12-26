# Full-Stack Engineering Guardian — 2.4.4

**Você corrigiu um erro. Como mostraria a outra pessoa que ele sumiu?**

O Guardian ajuda você a trabalhar com o Codex. Você descreve o problema em linguagem comum. A conversa principal organiza a investigação, chama especialistas quando necessário e mostra o que foi testado, onde conferir o resultado e o que continua em aberto.

[Experimentar sem instalar](#primeiro-uso) · [Escolher uma trilha](docs/GUIA.md) · [Resolver um erro](SUPPORT.md) · [English quick start](docs/START_EN.md)

## Um exemplo de ponta a ponta

Imagine que você recebe esta mensagem do suporte. Pode usá-la como pedido no Codex.

> Ao clicar duas vezes em “Pagar”, o cliente às vezes recebe duas cobranças. Investigue com dados fictícios, sem acessar produção. Explique como reproduzir e como testar a correção.

**Basta desabilitar o botão?** Pense no que acontece se a primeira cobrança der certo e a resposta se perder no caminho. A tela ainda não sabe que você pagou. Ela pode enviar o pedido de novo, mesmo que você só tenha clicado uma vez.

Experimente mudar uma coisa por vez.

| O que você faz | O que espera encontrar no registro de cobranças |
|---|---|
| Envia uma compra | Uma cobrança |
| Repete a mesma tentativa, com o mesmo identificador | Ainda uma cobrança |
| Faz outra compra, com outro identificador | Duas cobranças ao todo |

Agora pergunte à equipe onde a duplicação começou. Quem investiga pode seguir o clique até o servidor e testar dois envios simultâneos. Quem revisa pode interromper a resposta de propósito e conferir o registro após a repetição.

**O que seria uma resposta honesta?** “O teste local registrou uma cobrança para dois envios da mesma tentativa. Falta verificar o provedor real.” Peça também o comando, o ambiente e a saída que sustentam a conclusão.

Esse é um cenário de aprendizagem. O Guardian não processa pagamentos. Para uma mudança simples, como corrigir um título, a conversa principal pode resolver tudo diretamente.

## Primeiro uso

**Você já instalou?** Vá ao [primeiro pedido](#primeiro-pedido-no-codex). Se algo não aparecer, [confira a instalação](docs/DISTRIBUTION.md#conferir-a-instalacao).

### Experimente sem instalar

Abra uma cópia revisada do repositório ou extraia o ZIP. No terminal, entre na pasta que contém `install.py`, `tools/` e `VERSION`. Se o seu sistema usa `python3`, substitua `python` nos exemplos.

```sh
python --version
python tools/guardian.py validate
```

**Apareceu Python 3.11 ou superior e `"ok": true`?** Experimente o próximo comando. Se a versão estiver errada ou a validação falhar, [resolva o primeiro erro](SUPPORT.md) antes de instalar.

```sh
python tools/guardian.py route --project . --prompt "Revisar compatibilidade de uma API sem alterar arquivos"
```

O ponto em `--project .` indica a pasta atual. Você pode trocá-lo pelo caminho de outro projeto. Evite incluir segredos no comando.

Procure três campos na resposta. `mode` indica o tipo de trabalho sugerido, `risk` estima o risco e `agents` lista quem poderia ajudar. **Quantos agentes trabalharam até aqui?** Nenhum. Você consultou o roteador local, sem chamar modelos.

### Instalar para sua conta

Quer usar o Guardian em um único projeto? Siga a [instalação por projeto](docs/DISTRIBUTION.md). Escolha uma pasta existente, diferente da pasta do Guardian.

Para usar na sua conta, comece pela simulação.

```sh
python install.py --user
```

Veja qual operação aparece em `operation`, quantas mudanças o instalador prevê em `changes` e se `apply` está como `false`. Se aparecer `BLOCKED`, pare e [investigue o conflito](SUPPORT.md).

**É esse o destino que você quer alterar?** Só então aplique a mudança.

```sh
python install.py --user --apply
```

Confira o resultado com um segundo comando.

```sh
python install.py --user --doctor
```

Leia a contagem de arquivos em `verified_files` e os avisos em `warnings`. Para acrescentar pacotes ou desfazer a instalação, consulte o [guia de distribuição](docs/DISTRIBUTION.md).

### Primeiro pedido no Codex

Abra uma nova conversa no projeto com um cliente Codex compatível. Tente este pedido.

> Analise este projeto sem modificar arquivos. Identifique a entrada principal, explique uma regra de negócio e indique o teste que a cobre. Cite os caminhos e diga o que não conseguiu verificar.

Abra o arquivo citado. O teste realmente verifica aquela regra? Se você recebeu apenas uma lista de nomes, peça uma reprodução. [Veja como interpretar as evidências](docs/VALIDATION.md).

## Explore os mapas

Abra os arquivos HTML da sua cópia local no navegador. Você pode selecionar um componente e conferir o trecho de código correspondente. No GitHub, use a versão em texto. Nenhuma das opções exige instalar o Archify.

- **Onde o instalador escreve?** [Mapa de instalação e recuperação](docs/atlas/instalacao.html) · [Passos em texto](docs/DISTRIBUTION.md#como-ler-o-mapa)
- **Quem deve revisar a mudança?** [Mapa de roteamento e risco](docs/atlas/roteamento.html) · [Decisão em texto](docs/ARCHITECTURE.md#roteamento)

## Como as peças se encaixam

- **Quem coordena?** A conversa principal, chamada A00, decide como dividir o trabalho e reúne os resultados. [Acompanhe uma decisão](docs/ARCHITECTURE_EVOLUTION.md).
- **Quem pode ajudar?** Há 29 perfis centrais e 10 opcionais. Para chegar aos 39, os pacotes precisam estar instalados e disponíveis na sessão. [Conheça os perfis](docs/CATALOG.md#nomes-profissionais-oficiais-39).
- **Como começar uma tarefa?** Escolha um dos [21 roteiros de trabalho, chamados skills](docs/GUIA.md#skills). A skill `setup` do plugin é separada e orienta a instalação.
- **O que falta cobrir?** O Guardian organiza 132 capacidades em 12 grandes áreas. Use o [catálogo](docs/CATALOG.md) para conferir responsabilidades.
- **Quem revisa?** G01 faz a auditoria independente. G02 verifica as condições de [liberação](docs/RELEASE_ACCEPTANCE.md).

## Limites e manutenção

Antes de compartilhar um resultado, retire credenciais, registros privados e dados de clientes. Um perfil ou um arquivo de resposta não concede acesso. [Confira os limites de segurança](SECURITY.md).

Testes nativos com `--run` podem consumir cota do Codex. [Compare o custo e o alcance dos testes](docs/TESTING.md) antes de decidir.

[Estado da versão](docs/COMPLETION-STATUS.md) · [Migração](docs/UPGRADE_240.md) · [Notas de versão](RELEASE_NOTES.md) · [Mapa do código](docs/GUIA.md#codigo) · [Terceiros](THIRD_PARTY_NOTICES.md) · [Licença](LICENSE)
