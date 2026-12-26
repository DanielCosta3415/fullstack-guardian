# Como preparar uma revisão profissional com dados? · P0

**Como registrar o parecer de um especialista humano?** Escolha o caso, identifique a evidência avaliada e registre discordâncias. Um formulário exportado sem julgamento independente é apenas preparação. Consulte os [casos públicos](PROFESSIONAL_CASES.md) antes de selecionar uma amostra.

[Guia por função](GUIA.md)

`tools/guardian_professional_review.py` prepara e inspeciona provas dos 103 cenários públicos `independent_sme`. Para avaliar alguém, ainda faltam tarefas concretas, evidência de execução e revisão adequada.

No uso independente, a ferramenta resolve caminhos padrão a partir da pasta das ferramentas instaladas. Não executa modelos, código candidato, comandos externos ou avaliadores. Também não instala dependências, acessa credenciais ou declara uma versão pronta.

<a id="commands"></a>
## Por onde começar?

```powershell
python tools/guardian_professional_review.py preview
python tools/guardian_professional_review.py validate --manifest submissions.json --artifact-root evidence
python tools/guardian_professional_review.py review-export --out NEW_DIRECTORY
python tools/guardian_professional_review.py review-export --manifest submissions.json --artifact-root evidence --out NEW_DIRECTORY
python tools/guardian_professional_review.py review-ingest --bundle NEW_DIRECTORY --review reviewed.json
```

Antes de exportar, verifique quem controla os dados e o que pode ser compartilhado. Os arquivos podem conter material sensível e não confiável. A ferramenta não remove informações pessoais nem envia arquivos.

`review-export` requer um destino novo dentro de uma pasta existente. Confira o que entra no pacote.

- O índice reúne os 103 cenários, nomes dos artefatos exigidos, critérios públicos numerados e hashes. A lista explícita de campos públicos exclui `oracle`, respostas de aceite e futuros campos privados.
- As provas opcionais viram arquivos `.bin` identificados pelo conteúdo. Os hashes das submissões vinculam o manifesto original do operador.
- O índice omite autor, modelo e caminhos originais. **O texto dos cenários e os arquivos ainda podem identificar a autoria.** Ocultar metadados não garante anonimato ou isolamento.

Sem submissões, as evidências e os critérios ficam `NOT_VERIFIED` ou `unknown`. A ferramenta não produz respostas profissionais nem preenche observações. No manifesto de exemplo, substitua o hash pelo resumo calculado sobre os bytes reais.

```json
{
  "schema_version": 1,
  "submissions": [{
    "case_id": "S08:professional:1",
    "author_id": "operator-assigned-candidate-id",
    "revision": "operator-supplied-source-revision",
    "model": "observed-model-identifier",
    "artifacts": [{"path": "professional-result.json", "sha256": "64-lowercase-hex-characters"}]
  }]
}
```

### O que conferir antes de enviar para revisão?

1. Inclua o resultado profissional e as provas independentes como arquivos referenciados. O módulo calcula hashes. Use o supervisor e o validador profissional para verificar protocolo, execução, revisão do código e identidade do modelo.
2. Use caminhos relativos normalizados. Evite travessia, unidades, UNC, barras invertidas, nomes reservados do Windows, aliases e caminhos duplicados mesmo com diferença de maiúsculas. Links simbólicos e pontos de nova análise do Windows, inclusive nos ancestrais, são recusados.
3. Respeite 4 MB por arquivo, 32 MB por pacote e 1.024 arquivos de conteúdo único. O JSON rejeita chaves repetidas e constantes não finitas.
4. Use pasta de preparação protegida pelo sistema. As verificações não isolam um processo malicioso que grave ao mesmo tempo. Se houver interrupção de entrada ou saída, inspecione a pasta parcial e escolha um destino novo. Nunca a sobrescreva.

<a id="review-protocol"></a>
## Como preencher o parecer?

Copie `review-template.json` para fora do pacote imutável. Preencha identificador do revisor, classe, critérios e justificativa. Inclua cada caso e cada critério numerado exatamente uma vez.

- `supported` indica que as provas sustentam a conclusão.
- `contradicted` indica que a contradizem.
- `unknown` mantém visível o que ninguém conseguiu avaliar.

Nos dois primeiros casos cite hashes do próprio caso. Antes de importar, a ferramenta reconfere conjunto, critérios públicos e todos os artefatos citados. Vincula a revisão ao hash do índice canônico e rejeita nomes trocados, critérios ausentes, aprovações extras e evidências emprestadas de outro caso.

### Quem emitiu o parecer?

Use `AI_ADVISORY` para sugestões de IA ou `EXTERNAL_REVIEW_UNAUTHENTICATED` para parecer externo cuja identidade e competência a ferramenta não autenticou. Ela rejeita `human_approved`, assinaturas inventadas e `AUTHENTICATED_SME`.

O SHA-256 vincula os bytes, mas não prova autoria, independência, competência, veracidade, atualidade ou execução. Mesmo se os pareceres concordarem, as duas classes retornam `qualified_cases: 0`, `reviewer_identity_authenticated: false`, `competence_verified: false` e `qualification: NOT_VERIFIED`.

Confira por caso o estado das provas, a classe, as contagens de cada julgamento e as duas posições por critério. Alegações do candidato continuam sem comprovação. Os pareceres expressam opiniões sobre arquivos identificados. A justificativa bruta fica no arquivo original. Para publicar dados privados ou pareceres brutos, obtenha autorização separada.

<a id="external-gates-still-required"></a>
## O que falta para uma avaliação privada?

Autores independentes precisam criar casos e manter os segredos do avaliador fora do acesso da conta e do sistema do candidato. Ocultar respostas no índice não resolve isso. O relatório mantém `private_holdout_validated: false` e os metadados registram `BLOCKED_EXTERNAL_ISOLATION_REQUIRED`.

Ainda são externos a política de identidade e competência, os recibos de execução independente, tarefas representativas, critérios calibrados e aprovação autenticada. Esta etapa P0 não cria casos privados, verifica políticas de confiança, autentica revisores por criptografia nem executa as 103 tarefas.

<a id="verification"></a>
## Como testar a coleta?

Execute `python -B -m unittest tests.test_professional_review -v`. Procure testes de exclusão de respostas, incógnitas explícitas, aprovação falsa, classes de parecer, casos e critérios completos, hashes alterados, JSON inválido, proteção contra sobrescrita, aliases, limites de tamanho e ocultação de metadados.

A suíte usa dados sintéticos, sem modelo ou especialista. Simula atributos do Windows de forma determinística, sem criar uma junção privilegiada.
