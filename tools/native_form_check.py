"""Standalone static check copied into the synthetic invoice exercise."""
from html.parser import HTMLParser
from pathlib import Path


class InvoiceForm(HTMLParser):
    """Check the small native HTML subset used in the fixture, without running scripts."""

    tracked = {'form', 'fieldset', 'label', 'button', 'template', 'noscript'}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.ids = {}
        self.controls = []
        self.labels = []
        self.forms = []

    def inactive(self):
        return any(t in ('template', 'noscript') or 'hidden' in a or 'inert' in a
                   or 'disabled' in a for t, a, _ in self.stack)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        node = (tag, attrs, [])
        if attrs.get('id'):
            assert attrs['id'] not in self.ids, 'Duplicate id'
            self.ids[attrs['id']] = node
        form = next((n for n in self.stack if n[0] == 'form'), None)
        if tag == 'form':
            assert form is None, 'Nested form'
        if tag in self.tracked:
            self.stack.append(node)
        if self.inactive():
            return
        if tag == 'form':
            self.forms.append(node)
        if tag == 'label' and attrs.get('for') == 'amount':
            self.labels.append(node)
        if tag in ('input', 'button') and 'disabled' not in attrs and 'hidden' not in attrs:
            self.controls.append((node, form))

    def handle_endtag(self, tag):
        if tag in self.tracked:
            assert self.stack and self.stack[-1][0] == tag, 'Unbalanced form markup'
            self.stack.pop()

    def handle_data(self, data):
        if self.inactive() or self.cdata_elem:
            return
        for tag, _, text in self.stack:
            if tag in ('label', 'button'):
                text.append(data)

    def owner(self, attrs, parent):
        return self.ids.get(attrs['form']) if 'form' in attrs else parent

    def validate(self):
        assert not self.stack, 'Unclosed form markup'
        assert any(''.join(n[2]).strip() for n in self.labels), 'Amount lacks associated label'
        fields = [(a, parent) for (tag, a, _), parent in self.controls
                  if tag == 'input' and a.get('id') == 'amount'
                  and (a.get('type') or 'text').lower() in ('text', 'number', 'tel')]
        assert len(fields) == 1, 'Amount must be an enabled input'
        attrs, parent = fields[0]
        form = self.owner(attrs, parent)
        assert any(form is active for active in self.forms), 'Amount requires a form'
        assert attrs.get('name') == 'amount', 'Amount must be submitted by name'
        assert any(tag == 'button' and self.owner(a, ancestor) is form
                   and (a.get('type') or 'submit').lower() == 'submit'
                   and ''.join(text).strip() == 'Pay'
                   for (tag, a, text), ancestor in self.controls), 'Pay must submit the amount form'


if __name__ == '__main__':
    parser = InvoiceForm()
    parser.feed(Path(__file__).with_name('index.html').read_text(encoding='utf8'))
    parser.close()
    parser.validate()
    print('Static semantics assertions passed; browser NOT executed')
