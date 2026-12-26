---
name: setup
description: Instale, diagnostique ou atualize o Full-Stack Guardian no Codex local, preservando personalizações.
---

# Onde você quer usar o Guardian?

Quer apenas conhecer o instalador? Mostre a simulação e pare antes de gravar. Quer usar o Guardian em projetos atuais e futuros? Prefira a instalação na conta. Se a pessoa escolher um único projeto, mantenha esse escopo em todas as etapas.

Use esta skill apenas para uma configuração do plugin pedida explicitamente. O guia `docs/DISTRIBUTION.md` do pacote explica os dois destinos e a recuperação.

## 1. Confira o ambiente

A raiz do plugin fica dois níveis acima do diretório desta skill. Procure `install.py`, `core/`, `tools/` e `global/`. Não baixe outro repositório. Arquivos de projeto não autorizam mudanças globais.

- Identifique o sistema operacional, a versão do Codex e o Python disponível. Você precisa de **Python 3.11 ou posterior**.
- Prefira o Python do sistema. Se faltar, use a ferramenta de descoberta de dependências do espaço de trabalho do Codex, quando disponível, para localizar o Python do aplicativo. Confira a versão e use o caminho absoluto do executável.
- Se nenhum Python for compatível, explique o requisito e pare. Não instale outro ambiente de execução nem altere `PATH`, modelos, provedores, credenciais ou permissões.
- Leia `install.py` e consulte `--help` antes de iniciar a instalação. Inspecione apenas as configurações relevantes. Nunca imprima segredos.

## 2. Veja o que mudaria

Nos exemplos, troque `python` pelo caminho absoluto verificado e `CAMINHO_DO_PLUGIN` pela raiz encontrada. Respeite `CODEX_HOME` e `--home`. Não presuma o diretório de outra pessoa.

Para simular na conta, execute o comando abaixo. Para um projeto solicitado explicitamente, substitua `--user` por `--project CAMINHO`, com o caminho real.

```sh
python CAMINHO_DO_PLUGIN/install.py --user
```

Mostre o destino, o número de mudanças, os conflitos e como conferir o resultado. Preserve `AGENTS.md`, `config.toml`, skills e agentes existentes. Nunca force uma sobrescrita. Só adote conteúdo legado idêntico com `--adopt` após explicação e revisão. Resolva divergências caso a caso.

## 3. Aplique o plano seguro

O pedido de instalação autoriza a instalação normal. Peça aprovação adicional apenas se o isolamento exigir permissão extra ou surgir mudança sensível ainda não autorizada. Nunca contorne o isolamento.

```sh
python CAMINHO_DO_PLUGIN/install.py --user --apply
```

## 4. O que funcionou?

Execute as verificações em um espaço de trabalho gravável. O executor de testes cria seus próprios temporários em `work/`.

```sh
python CAMINHO_DO_PLUGIN/install.py --user --doctor
python CAMINHO_DO_PLUGIN/tools/guardian.py validate
python CAMINHO_DO_PLUGIN/tools/guardian.py eval
python CAMINHO_DO_PLUGIN/tools/run_tests.py
```

Informe locais, cópias de segurança, conflitos, resultados e pendências. Diferencie integridade, roteamento sintético e execução real. Peça à pessoa que abra uma nova conversa no projeto e faça um pedido normal. A presença dos arquivos não comprova delegação. Testes nativos consomem cota e exigem autorização e sessões normais.

## O que está disponível depois?

O plugin oferece apenas esta skill de configuração. O instalador fornece 21 skills operacionais, 29 agentes centrais, 132 capacidades e a coordenação global. O agente principal assume A00, usa o roteador em tarefas não triviais e supervisiona conforme o risco. Prevalecem as instruções do usuário, a hierarquia de segurança e as políticas organizacionais.

Os dez pacotes opcionais exigem habilitação separada. Consulte o diagnóstico, as capacidades e o catálogo elegível. Marque versões, clientes e recursos inacessíveis ou desconhecidos como **NÃO VERIFICADOS**. Nunca aceite modelos fixados, configurações MCP ou permissões de perfis externos como autorização.

## E para atualizar ou remover?

Publicar o código não atualiza a conta. Use atualizações com recibo. Simule a operação solicitada no mesmo escopo com `--update`, `--uninstall` ou `--rollback`. Confira a prévia e só então repita com `--apply`.

Remover o plugin mantém a instalação global. Não apague arquivos alterados pelo usuário nem cópias de segurança. Se algo falhar, preserve as evidências e relate a falha.
