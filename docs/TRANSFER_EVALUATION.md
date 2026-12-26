# Se os dados mudarem, o perfil ainda acerta?

**Um acerto se repete quando os dados mudam?** Registre a semente, a versão e a tentativa. Compare o mesmo papel em casos equivalentes e preserve tentativas que falharam. Variações públicas continuam sendo evidência de desenvolvimento.

[Guia por função](GUIA.md)

Imagine uma tela em que chega primeiro a resposta mais recente. Agora inverta a ordem. Qual resultado deve permanecer visível? É esse tipo de mudança que `guardian_transfer_cases.py` prepara em `PUBLIC_TRANSFER_DEVELOPMENT`, um conjunto público gerado a partir de uma semente para os 39 perfis instalados.

Cada perfil recebe de duas a quatro tarefas de análise com tipos explícitos. As duas variantes padrão mudam dados e conclusões de cada perfil. Antes da execução nativa, o supervisor calcula a resposta de referência e a omite das instruções públicas.

Escolha uma família para entender o que pode variar.

- **Interface e integração.** Respostas antigas, supressão durante composição pelo método de entrada (IME), tipos transmitidos ao consumidor e eventos duplicados.
- **Dados e operação.** Usuários únicos no denominador, confirmação incerta de transação, idempotência, transferências atômicas, limites exatos, causa de testes de mutação, capacidade serial, metas de recuperação e fronteiras de cache.
- **Governança.** Revogação em cadeia, requisitos de implantação, áreas de responsabilidade, permissões de locatários e autorização de PowerShell.

O gerador e as regras são públicos. Uma nova semente não cria avaliação privada, comparação independente ou certificação. O participante pode conhecer o gerador. Conferir o uso de ferramentas não impõe sigilo pelo sistema. Requisitos já definidos também não medem toda a habilidade de descobrir lacunas reais. Preserve os contratos e o aceite com tecnologias reais.

<a id="bounded-execution"></a>
## Quanto trabalho você vai iniciar?

Consulte primeiro a prévia sem chamadas ao modelo.

```powershell
python -B tools/guardian_transfer_cases.py --seed 20261102 --variants 2
python -B tools/test_native_transfer.py --seed 20261102 --variants 2 --repetitions 2
```

Após conferir a prévia, revisão do código, ferramentas nativas e autorização, você pode executar o ensaio.

```powershell
python -B tools/test_native_transfer.py --run --seed 20261102 --variants 2 --repetitions 2 --out C:/authorized-workspace/new-transfer-run
```

Escolha uma saída **nova e fora do repositório**. A CLI usa a autenticação normal do Codex, sem copiar credenciais ou instalar ganchos e confiança globais. A confiança temporária vale apenas no processo do projeto descartável. O isolamento e a revisão de permissões continuam em vigor. As chamadas de criação não podem substituir modelo e esforço herdados.

### Confira a conta antes de consumir cota

| Parâmetro | Padrão | Limite |
|---|---|---|
| Repetições por perfil | 2 | 2 a 5 |
| Variantes por sessão filha | 2 | 2 a 4 |
| Sessões filhas novas | 39 × 2 = 78 | 195 |
| Julgamentos | 78 × 2 = 156 | 780 |

No máximo três sessões filhas trabalham ao mesmo tempo. O prazo máximo é 7.200 segundos. Não há repetição automática após falha, prazo ou cota. Guarde os resultados das campanhas anteriores sem escolher apenas os melhores.

### Como conferir a execução?

Instale o núcleo e os dez pacotes no projeto descartável pelo executor. Ele confere os bytes dos perfis. A sessão de origem só pode usar ferramentas de colaboração. Não pode ler arquivos de referência nem a fonte. Cada filha trabalha sem ferramentas, sem delegar e sem receber respostas anteriores. Código gerado pelo candidato nunca é executado.

O coletor confere os registros após a execução. Compara perfil, origem, tarefa única, chamada e resposta de criação, conclusão, modelo real, JSON puro e ausência de ferramentas nas filhas. Havendo metadados de contexto na sessão principal, modelo e esforço precisam coincidir.

Divergência na origem, entre tentativas ou dentro de uma sessão impede o aceite. Dado ausente permanece desconhecido. A observação é local, sem atestação remota ou garantia de contenção.

<a id="result-interpretation"></a>
## Como ler o resultado?

Conte por perfil quantos julgamentos foram planejados, observados, aprovados, reprovados e ausentes. Mantenha todos os planejados no denominador. Uma sessão ausente, inválida ou inesperada, tarefa repetida, formato incorreto, ID desconhecido ou repetido, tipo ou valor errado e mudanças na fonte, perfil, caso, modelo ou esforço impedem êxito completo. Diferencie ausência de prova e erro observado.

**Quatro acertos em quatro significam risco zero?** O intervalo descritivo de Wilson de 95% para erros observados ainda tem limite superior de cerca de 49%. Relate ausências separadamente. Julgamentos da mesma sessão e repetições públicas se correlacionam. Não interprete esse intervalo como garantia de tentativas independentes. Sem classes binárias predefinidas, evite inventar taxas de falsos positivos e negativos.

Informe duração do lote separada da latência individual. Custo fica desconhecido sem medição independente. Preserve localmente eventos brutos e arquivos das filhas. Publique hashes de sessões, sem IDs brutos ou credenciais.

Vincule revisão, hashes reais de perfis, gerador, executor, conjunto e inventário público, semente, repetições, modelo observado e plataforma. A privacidade das permissões herdadas no Windows e a limpeza dos processos descendentes após expiração não são certificadas.

O resultado positivo é `OBSERVED_TRANSFER_NOT_CERTIFIED`. Ainda faltam revisão independente distinta e aceite do responsável no escopo. Sem provas adicionais, não conclua execução de navegador, tecnologia assistiva, provedor ou banco real, qualificação profissional, prontidão para produção, superioridade mundial, segurança geral, validade privada ou cumprimento dos 63 critérios profissionais restantes.

Para testar os controles, execute o comando a seguir.

```powershell
python -B -m unittest tests.test_transfer_cases -v
```

Confira os controles positivos e alterados dos 39 perfis, recusa de respostas de outras variantes, omissão da referência, limites de semente e orçamento, formatos fechados, observações ausentes e repetidas, divergência de modelo e esforço e restrições nativas de origem, perfil, conclusão e ferramentas.

<a id="batched-103-case-professional-projection-campaign"></a>
## E se você quiser os 103 casos profissionais?

Use `test_native_professional.py`. Essa campanha separada preserva os 103 recortes objetivos públicos, 39 perfis únicos, IDs, respostas esperadas e protocolo 3. A CLI usa lotes sequenciais de três perfis por padrão.

```powershell
python -B tools/test_native_professional.py --batch-size 3
python -B tools/test_native_professional.py --run --batch-size 3 --timeout 7200 --out C:/authorized-workspace/new-professional-run
```

Na prévia sem modelo, confira grupos, contagem de casos e tamanho das instruções em UTF-8. O padrão gera 39 sessões filhas e 13 sessões principais sequenciais, cada uma com até três filhas ativas. Contar sessões não informa quantidade de chamadas de API ou custo.

**Por que separar?** Uma execução anterior com uma única sessão principal retornou zero após só duas filhas e quatro resultados. Relatou confusão com o limite de encaminhamento e a gravação dos artefatos. A execução continua incompleta. Não incorpore o subconjunto bem-sucedido à nova campanha.

- Cada sessão principal recebe só o inventário do grupo e não grava arquivos. Um processo Python externo confiável lê as sessões e salva as respostas exatas. A00 inicia primeiro apenas em seu grupo. Nenhum outro grupo cria orquestrador adicional. Os nomes das tarefas são únicos em toda a campanha.
- Cada lote admite de um a cinco perfis. O prazo vale para toda a campanha, sem multiplicação por 13. Confira-o após a validação. Limite de cota ou taxa, prazo esgotado ou falta de confirmação das fontes e casos instalados impedem novos inícios.
- Antes do grupo seguinte, `private/batch_XX/` guarda instruções, saídas, erros, metadados da sessão principal, artefatos observados, diagnósticos e `result.json` imutável. Exceções brutas e caminhos ficam privados. O relatório público usa códigos fechados.
- `parent_session_id_sha256` identifica o ID por hash. `parent_record_sha256` resume os bytes reais do registro. Nenhum atesta remotamente a execução.

### Quando o lote inteiro passou?

Exija cada grupo uma única vez, sessões principais distintas, saídas bem-sucedidas, fontes e casos verificados, os 39 perfis atribuídos e todos os 103 IDs e resultados exatos. Uma saída zero parcial falha. Confira criação pareada, perfil, origem, conclusão e restrições de ferramentas. Divergência observada de modelo ou esforço em qualquer sessão bloqueia a conclusão. Esforço sem metadados fica desconhecido.

Preserve falhas sem repetição seletiva. Se um grupo ficar incompleto por razão diferente de cota ou prazo, os independentes podem continuar. A campanha permanece incompleta. Cota ou prazo interrompem os próximos grupos e registram `NOT_RUN` para todos os restantes.

A API `prompt(plan())` continua disponível para inventário integral. A CLI usa instruções limitadas ao lote. Nova campanha exige nova pasta, sem retomar acertos antigos. Mesmo o sucesso completo mede recortes públicos sobre dados. Ainda faltam julgamento qualitativo de especialista, testes de tecnologias e provedores reais, certificação de competência e autorização de publicação ou produção.

Para conferir regressões sem chamadas a modelos, execute o comando abaixo.

```powershell
python -B -m unittest tests.test_native_professional_batches tests.test_professional_cases -v
```
