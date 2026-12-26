# Como avaliar a especialização de um perfil? · Contratos 1.1.0

**Quando um especialista demonstrou domínio?** Compare o escopo da tarefa, o método empregado e as verificações independentes. Execute variações com dados diferentes. Um perfil disponível, uma tarefa concluída e uma competência demonstrada respondem a perguntas distintas.

[Guia por função](GUIA.md)

Abra `docs/audit-role-remediation.json`. Escolha um dos 67 itens da auditoria de `f20bb5a` e procure seu identificador em `procedure` e `definition_of_done`. Você consegue apontar a mudança, a verificação específica, o teste local, o protocolo nativo e o que ainda falta aceitar?

Os 39 contratos explicam quando usar ferramentas e como receber o resultado de cada especialidade. Essas instruções não concedem ferramentas nem credenciais profissionais.

**Por que 67 registros não significam 67 aceites?** As quatro correções locais de referência, listas de capacidades e política de aprovação têm regressões próprias. Os demais itens detalham o contrato, um recorte local e o protocolo de teste nas tecnologias reais. Onde a afirmação depender de execução real ou revisão independente, exija essas provas.

## Três camadas distintas

### 1. Consegue interpretar os dados?

Nos 103 casos públicos de desenvolvimento, avaliamos somente recortes dos dados. O protocolo avançou de 2 para **3**. Para considerar uma tarefa pronta, exija evidência não vazia, conhecida e sem contradições. Preserve os resultados históricos com o protocolo original.

### 2. O teste percebe uma falha plausível?

Em `eval/professional-depth/catalog.json` há 39 exercícios, um por perfil. Escolha um. Procure tarefa, tecnologias exigidas, implementação defeituosa, resposta de referência independente, critérios, consumidor e limites.

O executor usa apenas implementações confiáveis permitidas. Você encontrará transações SQLite com reversão, reabertura e bloqueio, marcadores de progresso com desempate, autenticação HMAC sobre bytes, rotação limitada, transporte e resolução em memória, cache, consumidores de dados transmitidos e máquinas de estado.

Veja onde a simulação termina. Modelos de foco, renderização no servidor (SSR) e injeção de dependências (DI) não executam navegador, tecnologia assistiva, framework de interface ou .NET. O exemplo HMAC também não certifica JWT, OIDC ou a cadeia de assinatura de um fornecedor.

### 3. Quem pode confirmar o resultado real?

No recibo nativo de cada perfil, confira versão, revisão exata, controles positivo e negativo, argumentos, código de saída, motivo, arquivo, hash e cobertura de cada critério. Se faltou prova, registre o motivo. Produtor e consumidor precisam corresponder à atribuição do caso e ser pessoas ou agentes distintos.

O validador lê dados e retorna `produced_pending_independent_corroboration`. Ainda falta confirmar execução, identidade da sessão, sentido da conclusão e aceite pelo consumidor.

O executor não roda código, shell, comandos, URLs ou modelos do candidato. Também não faz chamadas externas, pagamentos, alterações de infraestrutura ou configuração global nem amplia permissões.

## Comandos reproduzíveis

Comece na raiz do repositório. Substitua `caminho/recibo.json` por um recibo real antes de usar `check`.

```powershell
python -B tools/guardian_professional_depth.py validate
python -B tools/guardian_professional_depth.py run
python -B tools/guardian_professional_depth.py run --role S13
python -B tools/guardian_professional_depth.py plan --role S04
python -B tools/guardian_professional_depth.py template --role S04
python -B tools/guardian_professional_depth.py check --case S04:depth:1 --result caminho/recibo.json
python -B -m unittest tests.test_professional_audit_improvements
python -B tools/guardian_catalog.py
python -B tools/generate_catalog_docs.py --check
```

**O modelo de recibo saiu sem aprovação. É um erro?** Esse é o ponto de partida de `template`. Execute as verificações autorizadas na aplicação, preserve registros reais e peça confirmação independente. Nunca preencha observações a partir do plano.

Use `<case_id>:criterion:<n>` em cada entrada `coverage`. Referencie verificações declaradas pelo ID ou explique a ausência. Uma obrigação continua existindo se faltar a ferramenta.

Para entender um controle negativo, compare a implementação correta com a versão defeituosa preparada (mutante). O teste passa com `exit_code=0` ao confirmar a rejeição pelo motivo previsto. Uma falha de importação ou do processo não serve.

Inverta a ordem dos casos independentes para detectar estado compartilhado. Renomeie IDs no grafo para observar se o comportamento esperado se mantém. São duas transformações de teste, sem garantia para todas as ordens ou transformações.

## Calibração, repetições e incerteza

Já tem observações públicas de desenvolvimento? `calibrate` compara os registros à política fixada por hash antes da execução. Ela define modelo, esforço, ambiente, dados, unidade de custo, mínimos e erro máximo por família. O módulo preserva modelo e esforço e não inicia avaliação de modelo por conta própria.

```powershell
python -B tools/guardian_professional_depth.py calibrate --result caminho/tentativas.json --policy caminho/politica.json
```

Confira os arquivos nesta ordem.

1. **Política.** Exija `schema_version=1` e `partition=PUBLIC_DEVELOPMENT`. Em `binding`, confira `model`, `effort`, `environment_sha256`, `dataset_sha256` e `cost_unit`. Use `guardian_qualification.digest(catalog)` da revisão atual. Em `families`, cada família indexada pelo executor exige `min_observations` e `max_error_rate`.
2. **Tentativa.** Inclua `case_id`, `attempt`, `outcome` (`passed`, `failed`, `not_run` ou `inconclusive`), `latency_ms`, `cost` (`kind` e `amount`), `policy_sha256` e o mesmo `binding`.
3. **Resumo.** Leia numerador, denominador, erros, ausências, resultados inconclusivos, intervalo de Wilson de 95% e número de amostras de latência. Separe custo estimado, medido e desconhecido na unidade fornecida.

Se houver divergência de contexto ou política, caso desconhecido, tentativa repetida, custo ou latência não finitos ou conjunto privado reservado, a ferramenta recusa a entrada. Sem observações, a precisão é desconhecida. Um recorte aprovado não autoriza promoção. O JSON sozinho não comprova autenticidade, independência ou qualificação.

## Fonte única e compatibilidade

De onde vêm as listas? `capability_summary()` deriva as capacidades tipadas do contrato. Confira 33 para a revisão de S04 e 132 para G01. Listas antigas concorrentes e remoção de IDs, inclusive 4.13 e 10.6, reprovam a verificação inicial.

O catálogo define identidade e instruções básicas. Os contratos definem métodos e capacidades. Os 39 arquivos TOML e os roteiros derivam dessas fontes sem mudar modelos ou permissões.

**Qual versão informar?** O formato continua no esquema v1. Os resultados precisam declarar `contract_version=1.1.0`. Mantenha hashes e versões antigas associados à revisão que os gerou. Identidades técnicas, títulos profissionais e responsáveis pela taxonomia e revisão foram preservados. Confira a versão separada do pacote nas [notas de versão](../RELEASE_NOTES.md).
