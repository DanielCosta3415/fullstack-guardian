# Quem decide como validar uma versão?

**Quem pode escolher a política de liberação?** Registre a decisão do operador antes de reunir evidências. Uma execução remota indisponível não muda a política escolhida. Verifique os requisitos comuns e os específicos na [aceitação](RELEASE_ACCEPTANCE.md).

[Guia por função](GUIA.md)

Imagine que seu executor remoto ficou indisponível. Você pode trocar de política por conta própria? Só o operador de confiança pode fazer essa escolha explícita.

- Com `--policy strict`, o padrão da linha de comando, continuam valendo a revisão humana da proposta de mudança (PR) e a execução do Codex em máquina remota dedicada.
- Com `--policy operator-autonomous`, o operador pode aceitar execução nativa local e pareceres independentes de IA. Registre que as duas atividades anteriores ficaram de fora.

O verificador rejeita políticas desconhecidas, combinações incompatíveis de argumentos e substituições implícitas. Um texto no repositório, um artefato ou uma sugestão de agente não escolhe a política. Verificar também não publica, instala globalmente, concede permissão nem autentica uma pessoa.

<a id="evidence-retained"></a>
## Que provas você precisa reunir?

Comece pelo identificador de 40 caracteres do commit. Nas duas políticas, confira no GitHub se **todas** as provas apontam para essa revisão.

- A integração contínua (CI) terminou com sucesso em pelo menos nove tarefas?
- O avaliador isolado passou e produziu o artefato de aceite sem pular testes?
- A PR saiu do modo rascunho?
- A atestação do ZIP confere com o commit e o fluxo de publicação desse repositório?

Se uma verificação falhou, a revisão mudou ou a procedência não confere, pare. Em separado, o operador verifica instalação, atualização, reversão, remoção e testes reais no ambiente instalado com esse pacote.

### Escolheu a política autônoma?

Use uma cópia limpa na revisão exata. Reúna quatro conjuntos de provas locais.

1. **Execução.** Guarde a saída completa do teste nativo dos 39 perfis. Exija código de saída zero, nenhum perfil ausente e dados protegidos e código-fonte intactos. O resumo público sozinho é insuficiente.
2. **Sessões.** Entregue exatamente 39 registros brutos. Confira identidades distintas, catálogo completo e mesma sessão de origem. Cada sessão filha deve terminar e emitir uma resposta final.

   Relacione cada chamada de `check.py` à saída pelo identificador da chamada, comando exato e diretório do caso. A regra do esquema 2 exige a asserção preparada ou a comparação antes/depois. Dizer “passou” não basta.
3. **Integridade.** Verifique de novo os hashes dos dados protegidos e as verificações de cada caso. Compare byte a byte o ambiente instalado, o catálogo, o executor e os 39 perfis com a fonte fixada.

   Em pasta temporária, o verificador usa os geradores confiáveis dessa revisão para recriar dados, critérios e inventário. Perfis, modos, regras e manifesto protegido precisam coincidir. Um JSON local não pode trocar BUILD por AUDIT nem substituir a asserção. Caminhos com links ou pontos de nova análise do Windows são recusados.
4. **Revisão.** G01 (`guardian_independent_auditor`) e G02 (`guardian_release_auditor`) precisam ser sessões filhas distintas da implementação, ambas concluídas. As respostas finais vinculam commit, hash exato do ZIP, decisão e hash das declarações. Um relatório que aponta para outra revisão falha.

### Como informar as provas ao verificador?

- Use `--local-native DIRECTORY` para o diretório existente. Repita `--native-session FILE.jsonl` exatamente 39 vezes e `--advisory-review REPORT.json` duas vezes.
- Por padrão, `--source-root` usa a cópia do verificador. Inclua `--verify-external --repo OWNER/REPO --revision EXACT_COMMIT --artifact EXACT.zip --ci-run CI_ID --grader-run GRADER_ID --pr-number PR_ID`.
- Omita `--native-run` e `--trusted-reviewer` nessa política.

O verificador lê as provas como dados. Ele não executa código das transcrições ou dos candidatos. Cria e remove apenas a pasta temporária dos dados confiáveis. Evidências, código, instalação e GitHub permanecem intactos.

<a id="advisory-review-binding"></a>
## Como conferir se o parecer pertence a este ZIP?

Veja os oito campos que o revisor precisa avaliar.

```json
{
  "gate": "G01",
  "revision": "40-character exact commit",
  "artifact_sha256": "64-character exact ZIP SHA256",
  "kind": "AI_ADVISORY",
  "decision": "ACCEPTED_WITH_LIMITATIONS",
  "findings_unresolved": 0,
  "limitations": ["State the actual local assurance boundary"],
  "implementation_session": "native parent identity"
}
```

G02 informa sua própria identificação e suas limitações. Para cada parecer, siga esta ordem.

1. Calcule `guardian_local_acceptance.review_claim_digest(report)` sobre os oito campos. A função usa SHA-256 do JSON em UTF-8, chaves ordenadas, separadores compactos e `ensure_ascii=False`.
2. Se o revisor realmente aceitou com ressalvas, sua resposta final deve conter a linha literal `GUARDIAN_RELEASE_REVIEW DIGEST`, substituindo DIGEST pelo valor calculado, além do commit, hash do ZIP e `ACCEPTED_WITH_LIMITATIONS`. O vínculo inclui limitações e pendências. A marca nunca ordena aprovação.
3. **Só depois** da resposta final acrescente `session_record`, o caminho explícito, e `session_sha256`, o SHA-256 do arquivo bruto concluído. Esses campos ficam fora do cálculo anterior para evitar dependência circular.

Se alguém acrescentar linhas à transcrição, o hash do arquivo perde a validade. Inspecione o registro terminado antes de refazer o vínculo sem alterar as declarações avaliadas. Não use chaves de assinatura, cópias da autenticação do Codex ou serviços externos de identidade.

<a id="trust-boundary-and-claims"></a>
## O que você pode afirmar depois?

A classificação é `LOCAL_OPERATOR_OBSERVED_MUTABLE_HOST_RECORDS` e `AI_ADVISORY_LOCAL_ONLY`. Quem controla a conta local pode falsificar registros, dados e pareceres. O verificador detecta lacunas, versões antigas e inconsistências. A procedência OIDC do GitHub autentica a construção do ZIP, sem atestar execução local, transcrições ou competência profissional.

Leia estes campos juntos.

- `human_review_recorded_by_github=false` e `remote_native_test_performed=false` registram as duas exclusões.
- `policy_acceptance_passed=true` vale para a revisão e o ZIP registrados. Veja o limite em `policy_acceptance_scope=AUTOMATED_VERIFIER_REQUIREMENTS_ONLY`.
- `complete_release_acceptance_passed` continua falso enquanto faltarem instalação, recuperação manual ou decisão do operador. Consulte `core/release-policy-matrix-v1.json`.
- `publication_authorized` permanece falso. A ferramenta é de leitura e uma etiqueta de versão estável não dá autorização para publicar.

O teste local básico não certifica toda a taxonomia. Os 103 desenhos profissionais abertos, os casos reservados pelo avaliador, o experimento A/B real e a interface Desktop exigem provas próprias. A política não habilita ganchos globais nem transforma um plano em teste executado.

Guarde o relatório e os registros de aceite do pacote junto à versão. Assim, quem a recebe pode conferir exatamente o que passou.
