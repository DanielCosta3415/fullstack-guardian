# Arquitetura do Guardian

**E se a API deixar de devolver o campo `preco`?** Você pode testar o servidor e receber uma resposta válida. Ainda assim, a tela de compra pode parar de exibir o valor. Quem consome o campo? Qual teste mostraria a quebra antes da entrega?

O Guardian ajuda a organizar essas perguntas na conversa do Codex e oferece programas locais para repetir verificações. A rota sugere especialistas. Para decidir sobre a mudança, você ainda precisa observar a compatibilidade entre a API e a tela.

[Guia por função](GUIA.md) · [Mapa do roteador](atlas/roteamento.html) · [Testes](TESTING.md)

## Do pedido à decisão

Na conversa principal, o coordenador A00 interpreta o objetivo e os riscos. Acompanhe os caminhos possíveis no desenho ou no resumo logo abaixo.

```mermaid
flowchart TD
  A[Pedido e restrições] --> B[A00 identifica objetivo e riscos]
  B --> C{Tarefa simples?}
  C -->|Sim| D[Trabalho direto e teste focal]
  C -->|Não| E[Inventário e rota sugerida]
  E --> F{Escopo e recursos suficientes?}
  F -->|Não| G[Indicar bloqueio e evidência ausente]
  F -->|Sim| H[Delegação nativa ou plano de CLI]
  H --> I[Conferir entregas e executar testes]
  I --> J{Alto risco ou liberação?}
  J -->|Alto risco| K[G01 faz revisão independente]
  J -->|Liberação| L[G02 avalia prontidão]
  K -->|Se houver liberação| L
  K --> M[Relatório com limites]
  L --> M
  J -->|Nenhum| M
  D --> M
  G --> M
```

1. **A tarefa é simples?** Resolva diretamente e teste o resultado.

2. **Precisa de outras especialidades?** Examine o projeto e a rota. Se faltar acesso, identifique a tarefa bloqueada e a evidência ausente.

3. **Há recursos suficientes?** Confira as entregas, execute testes e envolva as revisões pertinentes. Uma liberação de alto risco precisa de revisão independente (G01) e avaliação de prontidão (G02).

4. **O que sabemos ao final?** Relate o resultado e seus limites. O diagrama resume decisões do coordenador. Cada etapa precisa de evidência própria.

## O que atravessa cada fronteira

Ao investigar um resultado inesperado, procure a última saída que você conseguiu confirmar. A tabela mostra a entrada do próximo componente.

| Entrada | Componente | Saída que pode ser conferida |
|---|---|---|
| Pedido sem segredos e nomes de arquivos | `tools/guardian.py` e `tools/guardian_intent.py` | Hipóteses sobre modo, risco e perfis |
| Obrigações e contratos | `tools/guardian_platform.py` | Plano com responsáveis, dependências e limites |
| Tarefa autorizada | Conversa principal no Codex ou supervisor `tools/guardian_executor.py` | Entrega delimitada. Só o segundo caminho usa esse executor |
| Artefato e verificações exigidas | `tools/guardian_handoff.py` e consumidor independente | Aceitação ou rejeição vinculada ao conteúdo |
| Alteração revisada de CLI | `tools/guardian_integrate.py` | Prévia e identificação do patch antes da aplicação autorizada |

### Como interpretar os números do catálogo?

- **29 perfis centrais.** A00 coordena, 26 especialistas trabalham em seus campos e G01 e G02 fazem revisões.

- **Dez pacotes opcionais.** Juntos, ampliam a seleção para 39 perfis.

- **21 skills.** São guias de trabalho que orientam tarefas específicas.

- **132 capacidades em 12 macrodomínios.** São áreas de responsabilidade. Uma pessoa pode precisar de várias capacidades para resolver uma única tarefa.

Essas contagens não medem simultaneidade nem competência demonstrada. A dificuldade está em coordenar o trabalho e saber quando uma evidência ainda vale. Separar o sistema em serviços, por exemplo, não tornaria disponível uma ferramenta local ausente.

Consulte o [mapa técnico](ARCHITECTURE_EVOLUTION.md) para entender identidade e permissões ou os [contratos de entrega](COORDINATION_RUNTIME.md) para receber trabalho de outro agente.

<a id="roteamento"></a>

## Como uma sugestão de equipe é formada

Abra o [mapa do roteador](atlas/roteamento.html) localmente ou acompanhe esta consulta sem gravação. Antes de executar, faça uma previsão. Pedir para verificar a entrega em produção autoriza a entrega?

```sh
python tools/guardian.py route --project . --mode audit --prompt "Verificar no deploy em produção se há plano de retorno"
```

Procure estes campos na resposta de `tools/guardian.py route`.

| Campo ou etapa | Pergunta para orientar a leitura |
| --- | --- |
| Entrada com `--project` | Quais sinais vieram dos nomes dos arquivos? O inventário não testa a aplicação. |
| Modo, risco e `abstention_required` | A interpretação corresponde ao pedido? Se o último campo for verdadeiro, reveja o escopo antes de agir. |
| `agents` e `excluded_profiles` | Quais perfis entraram e por quê? Alguma responsabilidade ficou descoberta? |
| `phases` | A revisão ficou separada do trabalho? Confira G01 para risco alto ou crítico e G02 para entrega. Uma matriz obrigatória inválida bloqueia a rota. |
| `approval_boundaries` e `deployment_authorized` | O que precisa de autorização? Neste exemplo, espera-se `false` para a autorização de implantação. |

## Pipeline de decisão

Vamos voltar ao campo `preco`. Como transformar o pedido em uma tarefa que alguém possa verificar?

1. **Defina o resultado.** Pergunte se a tela antiga deve continuar exibindo o preço. Registre critérios de aceitação, dependências e ações proibidas.

2. **Escolha a intenção.** Descobrir consumidores é exploração (`EXPLORE`). Adicionar um campo é implementação (`BUILD`). Examinar a mudança é auditoria (`AUDIT`). Corrigir uma quebra é remediação (`REMEDIATE`).

3. **Compare hipóteses com fatos.** Em tarefas não triviais, use `guardian-routing` e o inventário estático. Leia os consumidores reais da API e confira criticidade e possíveis efeitos destrutivos.

4. **Avalie a arquitetura quando relevante.** Se faltar evidência, mantenha `undetermined` e identifique a lacuna.

5. **Selecione a equipe necessária.** Confira capacidades, ferramentas e permissões efetivas. Separe atividades independentes. Se duas pessoas precisam alterar o mesmo arquivo, ordene as mudanças ou use árvores de trabalho isoladas com integração planejada.

6. **Teste com a tecnologia real.** Exercite a tela antiga contra a resposta nova. Acione G01 para alto risco e auditorias e G02 para liberações.

7. **Conclua com fatos.** Registre alterações, testes, resultados, limitações, riscos restantes e aprovações externas necessárias.

## Política de risco

A mesma alteração pode afetar uma tela de demonstração ou uma cobrança real. Use a classificação como ponto de partida.

| Sinal | O que investigar |
| --- | --- |
| `low` | Mudança pequena, reversível e sem risco especial conhecido. |
| `medium` | Requisitos de arquitetura, dados ou preparação de versão sem sinal de efeito destrutivo. |
| `high` | Dinheiro, autorização, segurança, transações concorrentes ou destruição potencial. |
| `critical` | Ação destrutiva associada à produção ou a uma transação financeira. Reveja o contexto. |

O classificador textual pode exagerar ou deixar passar riscos. Confronte a sugestão com o código, a operação e as políticas da organização. O roteador não bloqueia implantações por conta própria nem concede permissões.

## Orquestração por ondas

Uma onda reúne tarefas que podem avançar juntas. No exemplo, alguém pode examinar a API enquanto outra pessoa lê a tela. Quem revisa a correção precisa esperar que ela exista.

O roteador sugere grupos de até quatro agentes em risco baixo, seis em risco alto ou crítico e oito em auditorias. O cliente controla o paralelismo efetivo. Com `max_concurrent_threads_per_session=4`, uma proposta com oito agentes não abre oito execuções simultâneas. A presença de G01 ou G02 na lista inicial também não antecipa a revisão.

## Fluxos de arquitetura

| Pergunta | Como responder |
| --- | --- |
| O que existe hoje (*As-Is*)? | Compare sinais estáticos, código e infraestrutura. Confirme a implantação separadamente. |
| Do que precisamos (*To-Be*)? | Avalie as oito dimensões de `architecture-dimensions.json`, com pesos e escala de 0 a 3, só quando todas tiverem evidência. Confirme a proposta em um registro de decisão (ADR) com critérios concretos. |
| O que falta (*gap*)? | O especialista S03 analisa dependências, alternativas, riscos, custos e migração com documentação e testes do projeto. |

Uma pontuação alta não obriga a adotar microsserviços nem elimina controles obrigatórios. A análise das lacunas exige julgamento além do cálculo.

## Governança

Cada tópico tem responsável e revisor no catálogo. O revisor pode variar por domínio. As descrições curtas de agentes e skills reduzem instruções concorrentes e uso de contexto. Registre a evolução das decisões em mudanças pequenas e versionadas.

Em `AUDIT`, mantenha independência e preserve o código. Confira se o ambiente realmente restringe a escrita. A instrução de leitura sozinha não cria essa restrição. Marque testes não executados como `não verificado`.

G01 e G02 emitem pareceres técnicos. Confirme à parte as aprovações exigidas por produto, operação e conformidade.

## Limitações da tecnologia

O utilitário Python usa regras para sugerir rotas. A delegação depende do coordenador, das ferramentas multiagente, do modelo, do cliente e das permissões. Os módulos não criam sessões do Codex por API nem disponibilizam ferramentas MCP desconectadas.

Para estimar o sucesso operacional, acompanhe execuções reais no Codex. No caso da tela de compra, volte à pergunta inicial. Depois da mudança, o usuário ainda consegue ver o preço correto?
