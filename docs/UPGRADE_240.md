# Guardian 2.4.3 | Guia de migração e verificação

**Origem e destino.** Este guia acompanha a série 2.4. Quem instala pela primeira vez pode ir direto à [instalação](DISTRIBUTION.md). Para atualizar, anote o escopo original, a revisão e os pacotes presentes. Simule `--update` na nova distribuição. Compare conflitos antes de aplicar e repita `--doctor` no mesmo destino. Guarde o recibo anterior e a evidência separadamente.

Na versão 2.4.3, use `scripts\Guardian.cmd` para validar os perfis no
Windows ou acrescente `-Browser` para verificar o navegador. O inicializador
respeita a política de execução. A suíte preserva as variáveis vazias do Git
ao simular o ambiente. Verifique novamente a assinatura e o SHA-256 do ZIP.
O pacote usa entradas sem compressão para evitar diferenças entre plataformas.

Ao migrar da 2.4.0 para uma revisão que inclui as correções da 2.4.1, confirme que “no deploy em produção” inclui G02 e
que “no deployment to production” preserva a exclusão. O exercício S05 exige
que o campo rotulado tenha `id="amount"` e `name="amount"` e que o botão
Pay envie o mesmo formulário. Controles ocultos ou inertes não satisfazem o
exercício. Execute a validação novamente para obter evidências da nova revisão.

Esta é uma versão do código-fonte. Publicação, atualização local e aceitação
profissional são decisões separadas. A validação de desenvolvimento deve usar uma
pasta descartável e não exige substituir a instalação global atual.

## 1. Evidência vinculada (GS-01, GS-02, GS-07, GS-11)

Recrie planos antigos pela CLI do planejador. Não edite recibos nem transporte
aceites entre revisões. Quando uma obrigação declara uma prova, use
`artifact:medicao-p95.json` ou `check:task-s19:0`. Um nome simples de arquivo
com extensão também é aceito. Esclareça descrições ambíguas antes de verificar.
O plano conserva a exigência em `obligation_evidence`. O produtor deve incluir
o artefato na entrega, seu hash real e referências nas obrigações e verificações.

O supervisor define os comandos aprovados. Verifique se cada comando mede o
requisito. A existência de um arquivo não comprova a qualidade da medição.
Ao revisar tarefas com provas específicas, o destinatário designado deve usar
um arquivo JSON no diretório da execução. Exemplo ilustrativo para uma tarefa
com duas obrigações cobertas por uma verificação aprovada.

```json
{
  "binding": "<acceptance_binding do estado checked desta execução>",
  "acceptances": [
    {"task_id":"task-s19","obligations":["REQUEST-1","latencia"],"checks":["task-s19:0"]}
  ]
}
```

Substitua o valor ilustrativo pelo valor do supervisor. Exija análise distinta
do produtor. O conjunto das parcelas aceitas deve cobrir as obrigações. Um
aceite parcial não permite concluir o trabalho. A identidade informada pelo
operador não constitui autenticação externa.

Nos casos BUILD, aguarde o primeiro resultado, registre a edição em uma chamada
separada e aguarde o segundo teste. S24 verifica delegação de preço compartilhada
e preservação dos resultados. S08 inclui zero e a preservação de ambos os saldos.
Os casos de auditoria podem exigir uma exceção específica. Uma mensagem isolada
ou um código de erro sem a exceção correta não comprova uma falha intencional.

## 2. Seleção e escopo (GS-04, GS-05, GS-06, GS-09, GS-12)

```sh
python -B tools/guardian.py inspect --project .
python -B tools/guardian.py route --prompt "Ajuste a cor de um pixel na tela"
python -B tools/guardian.py route --prompt "production readiness"
python -B tools/guardian.py route --prompt "Playwright" --mode explore --stage requirements
python -B tools/guardian.py route --prompt "contratos OpenAPI" --codex-home CAMINHO_CODEX --roles-file roles.json --capabilities capabilities.json
```

Confira os arquivos em `technology_evidence`, o limite de varredura e os sinais
excluídos. A rota informa `availability`. Sem observações do cliente a consulta
é de catálogo. Os argumentos opcionais têm os mesmos requisitos de elegibilidade
do comando plan. Consulte [coordenação](COORDINATION_RUNTIME.md). Não deduza
disponibilidade dos arquivos instalados nem fabrique registros de execução.
G02 avalia prontidão. Essa classificação não autoriza publicação.

## 3. Contratos e diagnóstico (GS-03, GS-10, GS-15)

O comando `audit-template` passa a gerar `guardian-audit-2`. Preserve o relatório
v1 original. O leitor legado sinaliza a limitação e rejeita registros sem
identificação, impacto ou evidência. Para migrar, mantenha as capacidades,
revise os achados e use a função abaixo para cada um. Informe a gravidade
independentemente da prioridade. Não preencha campos ausentes com evidência fictícia.

```python
from tools.guardian_audit import audit_finding

def converter(achado_profissional, gravidade_revisada):
    return audit_finding(achado_profissional, severity=gravidade_revisada)
```

O objeto resultante contém apenas `severity` e `finding`. O segundo campo segue
[o contrato profissional](../core/finding-v1.schema.json). Após converter todos
os itens, altere o campo schema da cópia para `guardian-audit-2` e execute
`python -B tools/guardian.py gate --report copia.json`. BLOCKED pode indicar
achados legítimos de gravidade alta mesmo sem erros de estrutura.

Um comando que termina com erro mantém a tarefa em `blocked`. Consulte
`blocked_reason` e o registro local correspondente. Alterações nas provas
continuam impedindo validação. Não reinicie automaticamente uma ação incerta.

## 4. Diagnóstico, distribuição e regressão (GS-08, GS-13, GS-14)

Use Python 3.11 ou superior. Os primeiros comandos não chamam modelos.

```sh
python -B tools/guardian_version_docs.py
python -B tools/generate_catalog_docs.py --check
python -B tools/guardian.py validate
python -B tools/guardian.py eval
python -B tools/run_tests.py --by-module
python -B tools/test_native_agents.py --diagnose
python -B tools/test_native_agents.py --all --include-packs
```

A CI executa uma descoberta única por combinação de SO e Python. O lançador
local configura UTF-8 e temporários. A opção `--by-module` separa processos sem
filtrar casos. Compare os nomes e motivos dos testes ignorados, além do retorno.
Se a política local permitir, em Windows use `--by-module --distribution-remote-signed`
para definir RemoteSigned só no processo de teste do inicializador. Nenhum ajuste
persistente de PowerShell é feito. Para políticas gerenciadas, siga as regras do
ambiente. Use um caminho curto e gravável em `--temp-dir` quando necessário.

O comando seguinte **consome cota**, incluindo um piloto inicial. Use uma nova
pasta externa ao checkout. A opção de revisão automática é explícita, somente
para clientes compatíveis e operadores autorizados. Se omitida, vale a configuração
herdada. Não desative o sandbox. Verifique o diagnóstico quando o piloto bloquear.

```sh
python -B tools/test_native_agents.py --run --all --include-packs --out NOVA_PASTA --approvals-reviewer auto-review
```

Sem `--include-packs`, `--all` usa os 29 perfis principais. O exemplo acima
instala 39 perfis temporariamente em um projeto. Para comprovar os globais da
mesma revisão veja [validação global](GLOBAL-NATIVE-VALIDATION.md). Mantenha
cada tentativa separada. Trate os registros completos como privados.

O cabeçalho vigente é gerado por `python tools/guardian_version_docs.py --write`
a partir de VERSION. A verificação sem argumentos sinaliza divergências. Mantenha
as notas históricas intactas e a publicação separada do número de versão.

```sh
python -B tools/build_release.py
python -B tools/verify_distribution.py --archive dist/fullstack-guardian-2.4.3.zip
python -B tools/verify_distribution.py --archive dist/fullstack-guardian-2.4.3.zip --require-sha256 DIGEST_VERIFICADO
```

O modo sem `--archive` constrói um ZIP temporário. Com arquivo explícito, o
verificador confere o manifesto e os conteúdos contra o checkout antes da
instalação descartável. O último comando confere o ZIP e os arquivos adjacentes
`MANIFEST.sha256.json` e `SHA256SUMS.txt`. Use o
valor `archive_sha256` retornado pela verificação completa. A publicação continua
sujeita a revisão, política, procedência e autorização independentes.
