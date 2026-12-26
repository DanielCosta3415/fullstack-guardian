# Como a plataforma começou? · 2.2.0-dev.1

**Quais eram as metas originais?** Registro histórico. Para saber o que pode ser demonstrado hoje, consulte o [estado por revisão](COMPLETION-STATUS.md). Preserve as datas e os critérios anteriores ao comparar decisões.

[Guia por função](GUIA.md)

Imagine abrir a proposta quando a branch `feat/guardian-platform-foundation` trazia a prévia `2.2.0-dev.1` e a `main` estável ainda estava em `2.1.0`. O que você pediria antes de aprovar? A prévia exigia integração contínua (CI) e ainda não tinha certificação para produção. Para voltar ao presente, confira [VERSION](../VERSION) e a [migração](UPGRADE_240.md).

<a id="features-implemented-in-the-pr"></a>
## O que entrou na proposta?

1. **Quem faz o quê?** Havia 29 roteiros centrais com verificações por tarefa, 12 contratos de etapas e 12 skills correspondentes no Codex.
2. **Posso acrescentar perfis?** Dez pacotes opcionais usavam registro local, simulação antes de aplicar e verificações de colisão, travessia de caminhos, links simbólicos e pontos de nova análise do Windows.
3. **Em que ordem?** Um grafo sem ciclos ordenava especialistas e revisões conforme o risco, com limites de aprovação e validação do formato das provas.
4. **Onde executar?** A CLI exigia instruções escritas por tarefa, Git limpo, cópia de trabalho isolada, checkpoints persistentes, prazo e recuperação manual após falha. A verificação nativa opcional consultava metadados locais.
5. **Como incorporar?** `tools/guardian_integrate.py` oferecia prévia e aplicação explícita. Recusava arquivos sem rastreamento ou protegidos, planos de alto risco e destinos com mudanças locais. Exigia revisão humana e confirmação SHA-256. Aplicava um patch sem commit. Testar, enviar e implantar continuavam separados.
6. **Como comparar?** O ensaio opcional usava instruções com hash, mesmo modelo e esforço, avaliador externo e métricas ausentes identificadas. Um gerador determinístico produzia três casos sintéticos.
7. **E se a instalação falhar?** Havia simulação, trava exclusiva, backup, troca atômica por arquivo e recuperação separada para interrupções.
8. **Onde conferir?** Um diário local encadeava hashes e indicava evidência ausente sem presumir autenticação. Havia script de aceite Windows e testes Python unitários e de integração na CI.
9. **De onde veio o ZIP?** A prévia tinha versão própria, ZIP reproduzível, manifesto SHA-256 e fluxo manual ou por tag para atestar a origem via OIDC antes de enviar. Só integrar código não emitia atestado.
10. **Quem procurava falhas?** CodeQL para Python em commits, propostas e semanalmente. Uma varredura isolada não certifica segurança.

<a id="what-the-tests-establish"></a>
## O que você podia concluir dos testes?

Confira a última revisão da proposta. A matriz previa Windows, Ubuntu e macOS com Python 3.11 a 3.13. Casos sintéticos cobriam isolamento das cópias Git, recusa de estado corrompido ou falha, instalação seletiva e reversão de pacotes, contratos independentes de SDK, recuperação, integração por hash, avaliação independente e reprodução do ZIP.

Se a CLI era simulada, você só observava o executor. Ainda precisava demonstrar a criação de um agente nativo e a adequação do patch ao pedido.

<a id="remaining-real-environment-requirements"></a>
## O que dependia do ambiente real?

- **Windows.** A opção `scripts/Validate-WindowsCodex.ps1 -RunNative` exigia Desktop ou CLI compatível e autenticado, acesso local e cota do usuário. Era preciso verificar sessões filhas e os 29 perfis.
- **Comparação.** Repetir ensaios pareados com .NET, API e consistência financeira, verificar independência do avaliador e informar incerteza. Os três casos de Python eram só um teste inicial.
- **Procedência e segurança.** Executar o fluxo autorizado, conferir atestação assinada do GitHub, revisar ameaças com uma pessoa independente, testar permissões, arquivos hostis e falhas injetadas e corrigir achados do CodeQL.
- **Operação e nuvem.** Integrar com aprovação humana em aplicativos representativos, ensaiar incidentes e restauração, conferir políticas de credenciais, locatários e acesso a modelos e obter autorização de produção. Sistemas inacessíveis permaneciam sem comprovação.
- **Interrupção.** Cancelar ou reconectar sessões dependia de APIs nativas. O executor externo parava para evitar efeitos duplicados. O instalador não garantia atomicidade entre arquivos, recuperação de toda trava antiga ou reversão após qualquer queda de energia.
- **Cota.** Ajustar esforço automaticamente exigia telemetria confiável exposta pelo Codex. Não invente valores.

<a id="stable-merge--release-conditions"></a>
## Quando seria possível promover?

Retire a proposta do rascunho, confirme testes, revisão de código, procedência, preservação das configurações e aceite nativo Windows documentado. Uma versão final exige decisão explícita. Mantenha `2.2.0-dev.1` distinta de `2.1.0` e de uma plataforma certificada.

Continue em [plataforma](PLATFORM_ENGINEERING.md), [distribuição](DISTRIBUTION.md) ou [validação](VALIDATION.md).
