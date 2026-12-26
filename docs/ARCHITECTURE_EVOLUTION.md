# A ferramenta passou. Por que outra pessoa não consegue repetir o teste?

<a id="current-architecture-and-audit-driven-evolution"></a>

Comece com duas perguntas. **Qual caminho cada pessoa usou? Que arquivos o cliente encontrou?** Compare revisão, instalação, perfis disponíveis e verificações executadas. Um perfil recém-instalado pode exigir outra sessão.

`VERSION` identifica o pacote de origem. Para saber se ele foi aceito e publicado, consulte o [processo de publicação](RELEASE_ACCEPTANCE.md).

<a id="as-is-two-execution-paths-one-accountable-principal"></a>

## Dois caminhos, um coordenador

No Codex, o coordenador principal (A00) delega aos perfis que o cliente oferece e confere cada entrega. Na linha de comando supervisionada, ele trabalha com contratos fechados, permissões delimitadas, cópias privadas do Git, testes, revisão e integração.

| Onde investigar? | O que você encontra | O que ainda precisa conferir |
| --- | --- | --- |
| Instruções globais, de projeto e skills | Como A00 interpreta obrigações e escolhe os fluxos | Permissões reais e recarga no cliente |
| Contratos e catálogo | Métodos e responsabilidades por 132 capacidades, 29 perfis centrais e dez opcionais | Instalação, carregamento, execução e competência de cada perfil |
| Descoberta e planejamento | Inventário, intenção e sugestões de responsáveis e etapas | Interpretação humana do contexto e autorização |
| Delegação nativa | Papéis e ferramentas expostos pelo Codex | O cliente controla o agendamento. Confira a disponibilidade atual. |
| Linha de comando supervisionada | Controles do supervisor | Isolamento efetivo do sistema operacional |
| Avaliação | Regressões estáticas, dados, identidade nativa e testes de domínio | Validação privada e qualificação profissional |
| Distribuição e operação | Instalação transacional, recuperação, hooks opcionais, política versionada e retomada | Confiança em hooks, acesso à conta e autorização para produção. A cota não reinicia tarefas. |

A implantação é simples, com Python, JSON, TOML e Git. O fluxo de controle tem complexidade intermediária. Antes de acrescentar um componente, procure uma necessidade mensurável. Conte os riscos do negócio atendido, não os módulos do Guardian.

<a id="implemented-inventory-responsibility-boundary-m11"></a>

## M11 · Um arquivo de teste pode enganar o inventário?

Imagine `main.py` na raiz. Mesmo sem manifesto, Python é uma hipótese. Acrescente `tests/fixtures/dotnet/demo.csproj`. O projeto de exemplo não deve mudar a equipe para .NET. Agora coloque arquivos `.py`, `.csproj` e `.tsx` no produto. O inventário mantém os três sinais com baixa confiança. Abra o código para decidir.

`inspect_project` examina nomes, sem importar código ou executar manifestos. Em `architecture_as_is_heuristic`, procure contagens e extensões excluídas. O esquema superior continua compatível com a validação de planos.

- Testes, cenários de teste (*fixtures*), exemplos, arquivos gerados e documentação ficam separados do produto. A integração contínua (CI) indica entrega do produto.
- Diretórios `*-fixtures` contam como cenários. A pasta filha `work/` na raiz conta como gerada. A própria raiz pode se chamar `work`.
- A busca não desce em `.guardian-state/`. Nomes são pistas. Se o projeto foge da convenção, examine a estrutura antes de concluir.

<a id="implemented-identity-boundary-m12"></a>

## M12 · Estou testando a mesma instalação?

Na raiz, compare a identidade do pacote com o diagnóstico do usuário.

```powershell
python -B tools/guardian_fingerprint.py doctor --root .
python -B install.py --user --doctor
```

O primeiro comando lê arquivos delimitados e mostra versão, revisão Git, alterações rastreadas, contagens e hashes do runtime, perfis e contratos. Sem marcador Git próprio, a revisão fica desconhecida. Herdar o commit de uma pasta acima apontaria para outro projeto.

O segundo confere recibo, arquivos e política antes de informar a identidade. Nenhum deles chama modelos ou lê autenticação do Codex. ZIP e instalação podem conter conjuntos diferentes. Compare o escopo antes dos hashes.

Com `--evidence-file`, o bloco opcional `runtime_binding` reúne exatamente `runtime_sha256`, `profiles_sha256`, `contracts_sha256` e `revision` da observação.

| Resultado | Seu próximo passo |
| --- | --- |
| `NOT_VERIFIED` | Falta o vínculo. Registre a origem. |
| `STALE` | Investigue a divergência. Mudar só o nome exibido já altera o hash do perfil, mesmo preservando ID e permissões. |
| `MATCHED_NOT_AUTHENTICATED` | As referências coincidem. Confirme a procedência separadamente. |

Em todos os casos, `native_verified=false`. Corrobore sessão, modelo, ferramentas, tecnologia e dados usados. Antes de refatorar um import privado, consulte as [dependências internas](INTERNAL_APIS.md).

<a id="to-be-and-acceptance-without-unsupported-claims"></a>

## Como decidir o próximo passo?

Junte obrigação, artefato, testes, lacunas e decisão de quem recebe. Inclua metadados Git e bytes. Teste erros plausíveis, compare as exigências da publicação com os resultados e respeite as restrições observadas no cliente.

O coordenador escolhe a menor equipe suficiente, separa as escritas paralelas e reavalia mudanças. Exija testes delimitados e revisão independente antes de publicar. Marque explicitamente o que ficou sem verificação, como execução nativa, navegador, .NET, nuvem ou conjunto privado.
