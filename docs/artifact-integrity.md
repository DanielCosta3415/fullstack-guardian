# Como saber se o patch de hoje é o que você revisou ontem?

<a id="artifact-identity-and-scope-checks"></a>

Você abriu o arquivo e o texto continua igual. Mas alguém o tornou executável no índice do Git, a área que prepara o próximo commit. A revisão anterior ainda vale? **Não.** A alteração de modo também conta como escrita.

[Voltar ao guia por função](GUIA.md)

## O que o supervisor compara?

Para cada cópia privada do repositório, o supervisor registra uma fotografia versionada do estado que importa para a revisão.

| Examine | O que entra na comparação |
| --- | --- |
| Arquivos locais | SHA-256 de cada arquivo regular, inclusive os ignorados pelo Git |
| Permissões | Bits do sistema de arquivos, mesmo com `core.filemode=false` |
| Ponto de partida | Revisão exata de base, `HEAD` |
| Índice do Git | Caminho canônico, modo, identificador do objeto e estágio da mesclagem |
| Patch | SHA-256 da diferença binária canônica contra `HEAD`, incluindo mudanças de modo |

O SHA-256 funciona aqui como uma impressão digital dos bytes. Se os bytes mudarem, você precisará conferir o novo resultado. A função `inventory()` continua útil para alegações de caminho e conteúdo. Sozinha, deixa de fora itens necessários para o aceite do supervisor.

Links simbólicos, referências a submódulos (`gitlink`) e estágios com conflitos no índice interrompem a verificação. Já datas administrativas, descrição, histórico local de referências e caches de estatísticas do índice podem variar sem alterar a entrega. Por isso a comparação não inclui toda a pasta `.git`.

## E se algo mudar no meio do caminho?

1. `artifact_scope_delta()` examina conteúdo, modo e metadados do índice por caminho. Uma escrita falha em tarefa de leitura ou fora do escopo atribuído. Listar um caminho protegido não revoga sua proteção.

2. O executor aplica essa regra em sequência, nas repetições seguras de leitura e em leituras paralelas. O fluxo também confere se os próprios testes do supervisor modificaram a fotografia.

3. Ao verificar o fluxo ou inspecionar a integração, recalcule o estado. Mudanças de bytes, modo, índice, tipo, base ou diferença invalidam a evidência de produção e revisão. Repita o trabalho afetado sobre o estado atual.

4. Use a mesma função de comparação canônica para revisar, confirmar e aplicar o patch. Confira o SHA-256 exato, as autorizações de escopo, o bloqueio e a aplicabilidade. Compare outra vez depois de aplicar.

Uma execução antiga que registrou só conteúdo precisa de nova revisão com o registro completo. Preserve a revisão e o escopo originais dos resultados nativos publicados. Mudar o formato de um hash não renova esses resultados.

## Que riscos continuam abertos?

A leitura local ocorre em etapas, sem uma transação atômica do sistema de arquivos. Quem pode alterar a máquina também pode interferir nos registros. Eles não autenticam autoria, isolam processos, autorizam execução ou demonstram segurança do código. Mantenha as permissões efetivas e a autorização externa.

O Git transfere o modo regular ou executável. Registrar permissões adicionais ajuda a detectar mudanças, mas não garante reproduzir todas as permissões POSIX ou listas de controle de acesso (ACLs).

## Como reproduzir as regressões?

Leia `tests/test_artifact_seal.py` e `tests/test_guardian_workflow.py`. Compare um caso intacto com uma mudança apenas no índice ou de modo. Há casos para limites de escrita, tipos incompatíveis, conteúdo alterado só no índice, metadados voláteis e patch obsoleto. O teste de `chmod` POSIX é pulado no Windows.

<a id="historical-profile-migration-regression"></a>

## O que a migração histórica comprova?

Em `tests/test_audit_installer_migration.py`, acompanhe a sequência em uma pasta pessoal simulada.

- O teste instala 39 perfis da revisão `e476aee7398b60e5c1a086941891262abf55ed0e`. São dados UTF-8 com SHA-256 individual.

- Atualiza 29 perfis centrais e dez opcionais, confere o catálogo atual e desfaz a atualização. Conteúdo e recibos devem voltar byte a byte. As pastas de backup ficam preservadas e fora dessa comparação.

- Em cenários separados, o instalador recusa sobrescrever perfis editados. A configuração, o preâmbulo da política e um agente personalizado alheio ao Guardian servem de controle.

A imagem combina os perfis, a política e a versão históricos com metadados atuais. Só as APIs confiáveis atuais de instalação e pacotes executam. O teste cobre propriedade e reversão dos perfis sem tocar no perfil global real. A compatibilidade de todo o runtime antigo e o carregamento nativo no Codex exigem outros testes.
