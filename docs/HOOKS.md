# Como receber orientações quando o Codex dispara um evento?

<a id="optional-codex-lifecycle-adapter"></a>

Você cadastrou um *hook* e abriu uma conversa. Nada apareceu. Antes de instalar de novo, descubra até onde o evento chegou. Um hook é uma rotina que o cliente pode chamar em um momento específico.

[Voltar ao guia por função](GUIA.md)

## 1. O cadastro está correto?

Troque `PATH` pelo diretório do projeto. Escolha a linha que corresponde à sua intenção. As duas últimas servem para remover o cadastro.

```sh
python tools/guardian_hooks.py install --project PATH
python tools/guardian_hooks.py install --project PATH --apply
python tools/guardian_hooks.py doctor --project PATH
python tools/guardian_hooks.py uninstall --project PATH
python tools/guardian_hooks.py uninstall --project PATH --apply
```

Na primeira linha, simule a instalação e leia a proposta. Só use `--apply` quando decidir gravar. Confira o resultado com `doctor`. Para um diretório pessoal escolhido deliberadamente, substitua `--project PATH` por `--codex-home EXACT_DIRECTORY`. A ferramenta não escolhe um destino global por conta própria.

O bloqueio compartilhado de manutenção coordena as mudanças em `hooks.json` e no recibo próprio do Guardian. Os demais grupos e valores ficam intactos, embora a formatação JSON possa mudar. O recibo guarda definições e hashes do Guardian. Copiar comandos de terceiros poderia expor segredos.

## 2. O cliente confia nesse cadastro?

Revise os hooks não gerenciados pela interface compatível do Codex (`/hooks` na CLI). Verifique também a confiança no projeto, a política gerenciada e o cliente ativo. O Guardian não concede confiança nem usa opções para pular essa revisão. Ao atualizar a origem, remova o registro antigo, cadastre de novo e repita a análise.

**Uma operação foi interrompida?** Confira o recibo. Se nenhum manipulador registrado existir, a remoção explícita pode retirar apenas o recibo validado. Se todos existirem e corresponderem ao registro, pode remover os grupos exatos. Uma alteração parcial ou divergente bloqueia a operação. Investigue a diferença antes de prosseguir.

## 3. O evento aconteceu nesse cliente?

| Se você quer observar… | Procure o evento |
| --- | --- |
| Início da sessão | `SessionStart` |
| Envio de um pedido | `UserPromptSubmit` |
| Início de um agente auxiliar | `SubagentStart` |
| Fim da execução desse agente | `SubagentStop` |

O último evento não reinicia o agente indefinidamente nem aprova seu trabalho. Cabe ao coordenador interpretar o pedido, conferir os papéis disponíveis e verificar os resultados.

Os hooks são opcionais e orientativos. Recebem JSON de tamanho limitado pela entrada padrão. Devolvem instruções fixas e sugestões filtradas sobre papéis e risco. Não acionam modelos, leem transcrições ou salvam pedidos. O conteúdo bruto do projeto e do usuário fica fora da resposta.

No Windows, os comandos chamam o PowerShell com caminhos entre aspas e rejeitam metacaracteres de shell nos caminhos. Dados de eventos ficam fora da composição de comandos. Um erro visível pode não impedir uma ferramenta de executar. As permissões do sistema e do sandbox e a autorização externa continuam valendo.

## Até onde vai o teste?

Os testes de processo cobrem limites de entrada, chaves duplicadas, marcadores de vazamento e saída segura. Os de registro cobrem simulação, preservação de terceiros, interrupção e conflitos.

Para verificar o uso real, registre a chamada em conversa nova, retomada e compactação de contexto. Ver um recurso listado na CLI não prova que o Desktop o chamou. Marque eventos sem evidência como `NOT VERIFIED`. Consulte a [documentação oficial de hooks](https://learn.chatgpt.com/docs/hooks).
