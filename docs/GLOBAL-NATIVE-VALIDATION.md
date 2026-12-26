# Existing global native profile validation — 2.4.4

## O Codex encontrou os perfis que instalei no meu usuário?

Imagine que 39 testes passaram em um projeto descartável. Ótimo! Mas de onde vieram os perfis? O teste padrão instala sua própria cópia. Para investigar o que o Codex encontra no seu perfil pessoal, escolha `--global-existing`.

| Sua pergunta | Primeiro passo | Como ler a resposta |
| --- | --- | --- |
| Quais perfis entrariam no teste? | `python tools/test_native_agents.py --global-existing --all --include-packs` | Confira o escopo planejado e 39 nomes. Essa prévia não consome cota nem confirma carregamento. |
| Instalei só o núcleo. E agora? | Faça a [prévia dos 29 perfis](VALIDATION.md) em modo de projeto. | O teste global exige também os dez pacotes opcionais. |
| O cliente realmente consegue chamar cada perfil global? | Prepare a execução abaixo. | Ela consome cota e exercita o cliente de linha de comando (CLI). |

## Antes de gastar cota

1. Use a cópia revisada do código que originou o pacote. Compare os arquivos com a instalação global, incluindo a documentação. Mesmo com `VERSION` igual, uma edição pode mudar os bytes.
2. Confirme os dez pacotes, o acesso às ferramentas e a cota disponível. Escolha uma pasta nova e vazia para os registros. Substitua o caminho de exemplo.
3. Execute a primeira linha e leia o diagnóstico. Só execute a segunda se você autorizou o piloto e a bateria de testes.

```powershell
python -B tools/test_native_agents.py --diagnose
python -B tools/test_native_agents.py --global-existing --all --include-packs --run --out C:/new-empty-evidence-directory
```

Em clientes não interativos compatíveis, o operador pode escolher explicitamente `--approvals-reviewer auto-review`. Confira a [verificação prévia](UPGRADE_240.md).

## Por que a verificação parou antes dos testes?

Esse modo deixa sua instalação no lugar. Ele procura `CODEX_HOME` ou a pasta pessoal `.codex`, confere se os agentes estão habilitados e compara versão, recibos, 39 perfis e arquivos distribuídos do runtime.

**Há dois perfis com o mesmo nome?** Examine os diretórios acima do projeto, o `config.toml` global e a pasta global `agents/`. Um perfil local, um mapeamento explícito ou outro arquivo que declare o mesmo nome torna a origem ambígua.

O verificador para, preserva as personalizações e não segue destinos `config_file`. Perfis sem relação com o Guardian podem ficar onde estão. A leitura de cada TOML explícito tem limite de 2 MB.

**A origem está clara?** O projeto de teste não traz perfis em `.codex` nem runtime em `.guardian`. O coordenador A00 usa o roteador global. Os agentes executam verificações reais sobre casos sintéticos com o modelo padrão e o sandbox `workspace-write` preservado.

## O que guardar como evidência?

Procure **os dois campos** no resumo, `runtime_scope: global-existing` e `global_unchanged: true`. O manifesto privado registra hashes de configuração explícita, política, recibos, perfis e runtime antes e depois. Mantenha-o na pasta de evidências. A coleta não lê arquivos de autenticação nem credenciais da raiz.

Relate o cliente e a revisão usados. Uma repetição parcial em projeto isolado não cobre o conjunto global. O verificador de publicação exige a instalação de projeto, portanto mantenha os dois resultados separados.

A descoberta controlada na CLI deixa em aberto o Desktop, a retomada de sessões, a qualificação profissional, a atestação remota e a resistência a um computador comprometido. Ao mudar a revisão, gere nova evidência.
