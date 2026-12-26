# O servidor respondeu. A mudança ficou gravada?

[Guia de leitura](GUIA.md) · [Testes](TESTING.md) · [Limites da avaliação](EVALUATION-SAFETY.md)

Imagine que a conexão cai um instante depois de o banco confirmar um débito. Você recebe um aviso de tempo esgotado. **Repetir a operação é seguro?** A resposta depende do que ficou salvo e de como o sistema reconhece a mesma tentativa.

Para observar esse tipo de problema sem tocar em produção, use os testes locais de serviço. Cada caso inclui uma implementação de referência e outra com um defeito proposital, chamada de **mutante**. O teste precisa distinguir as duas pelo motivo previsto.

## Quero só conhecer os casos

Na raiz do código, consulte o plano. Este comando descreve os oito cenários.

```sh
python -B -X utf8 tools/guardian_service_checks.py
```

Os cenários usam dados e programas de teste fixos, chamados *fixtures*. O executor não recebe URLs externas, comandos arbitrários, código de candidatos, respostas de agentes ou dependências de produção.

## Quero testar e guardar o resultado

Escolha um caminho **novo, fora da pasta do repositório**. Troque o caminho de exemplo abaixo antes de executar. O programa recusa arquivos existentes e caminhos que atravessam links simbólicos ou pontos de redirecionamento do Windows.

```powershell
python -B -X utf8 tools/guardian_service_checks.py --run --out C:/workspace/guardian-service-evidence-new
```

Para testar o próprio verificador, rode separadamente a suíte do módulo.

```sh
python -B -m unittest tests.test_service_checks -v
```

## O que observar em cada cenário?

### Se dois processos tentarem gravar ao mesmo tempo

- **`transaction` · S08-P1.** Acompanhe o débito e a mensagem pendente de envio (*outbox*) no SQLite em disco. Compare entrada inválida, cancelamento antes da confirmação e espera esgotada depois dela. Reabra o banco. O mutante deixa gravada uma operação cancelada.
- **`fencing` · S10-P1.** Um trabalhador atrasado volta depois que outro assumiu a operação. O armazenamento compara a geração atual antes de aceitar a escrita (CAS). Confira se repetir a operação preserva o efeito após reabrir o banco. O mutante ignora a geração.
- **`migration` · S11-P1.** Duas conexões disputam o banco. Procure `SQLITE_BUSY`. Uma alteração de estrutura (DDL) para no meio. Confira a reversão, a nova tentativa, a correção posterior e os valores por chave. O mutante confirma a estrutura incompleta.

### Se o sistema do outro lado mudar

- **`wire` · S09-P1.** Compare os bytes de um POST HTTP com os de uma repetição idêntica e de um reenvio alterado. O teste confere o código de autenticação HMAC sobre os bytes recebidos. O mutante reorganiza o JSON antes da conferência.
- **`consumer` · S09-P1.** O servidor muda o tipo de um campo e acrescenta uma opção à lista de valores. O cliente antigo estrito rejeita a novidade. O tolerante preserva o valor desconhecido. O mutante aceita um booleano onde deveria exigir um inteiro.

### Se o acesso ou o destino mudar

- **`resource_auth` · RB-S13-2.** Compare o que o dono e um cliente de outra organização conseguem ver antes e depois da proteção. O mutante deixa de conferir o acesso ao recurso específico.
- **`destinations` · RB-S13-1.** Observe um destino permitido, outro proibido, um redirecionamento e uma mudança simulada de endereço. O mutante só confere o primeiro destino e resolve o endereço de novo antes da conexão.
- **`token_rotation` · RB-S14-1.** O teste usa tokens JWT com HS256. Compare o identificador de chave (`kid`) atual, um desconhecido e um novo após a atualização local permitida. Confira também algoritmo e assinatura inválidos. O mutante ignora a lista de algoritmos aceitos.

## Meu teste rejeitou o mutante. Isso basta?

**Por que ele falhou?** Se o defeito esperado era uma gravação indevida, mas faltou importar um módulo, você não observou o defeito. Erros inesperados, inclusive de importação e de tempo, ficam como `ERROR` ou `FAILED`.

No recibo, procure a observação de cada variante, a diferença exata que identifica o defeito e a duração. Compare as versões do Python, SQLite e sistema operacional, os argumentos da linha de comando quando usada e os hashes do executor e do cenário. O registro inclui seis bancos preservados e dois recibos de tempo de bloqueio e `SQLITE_BUSY`.

### E se aparecer HTTP NOT VERIFIED?

O ensaio usa servidores temporários na própria máquina, em `127.0.0.1`, com portas escolhidas pelo sistema. O acesso HTTP é direto, sem proxy nem DNS externo. O programa encerra conexões e tarefas paralelas e limpa as pastas temporárias antes de emitir o relatório.

Se o ambiente impedir conexões locais, três testes dependentes de rede registram `HTTP NOT VERIFIED` e são pulados. Os de SQLite e criptografia continuam. Com `--run`, o bloqueio aparece como `ERROR` e o processo retorna código 1. O ensaio completo precisa de conexão local autorizada. Isso não exige abrir acesso a destinos externos.

## Limites obrigatórios

**O que você pode concluir?** Esses casos medem o comportamento das implementações de teste. Cada um cobre parte do item de auditoria indicado. Nenhum mede o desempenho dos 39 agentes.

- **Banco e concorrência.** Três linhas permitem comparar dados. Não medem capacidade. O SQLite não representa PostgreSQL, SQL Server, filas ou armazenamento distribuído. A pausa programada do trabalhador testa uma ordem específica, sem cobrir todas as sequências ou quedas da máquina.
- **Rede.** A proteção contra requisições indevidas do servidor (SSRF) usa conexões reais locais e um resolvedor controlado. Trocas de DNS do sistema, NAT, IPv6, proxies, redes externas e isolamento de rede precisam de verificações próprias.
- **Identidade.** O teste fornece a organização no cabeçalho. Ele não autentica o usuário. O HMAC é real, mas a descoberta OIDC, as chaves públicas JWKS/RS256, a disponibilidade do emissor e a confiança no fornecedor ficam fora do ensaio.

A avaliação por especialista, o teste com casos privados, a comparação de desempenho e a autorização para publicar exigem evidências separadas.
