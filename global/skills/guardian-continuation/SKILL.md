---
name: guardian-continuation
description: Preserve and resume an authorized multi-step Guardian task using project-local checkpoints, especially after quota or context interruption.
---

# O código mudou desde a última pausa?

Imagine que o teste passou ontem e hoje o arquivo está diferente. Antes de usar aquele resultado, confira a revisão a que ele pertence.

Use `tools/guardian_checkpoint.py` na instalação `.guardian` ou global. Consulte `--help`. Não instale outro agendador nem inspecione arquivos de autenticação.

## Antes de parar

Inspecione o projeto e o marco local `.guardian-state/current.json` antes de iniciar um trabalho longo. Mantenha `.guardian-state/` fora do Git.

1. Prepare um plano curto com identificadores de tarefa, próximos passos sem dados sensíveis e estados `pending`, `in_progress`, `validated`, `blocked` ou `not_verified`. Só use `validated` com verificações observadas.
2. Use `create` ou `update` com `--plan <plano-revisado.json>` e referências específicas `--evidence <arquivo-relativo-ao-projeto>`.
3. Salve em marcos relevantes e antes de testes demorados ou execuções longas de modelos. Uma interrupção pode ocorrer antes que dê tempo de salvar.

## Quando alguém disser “Continue”

Substitua os campos pelo caminho absoluto do projeto e execute o script instalado com estes argumentos.

```text
resume --project <projeto> --out <projeto>/.guardian-state/current.json
```

Se a revisão ou a árvore de trabalho mudou, examine as diferenças e as evidências anteriores antes de optar pela reconciliação explícita de revisão. Preserve as alterações do usuário. Um aviso de divergência exige investigação. Não reclassifique resultados antigos como atuais.

Mantenha o escopo, as autorizações e a política de publicação escolhidos pelo usuário. Só use `--release-policy operator-autonomous` com escolha explícita registrada. Caso contrário, mantenha a política vigente ou deixe-a indefinida. O marco verifica integridade local e divergências. Ele não autentica a execução nem concede permissões.

## E se a cota acabar?

Registre apenas sinais observados (`quota_5h`, `quota_weekly`, `quota_unspecified`). O comando `classify-error` aceita entrada padrão limitada e sugere uma classificação aproximada. Ele não prevê o consumo.

Nunca troque modelo, conta ou credencial para contornar limites. Não salve segredos, transcrições, pedidos completos ou identificadores de conta. O marco não reabre a conversa. Após a redefinição, a pessoa pode voltar e pedir “Continue”.
