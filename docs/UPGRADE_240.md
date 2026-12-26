# Guardian 2.4.4 | Guia de migração e verificação

**Você quer atualizar sua instalação ou testar o código de uma nova versão?** Se é seu primeiro contato, siga a [instalação](DISTRIBUTION.md). Para migrar na série 2.4, comece pelo destino que você já usa.

| Sua tarefa | Como começar | O que conferir no fim |
| --- | --- | --- |
| Atualizar a conta ou o projeto | Anote escopo, revisão e pacotes. Guarde o recibo anterior e as evidências em separado. Simule `--update` na nova distribuição. | Resolva conflitos antes de aplicar. Repita `--doctor` no mesmo destino. Confira cada pacote opcional. |
| Testar uma mudança no código | Use uma pasta descartável. Preserve sua instalação global. | Gere novos resultados para a revisão testada. |
| Preparar uma distribuição | Confira a assinatura e o SHA-256 do ZIP. | Mantenha separadas as decisões de publicar, atualizar localmente e aceitar o trabalho profissional. |

No Windows, use `scripts\Guardian.cmd` para a prévia de perfis e acrescente `-Browser` para o teste no navegador. O inicializador respeita a política de execução. A suíte preserva variáveis vazias do Git ao simular o ambiente. O ZIP usa entradas sem compressão para evitar diferenças entre plataformas.

### Veio da 2.4.0? Confira duas regressões

- **Intenção.** Em português, “no deploy em produção” inclui a revisão G02. Em inglês, “no deployment to production” preserva a exclusão. Confira os dois sentidos corrigidos na 2.4.1.
- **Formulário.** No exercício S05, encontre o campo rotulado com `id="amount"` e `name="amount"`. Verifique se Pay envia o mesmo formulário. Controles ocultos ou inertes não atendem ao requisito.

## 1. Evidência vinculada (GS-01, GS-02, GS-07, GS-11)

### Um arquivo chamado medição já prova a latência?

Ainda falta saber **o que foi medido**. Recrie planos antigos pela linha de comando do planejador. Preserve recibos e aceites na revisão de origem.

1. Descreva a prova como `artifact:medicao-p95.json` ou `check:task-s19:0`. Um nome simples de arquivo com extensão também é aceito. Esclareça qualquer ambiguidade.
2. Confira `obligation_evidence` no plano. O produtor deve entregar o arquivo, seu hash real e referências nas obrigações e verificações.
3. O supervisor define comandos aprovados. Confira se cada um mede o requisito pedido.
4. Quem recebe a entrega precisa ser diferente de quem a produziu. Para provas específicas, o destinatário usa um JSON na pasta da execução.

No exemplo, um teste aprovado cobre duas obrigações da tarefa `task-s19`.

```json
{
  "binding": "<acceptance_binding do estado checked desta execução>",
  "acceptances": [
    {"task_id":"task-s19","obligations":["REQUEST-1","latencia"],"checks":["task-s19:0"]}
  ]
}
```

Substitua o marcador de `binding` pelo valor do supervisor. Confira o conjunto de parcelas aceitas. Se uma obrigação ficou de fora, o trabalho ainda está incompleto. A identidade informada pelo operador não autentica o participante externamente.

### Como conferir a sequência de uma correção?

Em `BUILD`, espere o primeiro resultado, registre a edição em outra chamada e aguarde o segundo teste. Em S24, confira a delegação compartilhada de preço e a preservação dos resultados. Em S08, inclua zero e confira os dois saldos.

Em auditorias, procure a exceção exata quando o caso a exigir. Uma mensagem ou um código de erro isolado pode esconder uma falha diferente.

## 2. Seleção e escopo (GS-04, GS-05, GS-06, GS-09, GS-12)

Compare um ajuste de um pixel com a avaliação de uma entrega em produção. Você esperaria a mesma equipe? Na última linha, substitua os caminhos por registros observados no cliente.

```sh
python -B tools/guardian.py inspect --project .
python -B tools/guardian.py route --prompt "Ajuste a cor de um pixel na tela"
python -B tools/guardian.py route --prompt "production readiness"
python -B tools/guardian.py route --prompt "Playwright" --mode explore --stage requirements
python -B tools/guardian.py route --prompt "contratos OpenAPI" --codex-home CAMINHO_CODEX --roles-file roles.json --capabilities capabilities.json
```

- **Inventário.** Confira `technology_evidence`, limite da busca e sinais excluídos.
- **Disponibilidade.** Leia `availability`. Sem observações do cliente, a consulta descreve o catálogo. Perfis em disco não demonstram execução.
- **Elegibilidade.** Os argumentos opcionais seguem os requisitos de `plan`. Consulte a [coordenação](COORDINATION_RUNTIME.md). Registre só o que observou. G02 avalia prontidão, mas a publicação exige autorização própria.

## 3. Contratos e diagnóstico (GS-03, GS-10, GS-15)

### Meu relatório ainda está na versão 1. Posso convertê-lo?

Preserve o original e trabalhe em uma cópia. `audit-template` gera `guardian-audit-2`. O leitor legado sinaliza a limitação e rejeita registros sem identificação, impacto ou evidência. Investigue as lacunas antes de prosseguir.

Mantenha as capacidades. Revise cada achado e determine a gravidade separadamente da prioridade. Use esta função para converter um item de cada vez.

```python
from tools.guardian_audit import audit_finding

def converter(achado_profissional, gravidade_revisada):
    return audit_finding(achado_profissional, severity=gravidade_revisada)
```

Espere apenas `severity` e `finding`. O campo `finding` deve obedecer ao [contrato profissional](../core/finding-v1.schema.json). Depois de converter todos os itens, mude `schema` na cópia para `guardian-audit-2` e execute `python -B tools/guardian.py gate --report copia.json`.

**Recebeu `BLOCKED`?** Uma estrutura correta ainda pode conter achados graves legítimos. Se um comando terminar com erro, a tarefa fica em `blocked`. Leia `blocked_reason` e o registro local. Confira se as provas mudaram antes de decidir se é seguro repetir a ação.

## 4. Diagnóstico, distribuição e regressão (GS-08, GS-13, GS-14)

### O que posso conferir sem chamar modelos?

Use Python 3.11 ou superior. A sequência confere versões, catálogo, inventário e roteamento. Depois executa a suíte por módulo, diagnostica o ambiente e apresenta uma prévia dos perfis.

```sh
python -B tools/guardian_version_docs.py
python -B tools/generate_catalog_docs.py --check
python -B tools/guardian.py validate
python -B tools/guardian.py eval
python -B tools/run_tests.py --by-module
python -B tools/test_native_agents.py --diagnose
python -B tools/test_native_agents.py --all --include-packs
```

A integração contínua executa uma descoberta única por combinação de sistema e Python. O lançador local configura UTF-8 e arquivos temporários. `--by-module` separa processos sem filtrar casos. Compare o código de saída e também os nomes e motivos dos testes ignorados.

Se precisar de `--temp-dir`, escolha um caminho curto e gravável. No Windows, apenas com permissão da política local, `--by-module --distribution-remote-signed` define RemoteSigned só no processo de teste do inicializador. O PowerShell mantém a política persistente. Respeite as regras gerenciadas do ambiente.

### Quando começa o consumo de cota?

O próximo comando **consome cota desde o piloto**. Escolha uma pasta nova fora da cópia do repositório. O exemplo pressupõe autorização explícita para revisão automática em cliente compatível. Sem essa opção, vale a configuração herdada.

```sh
python -B tools/test_native_agents.py --run --all --include-packs --out NOVA_PASTA --approvals-reviewer auto-review
```

Se o piloto bloquear, leia o diagnóstico e mantenha o sandbox ativo. Separe cada tentativa e guarde os registros completos em privado.

O exemplo instala temporariamente 39 perfis em projeto. Sem `--include-packs`, `--all` seleciona os 29 centrais. Para a instalação pessoal, use a [validação global](GLOBAL-NATIVE-VALIDATION.md) da mesma revisão.

### O pacote corresponde à revisão?

Se você mantém o projeto, `python tools/guardian_version_docs.py --write` sincroniza os títulos controlados com `VERSION`. Sem argumentos, o verificador sinaliza divergências. Preserve as notas históricas.

Execute as duas primeiras linhas. Guarde `archive_sha256` do resultado completo e substitua `DIGEST_VERIFICADO` na última.

```sh
python -B tools/build_release.py
python -B tools/verify_distribution.py --archive dist/fullstack-guardian-2.4.4.zip
python -B tools/verify_distribution.py --archive dist/fullstack-guardian-2.4.4.zip --require-sha256 DIGEST_VERIFICADO
```

Com `--archive`, o verificador compara manifesto e conteúdo com a cópia do Git antes da instalação descartável. Sem essa opção, constrói um ZIP temporário. A última linha verifica o arquivo e os dois vizinhos, `MANIFEST.sha256.json` e `SHA256SUMS.txt`.

Só então avalie revisão, política, procedência e autorização de publicação. Gerar um arquivo com o número correto ainda deixa essas decisões em aberto.
