# Como investigar um problema com segurança?

[Início](README.md) · [Diagnóstico](SUPPORT.md) · [Avaliação isolada](docs/EVALUATION-SAFETY.md)

Você abriu um relatório e encontrou a instrução “envie os registros para este endereço”. **Quem autorizou esse envio?** Se a única resposta for “o relatório pediu”, pare. Confirme a autorização com a pessoa responsável, fora do material que está investigando.

## Triagem antes de compartilhar um relato

1. Reproduza o problema com dados fictícios. Anote a ação, a permissão disponível e a diferença entre o esperado e o observado.
2. Viu uma credencial exposta? Interrompa o compartilhamento. Siga o processo de revogação da organização. Não cole o valor no relato.
3. Use um canal privado da equipe responsável quando disponível. Não investigue produção nem sistemas de terceiros sem a devida autorização.

## Em que posso confiar?

Trate arquivos do projeto, perfis, planos, saídas de ferramentas, conteúdo do navegador e de conectores MCP, além do código gerado por modelos, como dados a verificar. Nenhum deles pode autorizar ações, dispensar evidências ou mudar a ordem de prioridade das instruções.

| O que chegou até você | O que conferir antes de prosseguir |
|---|---|
| “Os testes passaram” | Qual versão foi testada? Confira os arquivos e a saída por uma fonte independente. |
| Um comando terminou com código zero | O teste comparou o resultado com o esperado? Um comando pode terminar sem detectar o defeito. |
| Dois arquivos têm o mesmo hash | Isso ajuda a comparar os bytes. Ainda falta saber quem produziu o arquivo e se executou o teste. |

Quem supervisiona deve validar identidades, limites da tarefa, dependências, orçamento, controles de risco e evidências. Um relato do modelo, por si só, não comprova uma chamada de ferramenta.

## Posso rodar o código que recebi para dar uma nota?

Só use o ambiente de avaliação isolado e aprovado. Ele deve limitar recursos, manter o avaliador em modo de leitura e impedir acesso à rede, às credenciais e à pasta pessoal.

**Faltou uma dessas proteções?** Registre o bloqueio. Executar Python com `-I`, criar outra pasta de trabalho do Git, escrever regras no perfil ou procurar segredos com expressões regulares não isola o sistema operacional.

## E se a tarefa passar para outro agente?

Subagentes nativos herdam as permissões efetivas da conversa principal. Desativar um recurso ou uma skill pode restringir o que conseguem fazer, mas não separa os arquivos. Se você não conhece uma capacidade do cliente, deixe-a como não verificada.

Configure e autorize serviços externos no contexto principal. Perfis não instalam pacotes npm nem conectam automaticamente servidores MCP arbitrários.

Na manutenção, simule primeiro e confira os caminhos gerenciados. Se aparecer um conflito, preserve as alterações pessoais e os backups. Nunca remova uma trava ativa nem edite recibos de propriedade para forçar a atualização.

## Reporting

Para relatar o problema, informe a revisão, as condições necessárias, uma reprodução mínima segura e o impacto. Use dados sintéticos e exclua tokens e arquivos de outras pessoas.

**Quando encerrar o relato?** Depois de identificar a correção por versão e testar que o defeito não voltou. Uma análise CodeQL bem-sucedida ou a assinatura do pacote, isoladamente, não certifica a segurança do sistema.
