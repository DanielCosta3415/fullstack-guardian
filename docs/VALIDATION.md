# Validação e alcance das evidências

**O Guardian encontrou o perfil ou chegou a usá-lo?** Se você só viu uma lista de nomes, verificou uma previsão. Se quer saber o que o agente fez, procure a sessão e a saída do teste.

| Que dúvida você tem? | Onde começar |
| --- | --- |
| O código funciona aqui? | [Testes locais](TESTING.md) |
| Quero comparar os conjuntos de 29 e 39 perfis. | [Verificação nativa pelo usuário](#verificação-nativa-pelo-usuário) |
| Quero conferir os agentes que instalei na minha conta. | [Validação global](GLOBAL-NATIVE-VALIDATION.md) |

## Verificação nativa pelo usuário

### Qual conjunto preciso verificar?

Na raiz do código-fonte, execute estas duas prévias. Nenhuma delas chama um modelo.

```sh
python tools/test_native_agents.py --all
python tools/test_native_agents.py --all --include-packs
```

Leia a lista `native_types`. A primeira deve mostrar os 29 perfis centrais. A segunda acrescenta dez opcionais, chegando a 39. Ambas planejam um projeto descartável. Para examinar a instalação pessoal, siga a [validação global](GLOBAL-NATIVE-VALIDATION.md).

### Quero observar a execução. Como começo?

Para uma verificação pequena, abra uma conversa normal nova. Peça uma tarefa delimitada. Por exemplo, peça que um perfil disponível examine a compatibilidade de um campo de API sem editar arquivos. Confira o papel efetivamente usado, o resultado e os testes observados.

A equipe pode mudar durante o trabalho. Se o perfil esperado não apareceu, confira a decisão antes de concluir que faltou instalação. Sessões efêmeras tiveram limitações de delegação no cliente avaliado.

Para executar a bateria, você precisa de **autorização, conta autenticada e cota**.

1. Anote a revisão e escolha o conjunto antes de iniciar.
2. Acrescente `--run --out DIRETORIO_NOVO` a **um** dos comandos de prévia. Use uma pasta nova para cada tentativa.
3. Compare cada nome esperado com o resultado individual. Registre falhas e indisponibilidades. Não some execuções incompletas para declarar sucesso.
4. Marque ambientes e integrações ausentes como não verificados. Preserve registros privados e identificadores de sessão fora dos arquivos compartilhados.

## Evidência histórica da linha v2.0

Como interpretar um relatório antigo? Comece pelo ambiente. No Windows com Codex Desktop 26.1007.71326 e CLI 0.162 alpha, os 29 papéis executaram individualmente casos controlados. Passaram 23 testes unitários da preparação local e 20 cenários de roteamento. Três implementações tiveram verificação independente.

O exercício não cobriu todas as 132 capacidades, todos os clientes, segurança absoluta ou prontidão para produção. Outra tag exige nova evidência.

## Release v2.1.0

Para investigar uma distribuição histórica, localize as verificações públicas da tag e do commit. Na matriz de integração contínua (CI), cruze Windows, Linux e macOS com Python 3.11, 3.12 e 3.13. Conte apenas execuções concluídas com sucesso. Um teste nativo em outro sistema permanece **não verificado** até a execução real.

Estes comandos ajudam a distinguir testes de código e diagnóstico da instalação pessoal.

```sh
python -m unittest discover -s tests -v
python tools/guardian.py validate
python tools/guardian.py eval
python install.py --user --doctor
```

A suíte deve conferir instalação isolada, repetição sem efeitos extras (idempotência), configurações existentes, conflitos, atualização, remoção e reversão. O último comando confere integridade e recibo sem chamar o modelo. O teste histórico de A00, IAM, G01 e G02 vale apenas para a revisão avaliada.
