# O foco voltou ao lugar certo quando você fechou o diálogo?

<a id="browser-interaction-acceptance"></a>

Abra o diálogo, remova o botão que o abriu e pressione Escape. Para onde vai o foco? Procurar um atributo no HTML não responde à pergunta. Observe o teclado no navegador e confira se o foco chega ao título que continua na página.

[Voltar ao guia por função](GUIA.md)

## Como executar o teste?

`tools/guardian_browser_checks.py` aceita apenas o cenário revisado em `eval/browser-fixtures/`. Código candidato e JavaScript gerado ficam de fora. A primeira linha mostra a prévia. Para executar, use a segunda com uma pasta nova. A terceira testa o próprio verificador.

```powershell
python -B tools/guardian_browser_checks.py
python -B tools/guardian_browser_checks.py --run --out work/browser-checks-new
python -B -m unittest tests.test_browser_checks -v
```

### Windows 2.4.4

No pacote extraído ou runtime instalado, escolha `scripts\Guardian.cmd` para a prévia dos 39 perfis ou `scripts\Guardian.cmd -Browser` para executar os cenários.

- O inicializador procura PowerShell 7 em Program Files, no PATH e no runtime selecionado do Codex Desktop. Precisa de Python 3.11+ no PATH, pelo inicializador Python ou junto do PowerShell integrado. Se a política bloquear scripts, mantenha a restrição e use os comandos Python permitidos.

- A verificação procura Node e Playwright juntos no pacote WindowsApps selecionado do Codex e junto ao Python empacotado em execução. Também aceita o cache existente do Codex e Node no PATH. Dispensa junções, versões fixas do pacote e caminhos pessoais predefinidos.

- No Windows, usa Chrome ou Edge instalado quando disponível. Na ausência desses canais, precisa do Chromium integrado já instalado. Confira as versões e os hashes dos pontos de entrada das dependências no relatório. A compatibilidade vale para a versão observada.

**O navegador não abriu?** O teste não instala pacotes npm nem navegadores. Registre como bloqueio qualquer dependência ausente, falha de inicialização, recusa de conexão local, tempo esgotado, verificação desconhecida ou erro no cenário.

### O que acontece durante a execução?

O controlador abre um servidor HTTP temporário apenas em **127.0.0.1**. Cada variante usa navegador sem janela e contexto novo, sem perfil pessoal ou armazenamento herdado. A página intercepta pedidos fora da origem local. Tráfego de fundo do navegador e isolamento de rede do sistema operacional ficam fora dessa garantia.

Ao terminar, o controlador fecha contextos, navegador e servidor. Em caso de tempo esgotado, o auxiliar Python encerra a árvore de subprocessos. Permanecem as configurações globais, permissões, confiança e restrições do sandbox.

<a id="discriminating-checks"></a>

## Como saber se o teste realmente detecta o erro?

Aplique as mesmas dez verificações ao controle correto (`baseline`) e a nove versões com erros intencionais. Cada variante precisa produzir **exatamente** as falhas previstas. Se a importação falhar, o processo parar ou faltar uma verificação, você ainda não demonstrou o defeito.

| Variante | Verificações que devem falhar |
|---|---|
| baseline | Nenhuma |
| double-submit | single_enter_and_click, composition_guard |
| composition-unchecked | composition_guard |
| error-clears | error_preserves_draft_focus |
| error-unassociated | error_associated |
| stale-applies | stale_navigation_rejected |
| focus-leak | dialog_keyboard_trapped |
| restore-lost | escape_restores_mounted_fallback |
| cache-unscoped | tenant_locale_cache_separated |
| plural-wrong | plural_rtl_timezone |

Por exemplo, `double-submit` duplica também o Enter legítimo após a composição de texto. Por isso duas contagens precisam falhar. O início e o fim da composição são eventos sintéticos do DOM combinados com o teclado do Playwright. Para verificar um editor de método de entrada (IME) do sistema operacional, faça um teste específico.

Procure no relatório os valores do DOM (a página em execução), a ordem do foco, o retrato de acessibilidade, as contagens de ações, as exceções do console e as versões.

<a id="obligation-mapping-and-limits"></a>

## O que cada resultado permite afirmar?

| Obrigação | O que observar | O que fica em aberto |
| --- | --- | --- |
| S05-P1 | Enter e clique, composição, rascunho e foco após erro, rejeição de resultado antigo | IME real e efeitos repetidos no servidor |
| S06-P1 | Ordem de teclado, foco, rótulo, erro associado e retrato de acessibilidade | Anúncios assistivos, outros navegadores e conformidade WCAG completa |
| RB-S17-1 | Tab e Shift+Tab ficam no diálogo. Escape fecha e leva o foco ao título ainda presente após remover o botão. Confira o foco final. | Leitor de tela e outros comportamentos modais ou inertes |
| RB-S17-2 | Uma resposta antiga não sobrescreve novo estado nem rascunho | Repetição no servidor, tempo esgotado na gravação, reautenticação e reconciliação |
| RC-09-EVAL, RC-09-DESIGN | Versão, teclado, foco, retrato ARIA, erros e transições | Tempo dos anúncios e compatibilidade assistiva geral |
| S04-P1 | DOM, erros de console e chaves de cache por cliente, localidade e quantidade | Renderização no servidor, hidratação e cache real do servidor |
| S07-P1 | Plural e fuso horário com Intl, direção da direita para a esquerda, separação por cliente e localidade | Idioma alternativo, pseudolocalidade, expansão e outras localidades |
| RB-S19-1, RB-S19-2 | Sem cobertura | Carga, objetivo de serviço, pool, percentil 99 e causas de desempenho |

Consulte os critérios WCAG 2.2 de [teclado 2.1.1](https://www.w3.org/TR/WCAG22/#keyboard), [ordem de foco 2.4.3](https://www.w3.org/TR/WCAG22/#focus-order) e [identificação de erro 3.3.1](https://www.w3.org/TR/WCAG22/#error-identification). Um atributo ou retrato ARIA não comprova o que um leitor de tela anuncia.

No Playwright, veja [contextos](https://playwright.dev/docs/api/class-browser), [teclado](https://playwright.dev/docs/api/class-keyboard) e [retrato ARIA](https://playwright.dev/docs/api/class-locator#locator-aria-snapshot).

<a id="recorded-local-development-run"></a>

## Um exemplo histórico de diagnóstico

Em 2 de novembro de 2026, três tentativas contaram histórias diferentes.

1. Em `work/browser-checks-20261102-r1`, o sandbox abriu Chrome, mas bloqueou HTTP local.

2. Em `r2`, a execução revisada com conexão local revelou a segunda falha de `double-submit` após a composição. A expectativa passou a exigir ambas.

3. Em `work/browser-checks-20261102-r3/report.json`, Chrome 156.0.8078.76 e Playwright 1.62.1 registraram 100 observações. O controle e as nove variantes corresponderam ao esperado, sem exceção JavaScript nem pedido da página para fora da origem.

Tecnologia assistiva e IME do sistema ficaram `NOT_VERIFIED`. O resultado não certifica modelos ou profissionais. O relatório identifica os bytes do cenário e do verificador. Se mudarem, execute outra vez.
