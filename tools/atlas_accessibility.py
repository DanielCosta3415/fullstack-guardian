"""Add a self-contained reading path to reviewed Archify exports.

Run from a source checkout, then inspect both HTML files before updating
docs/atlas/sources.json. No network, model calls or changes to source citations.
"""
import argparse
from html import escape
import json
from pathlib import Path


ATLAS = Path(__file__).resolve().parents[1] / 'docs' / 'atlas'
# The order is pedagogical. Only the directed links represent transitions.
GUIDES = {
    'instalacao': (
        'Posso testar sem alterar meus arquivos?',
        'Sim. Siga a seta “Sem --apply” até Simulação. A outra saída do '
        'Instalador mostra o que acontece se você decidir aplicar as mudanças.',
        {
            'cli': 'Quer usar o Guardian em todos os seus projetos? Escolha '
                   '<code>--user</code>. Para um único projeto, use '
                   '<code>--project</code> com o caminho dele. Escolha só uma opção.',
            'plan': 'O destino define onde o Guardian procura os arquivos e o '
                    'recibo, que é o registro do que ele instalou. Para gravar, '
                    'ele precisa impedir alterações simultâneas.',
            'preview': 'Experimente <code>python install.py --user</code> na pasta '
                       'do instalador para simular a instalação no seu perfil. Confira a operação e quantos arquivos mudariam. '
                       'Se o resultado surpreender, pare aqui e revise o destino.',
            'backup': 'Ao aplicar, o Guardian guarda os originais e o recibo '
                      'anterior, se houver. Trate essa cópia como privada. '
                      'Ela pode conter configurações pessoais.',
            'files': 'A gravação deu certo? O arquivo <code>guardian-install.json</code> '
                     'registra a instalação. Guarde esse recibo para as próximas verificações.',
            'restore': 'Se a gravação falhar, o instalador tenta recuperar os arquivos '
                       'e o recibo anterior. Confira a mensagem de erro e preserve a '
                       'cópia de segurança antes de tentar de novo.',
            'check': 'Já instalou? Use <code>--doctor</code> no mesmo destino. '
                     'Ele precisa do recibo para detectar diferenças nos arquivos. '
                     'Para saber se um agente realmente rodou, confira a execução dele.',
        },
        'A simulação terminou. Os agentes já estão instalados?',
        'Ainda falta aplicar a instalação. Depois, abra uma sessão compatível e '
        'confira quais perfis aparecem. Testar cada perfil é outra etapa.',
    ),
    'roteamento': (
        'Quem vai revisar meu pedido?',
        'Imagine que você quer mudar uma API usada por dois aplicativos. '
        'Siga o Pedido até a Resposta local e veja onde entram as revisões.',
        {
            'request': 'Diga o que quer mudar e quem depende da API. Você pode '
                       'escrever o pedido no terminal ou indicar um arquivo. '
                       'Nos dois casos, deixe senhas e tokens de acesso de fora.',
            'route': 'O roteador interpreta a tarefa, estima o risco e explica '
                     'por que sugere cada perfil. Se faltar um consumidor da API, '
                     'complete o pedido antes de confiar na proposta.',
            'policy': 'Quem confere o trabalho? Em risco alto ou crítico, procure '
                      'a auditoria independente (G01). Para liberar uma versão, '
                      'procure a revisão de prontidão (G02).',
            'stop': 'Se a tabela de regras dispensar uma revisão obrigatória, '
                    'o roteador para. Confira a política da versão em uso antes '
                    'de repetir o pedido.',
            'waves': 'Leia cada grupo como uma etapa. Primeiro vem o trabalho, '
                     'depois a revisão. O tamanho do grupo não informa quantos '
                     'agentes o seu Codex consegue executar ao mesmo tempo.',
            'plan': 'Confira o risco, os perfis sugeridos e os que ficaram de fora. '
                    'Se a resposta pedir mais contexto, esclareça a dúvida. '
                    'A proposta mantém <code>deployment_authorized</code> em <code>false</code>.',
        },
        'O roteador sugeriu G02. A versão já pode ir para produção?',
        'Ainda não. Você recebeu uma proposta de revisão. Confira as evidências, '
        'o parecer e a autorização para publicar separadamente.',
    ),
}

STYLE = """
<style>
  .gs-read, .gs-skip {
    --gs-text: #172d40;
    --gs-accent: #005c59;
    --gs-border: #a7c7c3;
    --gs-bg: #eef8f6;
    --gs-sheet: #fff;
    --gs-focus: #8035b1;
    color: var(--gs-text);
    font: 1rem/1.55 system-ui, sans-serif;
    overflow-wrap: anywhere;
    scroll-margin-top: 8rem;
  }
  html[data-theme="dark"] :is(.gs-read, .gs-skip) {
    --gs-text: #e4efef;
    --gs-accent: #89e4d6;
    --gs-border: #436869;
    --gs-bg: #112b30;
    --gs-sheet: #13212d;
    --gs-focus: #ffbf57;
  }
  .gs-skip {
    position: fixed;
    top: 1rem;
    left: 1rem;
    padding: .75rem;
    background: var(--gs-sheet);
    z-index: 99999;
    transform: translateY(-200%);
  }
  .gs-skip:focus { transform: none; }
  .gs-read {
    margin: 0 0 1.25rem;
    border: 1px solid var(--gs-border);
    border-radius: .85rem;
    background: var(--gs-bg);
  }
  .gs-read summary {
    scroll-margin-top: 8rem;
    padding: .85rem 1rem;
    cursor: pointer;
    font-weight: 700;
    color: var(--gs-accent);
  }
  .gs-read summary::marker { color: var(--gs-accent); }
  .gs-read :is(p, h3, h2, ol, li) { margin: 0; padding: 0; font: inherit; }
  .gs-read :is(h2, h3) { font-weight: 700; }
  .gs-read h2 { font-size: 1.25rem; }
  .gs-read :is(p, h2) { max-width: 68ch; }
  .gs-read .gs-inner { padding: 0 1rem 1rem; }
  .gs-read .gs-hint {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: .25rem 2rem;
    margin-top: .5rem;
  }
  .gs-read .gs-hint p { font-size: .925rem; }
  .gs-read .gs-hint a { font-weight: 650; }
  .gs-read ol {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(19rem, 100%), 1fr));
    gap: .8rem;
    margin: 1rem 0;
    list-style: none;
  }
  .gs-read li {
    display: flex;
    flex-direction: column;
    gap: .6rem;
    scroll-margin-top: 8rem;
    padding: 1rem;
    background: var(--gs-sheet);
    border: 1px solid var(--gs-border);
    border-radius: .65rem;
  }
  .gs-read .gs-ref { font-size: .875rem; margin-top: auto; }
  .gs-read code { font: .95em/1.4 monospace; }
  .gs-read a {
    display: block;
    color: var(--gs-accent);
    text-decoration: underline;
    text-underline-offset: .2em;
    padding: .5rem 0;
    min-height: 2.75rem;
  }
  .gs-read a:hover { text-decoration-thickness: .16em; }
  .gs-read .gs-test { border-top: 1px solid var(--gs-border); }
  .gs-read .gs-test summary { padding-inline: 0; }
  .gs-read :focus-visible, .gs-read li:target, .gs-skip:focus {
    outline: 3px solid var(--gs-focus);
    outline-offset: 2px;
  }
  .gs-read summary:focus-visible { outline-offset: -4px; }
  html:is([data-embed="true"], [data-present="true"]) :is(.gs-read, .gs-skip) {
    display: none;
  }
</style>
"""


def render(name, model):
    title, intro, copy, question, answer = GUIDES[name]
    nodes = {item['id']: item for item in model['components']}
    if nodes.keys() != copy.keys():
        raise ValueError(f'Review the reading path for {name}')
    cards = []
    for key, text in copy.items():
        node = nodes[key]
        sources = []
        for ref in node['sources']:
            span = str(ref['line'])
            if ref.get('end_line', ref['line']) != ref['line']:
                span += '–' + str(ref['end_line'])
            sources.append(f"{escape(ref['path'])} · L{span}")
        links = []
        for edge in model['connections']:
            if edge['from'] == key:
                target = edge['to']
                links.append(f'<a href="#gs-{target}">{escape(edge["label"])} '
                             f'→ {escape(nodes[target]["label"])}</a>')
        cards.append(f'<li id="gs-{key}" tabindex="-1">'
                     f'<h3>{escape(node["label"])}</h3><p>{text}</p>'
                     f'<p class="gs-ref">{", ".join(sources)}</p>'
                     f'{"".join(links)}</li>')
    return f"""
<details class="gs-read no-print" open>
  <summary id="gs-start">Leia o mapa em texto · {len(cards)} partes</summary>
  <div class="gs-inner">
    <h2>{title}</h2>
    <p>{intro}</p>
    <div class="gs-hint">
      <p>Siga os links com seta. A letra L indica as linhas do código.</p>
      <a href="#node-{next(iter(copy))}">Ir ao desenho</a>
    </div>
    <ol role="list">{''.join(cards)}</ol>
    <details class="gs-test">
      <summary>{question} Veja a resposta.</summary>
      <p>{answer}</p>
    </details>
    <a href="#gs-start">Voltar ao início da leitura</a>
  </div>
</details>
<script>
  (() => {{
    const guide = document.querySelector('.gs-read');
    if (matchMedia('(min-width: 721px)').matches && !location.hash.startsWith('#gs-')) {{
      guide.open = false;
    }}
    document.querySelector('.gs-skip').addEventListener('click', () => guide.open = true);
    guide.addEventListener('keydown', e => e.stopPropagation());
  }})();
</script>
"""


def insert(page, anchor, key, block):
    start = f'<!-- Guardian {key} -->'
    end = f'<!-- /Guardian {key} -->'
    if start in page:
        before, rest = page.split(start)
        _, after = rest.split(end)
    else:
        if page.count(anchor) != 1:
            raise ValueError(f'Check Archify output for {anchor}')
        before, rest = page.split(anchor)
        after = anchor + rest
    return before + start + block + end + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for name in GUIDES:
        path = ATLAS / f'{name}.html'
        model = json.loads(path.with_suffix('.json').read_text(encoding='utf8'))
        original = path.read_bytes().decode('utf8')
        for node in model['components']:
            if original.count(f'<g id="node-{node["id"]}"') != 1:
                raise ValueError(f'Review Archify node targets in {path.name}')
        page = insert(original, '</head>', 'styles', STYLE)
        page = insert(page, '<!-- Main Diagram -->', 'reader', render(name, model))
        skip = '<a class="gs-skip no-print" href="#gs-start">Ir para a leitura em texto</a>'
        page = insert(page, '<div class="toolbar"', 'skip', skip)
        if page != original:
            if args.check:
                raise SystemExit(f'Update the reading layer in {path.name}')
            path.write_text(page, encoding='utf8', newline='\n')


if __name__ == '__main__':
    main()
