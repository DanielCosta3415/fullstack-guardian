# Fontes e decisões de engenharia — consultadas em 14/10/2026

**Que fontes orientaram as escolhas?** Este registro é datado. Ao rever uma decisão, compare a versão estudada com a versão usada pelo projeto. Use a [arquitetura atual](ARCHITECTURE.md) para localizar onde cada escolha afeta o fluxo.

[Guia por função](GUIA.md)

## Documentação oficial OpenAI

1. [Como os subagentes herdam permissões?](https://developers.openai.com/codex/multi-agent) Compare o TOML pessoal e o do projeto.
2. [Qual arquivo AGENTS.md vale aqui?](https://developers.openai.com/codex/guides/agents-md) Confira descoberta e precedência das instruções.
3. [Onde ficam as skills?](https://developers.openai.com/codex/skills) Compare `.agents/skills` e `~/.agents/skills`.
4. [Onde conferir se os agentes estão ativos?](https://developers.openai.com/codex/config-reference) Procure `agents.enabled` e `agents.max_concurrent_threads_per_session`.
5. [Como escrever instruções e skills?](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) Referência para GPT-6 Astra de 11/09/2026.
6. [Como tornar uma regra verificável?](https://openai.com/index/harness-engineering/) Veja documentação enxuta e ciclos de retorno.
7. [Onde entra a revisão humana?](https://openai.com/index/open-source-codex-orchestration-symphony/) Conheça a coordenação do projeto aberto Symphony.
8. [Qual é o limite de uma permissão?](https://developers.openai.com/pt-BR/docs/sandboxing) Estude isolamento e aprovações.
9. [Está usando a Agents API?](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) Configure essa API separadamente da CLI Codex.

## Referências profissionais externas

10. Quer automatizar verificações de arquitetura? Veja [funções de aptidão, Martin Fowler e Thoughtworks](https://martinfowler.com/articles/fitness-functions-data-products.html).
11. Precisa justificar mais infraestrutura? Leia [Simplicity, Google SRE Workbook](https://research.google/pubs/the-site-reliability-engineering-workbook-chapter-simplicity/).
12. Para requisitos verificáveis de segurança de aplicações, consulte o [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/).
13. Para testar acessibilidade, procure os critérios da [WCAG 2.2 do W3C](https://www.w3.org/TR/WCAG22/).
14. Para entender os sinais que ajudam a investigar uma falha, abra a [documentação do OpenTelemetry](https://opentelemetry.io/docs/).

## Decisões aplicadas

Imagine uma alteração pequena que muda quem pode ver uma conta. O volume de código é baixo. E o risco? Essa pergunta explica várias escolhas do Guardian.

- **Comece pelas necessidades.** Avalie risco e arquitetura separadamente. Um sistema pequeno pode ser crítico. Justifique cada tecnologia pelo problema que resolve.
- **Escolha quem participa.** A sessão principal assume A00 por meio de `AGENTS.md`. Um perfil TOML sozinho não mantém um roteador ativo. Chame só especialistas relevantes e inclua auditoria independente quando o risco for alto.
- **Carregue a orientação necessária.** As skills usam descrições curtas e ativação contextual conforme a referência Astra.
- **Observe os controles reais.** Confira isolamento e aprovações no ambiente. O texto do TOML não impõe sozinho uma fronteira de segurança.
- **Teste sua conclusão.** Estrutura e casos sintéticos permitem conferir regras. Para avaliar agentes, observe uma execução real separada.

O Guardian é um projeto autoral que usou essas referências. A OpenAI não é a autora desta implementação.
