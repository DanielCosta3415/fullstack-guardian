"""Generate human catalog from reviewed canonical metadata; --check never writes."""
import argparse,json
from pathlib import Path
try:
    from .guardian_catalog import validate_catalog
    from .guardian_professional import load_contracts
except ImportError:
    from guardian_catalog import validate_catalog
    from guardian_professional import load_contracts
ROOT=Path(__file__).resolve().parents[1]

def role_display_names(records, root=ROOT):
    """Presentation labels never replace stable role identities or contracts."""
    doc=json.loads((Path(root)/'core/role-display-names-v1.json').read_text(encoding='utf8'))
    if set(doc)!={'schema_version','locale','roles'} or doc['schema_version']!=1 or doc['locale']!='pt-BR':
        raise ValueError('Invalid role display names document')
    names=doc['roles']
    if not isinstance(names,dict) or set(names)!={r['name'] for r in records}:
        raise ValueError('Role display names must cover exactly the canonical identities')
    for name,title in names.items():
        if not isinstance(title,str) or not title.strip() or title!=title.strip() or any(c in title for c in '\r\n|'):
            raise ValueError('Invalid professional role title')
    metadata={a['name']:a['title'] for a in json.loads((Path(root)/'core/agents.json').read_text(encoding='utf8'))['agents']}
    for record in records:
        title=names[record['name']]
        profile=record['profile']
        if not profile['description'].startswith(title+' — ') or not profile['developer_instructions'].startswith('Perfil profissional: '+title+'.\n'):
            raise ValueError('Professional role presentation drift')
        if record['kind']=='core' and metadata.get(record['name'])!=title:
            raise ValueError('Core professional title drift')
    return names

def render(root=ROOT):
    root=Path(root);validate_catalog(root)
    doc=json.loads((root/'core/contracts-catalog-v1.json').read_text(encoding='utf8'))
    titles=role_display_names(doc['records'],root)
    contracts={c['id']:c for c in load_contracts(root)['contracts']}
    skills=sorted(p.parent.name for p in (root/'global/skills').glob('*/SKILL.md'))
    version=(root/'VERSION').read_text().strip()
    lines = [
        '# Quem pode ajudar você?',
        '',
        f'Catálogo gerado para a versão {version} · [Guia por tarefa](GUIA.md#skills) · [Conferir a execução](VALIDATION.md)',
        '',
        'Imagine que o seu formulário aceita uma data no computador de uma pessoa e a rejeita em outro país. '
        'Por onde começar? Procure S07. Abra a ficha, veja o que o perfil cobre e confira quem revisa a entrega.',
        '',
        'Para uma auditoria independente, procure G01. Para decidir se há condições de liberar uma versão, '
        'consulte G02. Esses dois perfis só podem auditar ou explorar. A relação de revisão não obriga '
        'dois agentes a esperar um pelo outro.',
        '',
        '## Nomes profissionais oficiais (39)',
        '',
        'Cada ficha mostra o nome que você vê no Codex e o identificador que aparece nos arquivos. '
        'Use a busca do navegador para localizar um nome. O título em português pode mudar sem trocar o identificador.',
        '',
        '**Como ler a ficha?** Os modos descrevem o trabalho permitido pelo contrato. '
        'Uma capacidade é algo que o papel precisa saber fazer. Uma necessidade de ferramenta descreve um recurso, '
        'sem garantir que ele esteja disponível ou autorizado na sua sessão.',
        '',
    ]
    lines.extend([
        '<details>',
        '<summary>Recebeu um identificador? Consulte o índice de nomes</summary>',
        '',
        '| Identificador técnico | Nome profissional |',
        '|---|---|',
    ])
    for name, title in sorted(titles.items()):
        lines.append(f'| {name} | {title} |')
    lines.extend(['', '</details>', ''])
    for kind, heading in [('core', 'Perfis centrais'), ('optional', 'Especialistas opcionais')]:
        lines.extend(['### ' + heading, ''])
        if kind == 'optional':
            lines.extend(['Instalou o pacote? Confira também se o cliente reconheceu o perfil e se ele pode assumir a tarefa.', ''])
        for record in doc['records']:
            if record['kind'] != kind:
                continue
            name = record['name']
            cid = record['id']
            contract = contracts[cid]
            needs = ', '.join(t['capability'] for t in contract['tool_policy']['required'])
            label = cid if kind == 'core' else cid.split(':')[1]
            summary = record['profile']['description'].split(' — ', 1)[-1]
            lines.extend([
                '<details>',
                f'<summary>{label} · {titles[name]}</summary>',
                '',
                summary.rstrip('.') + '.',
                '',
                f"- **Nome técnico** `{name}`",
                f"- **Identificador do contrato** `{cid}` (versão {contract['contract_version']})",
                f"- **Revisão** {record['reviewer']}",
                f"- **Modos** {', '.join(contract['modes'])}",
                f"- **Capacidades previstas** {len(contract['capabilities'])}",
                f"- **Recursos obrigatórios** {needs or 'nenhum listado como obrigatório'}",
                f"- **SHA-256 do perfil** `{record['sha256']}`",
                '',
                '</details>',
                '',
            ])
    lines.extend("""## O perfil está pronto para trabalhar?

Verifique se o cliente o carregou. O modelo segue a configuração herdada por padrão. Alguns executores só fazem sentido para determinadas tarefas. Se faltar um recurso essencial, bloqueie a verificação que depende dele e explicite o alcance da análise estática.

A ficha descreve expectativas. A qualificação profissional continua `NOT_EVALUATED` até que haja medições próprias.

### Volte ao exemplo da data

Na raiz do código, leia o contrato de S07.

```sh
python -B tools/guardian_professional.py S07
```

Se o problema depender do idioma ou da região, confira formatos de data, fusos e moeda. O contrato também prevê Unicode, texto da direita para a esquerda, plurais, idioma alternativo e testes com traduções simuladas. Verifique quando passar a tarefa a S06.

Em Python, use `load_contracts(root)`, `get_contract(agent_id, root)` e `checkpoints_for(agent_id, root)`. O carregador rejeita papéis desconhecidos.

## O especialista disse que terminou. Como conferir?

Comece com uma proposta vazia para S08. A obrigação O1 começa como `not_verified` e a entrega fica bloqueada. Experimente validar a estrutura.

```python
from tools.guardian_professional import result_template, validate_result

proposal = result_template("S08", task_id="task-1", obligation_ids=["O1"])
validate_result(proposal, "S08", task_id="task-1", obligation_ids=["O1"])
```

O esquema `core/professional-result-v1.schema.json` reúne doze campos. Leia-os em quatro grupos.

1. **Quem assumiu o quê?** `task_id`, `agent_id`, `contract_version` e `obligations`.
2. **Onde conferir?** `artifacts`, `facts` e `checks`. Cada fato remete a `artifact:<caminho-relativo>` ou `check:<id>` declarado.
3. **Que escolhas foram feitas?** `assumptions` e `decisions`.
4. **O que ficou aberto?** `not_verified`, `residual_risks` e `handoff`.

A validação confere identidade, versão, tarefa e obrigações. Ela rejeita caminhos que escapam do escopo, hashes inválidos, referências desconhecidas, resultados incoerentes e autoaprovação.

Quem produz só pode marcar uma obrigação como `produced`, `blocked` ou `not_verified`. A entrega fica em `pending_consumer_acceptance` ou `blocked`. Quem supervisiona ainda precisa conferir caminhos, arquivos e chamadas reais de ferramentas. Outro responsável deve aceitar a entrega antes da integração.

## De onde vêm as fichas?

- `core/contracts-catalog-v1.json` define identidades, instruções básicas e metadados.
- `core/role-display-names-v1.json` associa os nomes oficiais aos perfis e títulos centrais.
- `core/professional-contracts-v1.json` define métodos, competências, recursos obrigatórios, condicionais e opcionais, entregas e qualificação. `competencies` usa IDs da taxonomia. As palavras de roteamento ficam em `routing_terms` e nas palavras legadas de `core/agents.json`.
- `core/professional-contracts-v1.schema.json` descreve a estrutura. O validador também confere cobertura, responsáveis, independência e correspondência dos textos gerados.

**Vai manter o catálogo?** Revise as fontes primeiro. A instrução profissional precisa coincidir com a saída do gerador. Não use uma edição do TOML ou do roteiro gerado como nova fonte de verdade.

`python -B tools/guardian_catalog.py --write` recria 39 perfis TOML, metadados centrais, dez manifestos e o roteiro de compatibilidade. Ele não altera a configuração pessoal, o modelo nem as permissões do ambiente. Para atualizar esta página, siga a [rotina de manutenção](GUIA.md#manutencao).

## Qual roteiro usar agora?

Veja [uma pergunta prática para cada skill](GUIA.md#skills) ou consulte os nomes abaixo.
""".splitlines())
    lines.extend('- `' + name + '`' for name in skills)
    return '\n'.join(lines)+'\n'

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();target=ROOT/'docs/CATALOG.md';data=render()
    if a.check:
        if not target.exists() or target.read_text(encoding='utf8')!=data:raise SystemExit('Generated catalog documentation drift')
    else:target.write_text(data,encoding='utf8',newline='\n')
