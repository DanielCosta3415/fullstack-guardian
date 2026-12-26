# Arquitetura do Guardian

O Guardian organiza decisões na conversa do Codex e fornece programas locais para repetir verificações. Imagine uma equipe que precisa trocar o formato de uma resposta HTTP. A primeira pergunta é quem depende do campo. A segunda é como detectar uma quebra antes da entrega. Uma rota sugere os especialistas, mas é a evidência de compatibilidade que permite tomar a decisão.

## Do pedido à decisão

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

**Leitura em texto.** A conversa principal decide se resolve diretamente ou consulta a rota. Se faltar acesso, relata o bloqueio. Com recursos suficientes, confere a entrega e envolve as revisões aplicáveis. Para uma liberação de alto risco, ambas as revisões importam. O diagrama resume decisões do coordenador, sem prometer que um script executa cada etapa.

## O que atravessa cada fronteira

| Entrada | Componente | Saída que pode ser conferida |
|---|---|---|
| Pedido sem segredos e nomes de arquivos | `tools/guardian.py` e `tools/guardian_intent.py` | Hipóteses sobre modo, risco e perfis |
| Obrigações e contratos | `tools/guardian_platform.py` | Plano com responsáveis, dependências e limites |
| Tarefa autorizada | Conversa principal no Codex ou supervisor `tools/guardian_executor.py` | Entrega delimitada. Só o segundo caminho usa esse executor |
| Artefato e verificações exigidas | `tools/guardian_handoff.py` e consumidor independente | Aceitação ou rejeição vinculada ao conteúdo |
| Alteração revisada de CLI | `tools/guardian_integrate.py` | Prévia e identificação do patch antes da aplicação autorizada |

A base tem 29 perfis (A00, 26 especialistas, G01 e G02). Os dez pacotes opcionais ampliam o catálogo para 39. As 21 skills orientam o trabalho. A taxonomia descreve 132 capacidades em 12 macrodomínios. São dimensões diferentes, e o número de perfis não indica paralelismo nem competência comprovada.

A complexidade está na coordenação e na validade das evidências. Implantar serviços separados acrescentaria operação sem resolver a indisponibilidade de uma ferramenta local. A criticidade varia por tarefa. Use o [mapa técnico](ARCHITECTURE_EVOLUTION.md) para entender identidade, observação e permissões e os [contratos de entrega](COORDINATION_RUNTIME.md) para revisar uma transferência.

<a id="roteamento"></a>

## Como uma sugestão de equipe é formada

O [mapa do roteador](atlas/roteamento.html) acompanha a execução de `tools/guardian.py route`. Você pode conferir o mesmo caminho com um exemplo sem gravação.

```sh
python tools/guardian.py route --project . --mode audit --prompt "Verificar no deploy em produção se há plano de retorno"
```

- **Entrada.** A CLI lê um pedido e, quando recebe `--project`, inclui o inventário do projeto. O inventário observa nomes de arquivos. Ele não testa a aplicação.
- **Interpretação.** O roteador calcula o modo e o risco. Quando `abstention_required` for verdadeiro, reavalie o escopo antes de agir.
- **Revisão.** A política verifica G01 para risco alto ou crítico e G02 para entrega. Uma matriz obrigatória inválida bloqueia a rota. As fases de revisão ficam separadas dos grupos de trabalho.
- **Saída.** Leia `agents` e suas razões, `phases`, `excluded_profiles` e `approval_boundaries`. A referência ao deploy pede avaliação de prontidão. O campo `deployment_authorized` permanece falso.

## Pipeline de decisão

1. Entender objetivo, critérios de aceitação, contexto, dependências e proibições.
2. Distinguir exploração (`EXPLORE`), implementação (`BUILD`), auditoria (`AUDIT`) e correção (`REMEDIATE`). Identificar criticidade e possíveis ações destrutivas.
3. Para pedidos não triviais, chamar `guardian-routing` e realizar inventário estático. Tratar resposta como candidato, não como decisão definitiva.
4. Quando arquitetura for relevante, avaliar As-Is, To-Be, criticidade e lacunas. Sem evidência suficiente, manter resultado `undetermined`.
5. Selecionar agentes de acordo com fluxo/capacidades, minimizar delegações e confirmar permissões e tools.
6. Dividir atividades independentes; tarefas de escrita compartilhada devem ser sequenciadas ou isoladas em worktrees.
7. Verificar implementação com testes reais da stack. Escalonar G01 para alto risco e auditorias. Convocar G02 para releases.
8. Consolidar relatório: evidências, testes executados, alterações, risco residual, limitações, aprovação externa requerida.

## Política de risco

- `low`: escopo reduzido, mudanças reversíveis e nenhum risco especial conhecido.
- `medium`: requisitos arquiteturais, dados ou preparação de release sem indícios de efeito destrutivo.
- `high`: dados financeiros, autorização, segurança, transações concorrentes ou ação destrutiva potencial.
- `critical`: ação destrutiva associada a produção ou transação financeira; reavaliar por contexto.

**Atenção:** esse classificador textual é conservador, superficial e sujeito a falsos negativos e falsos positivos. A classificação real pode ser elevada por fatos encontrados no repositório, riscos operacionais e políticas da organização. O roteador não faz *enforcement* de deploy nem concede permissões.

## Orquestração por ondas

O roteador sugere grupos de até quatro agentes em baixo risco, seis em risco alto ou crítico e oito em auditorias. Esses números **não são limites reais de execução paralela**; a configuração do Codex é quem limita subagentes simultâneos (`max_concurrent_threads_per_session=4` na configuração de exemplo). O A00 deve delegar tarefas independentes; etapas de revisão ocorrem **depois** da implementação. O roteador pode incluir G01/G02 na lista inicial, mas **não** significa executá-los ao mesmo tempo que o implementador.

## Fluxos de arquitetura

As-Is: sinais estáticos e evidências de código/infra, nunca tratados como demonstração da arquitetura implantada.

To-Be: oito dimensões com escala 0-3 e pesos definidos em `architecture-dimensions.json`; avaliação somente quando todas possuem evidência declarada. To-Be preliminar deve ser confirmado via ADR e critérios concretos. O agregado não pode eliminar controles compulsórios nem forçar microsserviços por uma pontuação alta.

Gap: análise qualitativa feita pelo S03 com dependências, trade-offs, riscos, custos e plano de migração. O script não finge gerar GAP completo autonomamente sem documentação e teste do projeto.

## Governança

- Todo tópico tem responsável principal e revisor no catálogo; revisores podem variar com domínio.
- `AUDIT` é funcionalmente independente e não altera código. Autonomia de modelos não implica sandbox somente leitura; a execução deve realmente estar configurada para esse acesso.
- Evidências de testes não executados são marcadas como `não verificado`, jamais inferidas.
- G01 e G02 são recomendações técnicas, não substituem aprovação do proprietário do produto, do responsável por produção ou do compliance.
- Descrições de agentes e skills são sucintas para reduzir instruções concorrentes e uso de contexto.
- Avaliações e padrões de arquitetura devem ser incrementais e versionados, não reescritas indiscriminadas.

## Limitações da tecnologia

O utilitário Python realiza **roteamento simbólico**. A delegação efetiva depende do agente principal do Codex, das ferramentas de multiagentes, do modelo, da versão do cliente e das permissões. Nenhum módulo cria sessões do Codex por API nem pressupõe acesso a ferramentas MCP que não estejam conectadas. Sem integração com o Codex real, não é possível demonstrar taxas de sucesso operacional.
