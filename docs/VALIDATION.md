# Validação e alcance das evidências

Para testar a revisão que você tem em mãos, vá à [verificação nativa](#verificação-nativa-pelo-usuário) ou siga os [testes locais](TESTING.md). As duas primeiras seções registram o passado. Uma tag distinta exige evidência nova.

## Evidência histórica da linha v2.0

Em Windows com Codex desktop 26.1007.71326 e CLI 0.162 alpha, os 29 papéis foram executados individualmente em casos controlados. Os 23 testes unitários da preparação local e 20 cenários de roteamento passaram. Houve verificação independente de três implementações.

Essas evidências não demonstram todas as 132 capacidades, compatibilidade universal, segurança absoluta nem prontidão de produção. Logs privados e identificadores de sessão não são distribuídos.

## Release v2.1.0

Os checks públicos associados à tag e ao commit são a referência para a distribuição. A matriz CI cobre Windows/Linux/macOS e Python 3.11/3.12/3.13: somente jobs concluídos com sucesso contam como aprovados. Execução nativa em outros sistemas deve ser classificada como NÃO VERIFICADA até existir teste real.

```sh
python -m unittest discover -s tests -v
python tools/guardian.py validate
python tools/guardian.py eval
python install.py --user --doctor
```

Os testes automatizados devem cobrir instalação isolada, idempotência, configurações existentes, conflitos, atualização, desinstalação e rollback. O doctor confere integridade e registro; não chama o modelo.

## Verificação nativa pelo usuário

### Qual conjunto preciso verificar?

Na raiz do código-fonte, compare duas prévias locais sem chamadas de modelo.

```sh
python tools/test_native_agents.py --all
python tools/test_native_agents.py --all --include-packs
```

Leia `native_types`. A primeira prévia seleciona os 29 perfis centrais. A segunda seleciona os 39, incluindo dez opcionais. Ambas planejam por padrão um projeto descartável. Para examinar os perfis globais já instalados, consulte [validação global](GLOBAL-NATIVE-VALIDATION.md).

A execução real usa uma conta autenticada e consome cota. Somente com autorização, acrescente `--run --out DIRETORIO_NOVO` a **um** dos dois comandos. Registre a revisão e o conjunto escolhido antes de iniciar. Compare a lista esperada com os resultados individuais, incluindo falhas e indisponibilidades. Não some tentativas incompletas.

Para uma checagem manual pequena, abra uma conversa nova, peça uma tarefa delimitada e confira o papel executado, o resultado e os testes observados. Liste como não verificados os ambientes e integrações ausentes. O teste histórico da v2.1.0 para A00, IAM, G01 e G02 não qualifica a revisão atual.

Sessões efêmeras tiveram limitação de delegação no cliente validado; prefira sessões normais para testes nativos. A escolha de especialistas é adaptativa e revisável pelo agente principal.
