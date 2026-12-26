# Como contribuir para o Guardian

Você quer explicar uma falha? Comece pelo [caminho de quem usa o Guardian](README.md). Siga a ação no [mapa da arquitetura](docs/ARCHITECTURE.md) até encontrar a regra que decide o resultado. Procure o menor teste que reproduz o problema.

## Estou editando o arquivo certo?

- Este arquivo orienta quem trabalha no repositório.
- `global/AGENTS.md` contém as instruções que o instalador leva à conta.
- `project-template/AGENTS.md` contém as instruções que ele leva a um projeto.

Ao editar documentação, consulte o [guia de manutenção](docs/GUIA.md#manutencao) antes de entregar. Um exemplo de comando nunca autoriza a execução.

## Como retomo uma tarefa?

Use a política de coordenação instalada e as ferramentas versionadas aqui. Em trabalhos longos, salve os marcos com `tools/guardian_checkpoint.py` em `.guardian-state/current.json`. Deixe esse diretório fora do Git.

Quando alguém pedir “Continue”, confira o marco, o estado do Git e as evidências citadas. Se algo mudou, reconcilie as diferenças antes de escolher a próxima tarefa. Preserve o trabalho dos demais. Um resultado antigo não comprova que a versão atual passou.

## O que vale como evidência?

Não execute no computador código não confiável produzido por candidatos. Na avaliação profissional, trate os artefatos apenas como dados. Qualquer execução exige isolamento verificado separadamente para a linguagem e a tarefa em questão.

Testes públicos de desenvolvimento medem os critérios exercitados. Eles não validam o conjunto privado de avaliação, certificam pessoas ou demonstram desempenho universal.

## Quem escolhe a política de publicação?

Respeite a escolha explícita do operador. Mantenha a compatibilidade com `strict`. Quando ele escolher `operator-autonomous`, substitua a revisão humana e o teste nativo remoto pela aceitação nativa local corroborada e pelos pareceres independentes de G01 e G02.

Em ambos os casos, exija integração contínua (CI), procedência assinada do artefato, testes reais de recuperação, relato fiel e permissões efetivas. O registro da política documenta a escolha do operador. Não certifica competência profissional.
