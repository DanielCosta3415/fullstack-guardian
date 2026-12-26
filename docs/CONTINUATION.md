# Como retomar o trabalho depois de uma interrupção?

<a id="durable-continuation-checkpoints"></a>

Você salvou o plano ontem e alterou o código hoje. Ao pedir **Continue**, qual resultado ainda vale? Comece pela revisão e pelos arquivos que sustentaram cada teste. Se um deles mudou, reveja as tarefas dependentes.

[Guia por função](GUIA.md)

Um *checkpoint* é um registro local do ponto em que você parou. Salve a cada marco e **antes** de uma execução longa. Se a cota acabar de repente, talvez não haja tempo para salvar. Quando o acesso voltar, envie **Continue** para retomar.

<a id="explicit-local-records"></a>

## O que você precisa preparar?

Use `tools/guardian_checkpoint.py` na raiz da árvore de trabalho Git. Ele depende da biblioteca padrão do Python e do Git. Um subdiretório poderia associar caminhos à raiz errada, por isso a ferramenta o rejeita.

Escolha um destino como `PROJECT/.guardian-state/NAME.json`. Mantenha `.guardian-state/` fora dos commits. A ferramenta não edita `.gitignore`, código-fonte, configurações pessoais ou instruções globais.

Forneça um plano explícito, sem copiar a conversa. No exemplo, o adaptador ainda está em desenvolvimento. O próximo passo é testar se o sistema rejeita entradas inválidas.

```json
{
  "tasks": [
    {"id": "adapter_backend", "status": "in_progress"},
    {"id": "adapter_review", "status": "pending"}
  ],
  "next_actions": ["Run the bounded backend adapter negative tests"]
}
```

Use letras, números, sublinhados e hífens nos identificadores. Escolha `pending`, `in_progress`, `validated`, `blocked` ou `not_verified` conforme o estado observado. São declarações do operador. Para conferir a qualidade, vincule os relatórios.

**Privacidade.** Omita pedidos, transcrições, segredos, dados de conta e autenticação. Cada evidência registra caminho e SHA-256, sem copiar o conteúdo. Escolha um arquivo regular de tamanho limitado dentro do projeto. Caminhos ascendentes, links, pontos de redirecionamento e nomes comuns de credenciais são recusados. O filtro não procura segredos dentro dos arquivos.

<a id="commands"></a>

## Como criar, atualizar e consultar?

Substitua os marcadores pelos caminhos absolutos apropriados. Mantenha `reports/checks.json` relativo ao projeto. As linhas são alternativas para momentos diferentes.

```text
python tools/guardian_checkpoint.py create --project PROJECT --out PROJECT/.guardian-state/current.json --plan PLAN.json --evidence reports/checks.json
python tools/guardian_checkpoint.py update --project PROJECT --out PROJECT/.guardian-state/current.json --plan PLAN.json --signal milestone --evidence reports/checks.json
python tools/guardian_checkpoint.py update --project PROJECT --out PROJECT/.guardian-state/current.json --plan PLAN.json --signal quota_5h
python tools/guardian_checkpoint.py resume --project PROJECT --out PROJECT/.guardian-state/current.json
python tools/guardian_checkpoint.py status --project PROJECT --out PROJECT/.guardian-state/current.json
```

- **Primeiro registro:** `create` exige um destino inexistente.

- **Novo marco:** `update` exige um registro válido e substitui **todo** o plano e a lista de evidências. Repita cada `--evidence` necessário. Na terceira linha, por exemplo, o vínculo com o relatório anterior sairia da lista.

- **Motivo da pausa:** use `milestone` ou `manual_pause`. Reserve `quota_5h`, `quota_weekly` e `quota_unspecified` para sinais observados no runtime. A ferramenta não consulta contas, calcula cotas por tokens, obtém credenciais ou agenda retomadas.

- **Retomada:** leia `resume`, o plano salvo e as evidências. Consulte `status` para inspecionar as diferenças.

| Código de saída | O que fazer |
| --- | --- |
| 0 | Operação aceita. Mesmo assim, confira se `status` sinalizou mudanças. |
| 1 | Confira entrada, integridade, esquema, caminhos, bloqueio de escrita e Git. |
| 2 | `resume` detectou diferença na revisão, na árvore ou na evidência. Inspecione antes de continuar. |

Se a revisão mudou, só após a inspeção use `--accept-revision-change` para atualizar. Repita os testes afetados. O novo vínculo não transfere resultados antigos. `completion_certified` permanece falso. O registro não comprova conclusão, identidade do revisor, prontidão ou publicação.

A saída comum mostra contagens, diferenças, sinal e sequência. As descrições ficam no registro local.

Para classificar um erro, `classify-error --project PROJECT --out PROJECT/.guardian-state/current.json` lê até 16.001 caracteres da entrada padrão e analisa até 16.000. Devolve sinal e `heuristic_only: true`, sem eco, gravação ou criação de checkpoint. Prefira o sinal conhecido. Evite registros brutos na linha de comando ou no Git.

<a id="persistence-and-limitations"></a>

## Como ele percebe uma mudança invisível no status?

Um arquivo pode continuar marcado `M` ou `??` mesmo após nova edição. O registro compara resumos do estado Git, conteúdo alterado e metadados do índice. Identificadores dos objetos do índice detectam mudanças preparadas sem extrair seu conteúdo.

- Entram na contagem os arquivos rastreados modificados, origem e destino de renomeações e arquivos novos em subpastas. O estado local do Guardian fica fora para não gerar diferenças artificiais.

- Acima de 2.048 caminhos ou 32.000.000 bytes agregados, a operação para. Arquivos irregulares, links e nomes sensíveis, como `.env.*` e chaves privadas, exigem `source_inspection_required` sem leitura. Repetir o vínculo não resolve esse alerta.

- O registro inclui revisão, indicador de alterações, hashes, próximas ações, horário UTC e sequência crescente. Não armazena nomes do inventário de fontes, código, diferenças brutas, remotos, ambiente ou erros da CLI.

### Posso recuperar um registro antigo?

O esquema **2** valida SHA-256, formato e tamanho. Rejeita campos desconhecidos, chaves duplicadas, números não finitos e versões incompatíveis. O esquema 1 não vinculava o conteúdo alterado. Arquive-o localmente, confira plano e evidências e crie um novo registro.

A gravação sincroniza um arquivo temporário no mesmo diretório e o substitui atomicamente. Um bloqueio exclusivo coordena escritores. Se houver interrupção, procure o último registro concluído. Confira os processos ativos antes de remover manualmente um bloqueio abandonado. A ferramenta não toma bloqueios alheios.

Cada registro guarda a soma do anterior. Quem controla a pasta pode reescrever dados e recalcular hashes. Use uma pasta confiável. Essa técnica não garante sobrevivência a toda falha elétrica ou do sistema nem oferece histórico assinado e inviolável.

### Quem decide a política de publicação?

`--release-policy` registra uma escolha local. Começa em `unspecified`. `strict` exige testes remotos e revisão humana. Só registre `operator-autonomous` se o responsável dispensou explicitamente essas duas etapas. Sem nova opção, a escolha permanece.

O registro não altera verificações de publicação. As permissões do ambiente continuam em vigor. O arquivo não autoriza repetir efeitos externos, contornar o sandbox, copiar credenciais ou trocar modelos para evitar limites.
