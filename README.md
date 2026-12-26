# Full-Stack Engineering Guardian — 2.4.3

**Como saber se uma mudança no software resolveu o problema e o que ainda falta testar?**
O Guardian organiza o trabalho no Codex. A conversa principal interpreta o pedido, escolhe as especialidades necessárias e reúne a implementação, a revisão e as evidências. Você pode escrever em linguagem comum.

[Primeiro uso](#primeiro-uso) · [Guia por função](docs/GUIA.md) · [English quick start](docs/START_EN.md) · [Arquitetura](docs/ARCHITECTURE.md) · [Solução de problemas](SUPPORT.md)

## Um exemplo de ponta a ponta

> Ao clicar duas vezes em “Pagar”, o cliente às vezes recebe duas cobranças. Investigue com dados sintéticos, sem acessar produção. Explique como reproduzir e como testar a correção.

1. **Produto e suporte** descrevem o efeito esperado. Dois envios da mesma tentativa devem corresponder a uma só cobrança.
2. **Engenharia** rastreia o clique, a requisição e a gravação. Desabilitar o botão ajuda na interface, mas um cliente pode repetir uma requisição após uma falha de rede.
3. **Qualidade** compara um envio, dois envios concorrentes com a mesma chave e uma compra distinta. Registra o comando, o resultado e o ambiente.
4. **Revisão** procura um caso que ainda gere duplicidade. Se o provedor real ficou fora do teste, o relatório deixa essa integração como **não verificada**.

Esse é um exemplo de investigação. O Guardian não fornece um serviço de pagamentos. Uma correção de texto pode ser feita diretamente, sem convocar uma equipe.

## Primeiro uso

**Já tem o Guardian?** Abra uma nova conversa no projeto e experimente o pedido abaixo. Para conferir uma instalação existente, vá ao [diagnóstico](docs/DISTRIBUTION.md#conferir-a-instalacao).

**Quer experimentar sem instalar?** Use uma cópia revisada do repositório ou extraia o ZIP. Abra o terminal na pasta que contém `install.py`, `tools/` e `VERSION`. Use Python 3.11 ou superior. Se seu sistema usa `python3`, substitua `python` nos exemplos. Para executar os agentes você também precisa de um cliente Codex compatível.

```sh
python --version
python tools/guardian.py validate
python tools/guardian.py route --project . --prompt "Revisar compatibilidade de uma API sem alterar arquivos"
```

Procure `"ok": true` na validação. Na rota, leia `mode`, `risk` e `agents`. São sugestões baseadas no pedido e nos arquivos encontrados. Esses comandos não chamam modelos. Para analisar outro repositório, troque o ponto após `--project` pelo caminho dele. Evite segredos na linha de comando.

### Instalar para sua conta

A partir da mesma pasta, simule primeiro.

```sh
python install.py --user
```

Leia `operation`, `apply` e `changes`. Se aparecer `BLOCKED`, pare e [investigue o conflito](SUPPORT.md). Se o destino estiver correto e você quiser gravar as mudanças, execute separadamente a aplicação e o diagnóstico.

```sh
python install.py --user --apply
python install.py --user --doctor
```

Confira `verified_files` e `warnings`. Abra uma nova conversa no Codex. Para limitar a instalação a um projeto, escolher pacotes opcionais ou desfazer a alteração, siga o [guia de instalação](docs/DISTRIBUTION.md). O destino de projeto precisa existir e ser diferente da pasta do Guardian.

### Primeiro pedido no Codex

> Analise este projeto sem modificar arquivos. Identifique a entrada principal, explique uma regra de negócio e indique o teste que a cobre. Cite os caminhos e diga o que não conseguiu verificar.

Confira os caminhos citados. Peça uma reprodução se a resposta não mostrar como chegou à conclusão. Uma lista de agentes sugeridos não comprova que algum deles foi executado. [Como interpretar os resultados](docs/VALIDATION.md).

## Explore os mapas

| Pergunta | Mapa para abrir no navegador | Leitura em texto |
|---|---|---|
| Onde o instalador escreve e o que acontece se falhar? | [Instalação e recuperação](docs/atlas/instalacao.html) | [Passos da instalação](docs/DISTRIBUTION.md#como-ler-o-mapa) |
| Como são sugeridos os revisores de uma mudança? | [Roteamento e risco](docs/atlas/roteamento.html) | [Caminho da decisão](docs/ARCHITECTURE.md#roteamento) |

Abra o HTML da sua cópia local em um navegador. No GitHub, use a alternativa em texto ou baixe o arquivo. Os dois mapas funcionam sem instalar o Archify. Selecione um componente para explorar a explicação e as referências à revisão do código.

## Como as peças se encaixam

| Peça | Para que serve | Onde aprofundar |
|---|---|---|
| A00, a conversa principal | Define o objetivo, decide quando delegar e consolida o resultado | [Fluxos de trabalho](docs/ARCHITECTURE_EVOLUTION.md) |
| 29 perfis centrais e 10 opcionais | Distribuem responsabilidades por especialidade. O total de 39 depende da disponibilidade dos pacotes | [Nomes e identificadores](docs/CATALOG.md#nomes-profissionais-oficiais-39) |
| 21 skills operacionais | Guiam tarefas como requisitos, arquitetura e testes. A skill `setup` do plugin serve para instalação | [Escolher uma skill](docs/GUIA.md#skills) |
| 12 macrodomínios e 132 capacidades | Ajudam a identificar assuntos sem cobertura | [Catálogo](docs/CATALOG.md) |
| G01 e G02 | Avaliam riscos e prontidão para liberação, respectivamente | [Aceitação](docs/RELEASE_ACCEPTANCE.md) |

## Limites e manutenção

- Uma instrução, um perfil ou uma resposta JSON não concede acesso. Confirme permissões e mantenha credenciais, registros brutos e dados de clientes fora das evidências públicas. [Segurança](SECURITY.md).
- A prévia de perfis é local. Testes nativos com `--run` usam a conta e a cota do Codex. [Testes por custo e alcance](docs/TESTING.md).
- A versão do código, a publicação, a instalação e o carregamento no cliente têm verificações distintas. [Estado da versão](docs/COMPLETION-STATUS.md) · [Migração](docs/UPGRADE_240.md) · [Notas](RELEASE_NOTES.md).
- Quem mantém o projeto pode consultar o [mapa do código](docs/GUIA.md#codigo), as [referências de terceiros](THIRD_PARTY_NOTICES.md) e a [licença](LICENSE).
