"""Turn the HTML flavour of the macOS clipboard (text copied from Copilot's rendered Markdown preview) back into Markdown.
usage: python3 -I clip_html_to_md.py > out.md"""
import re, subprocess, sys
from html.parser import HTMLParser

raw = subprocess.run(['osascript', '-e', 'the clipboard as «class HTML»'], capture_output=True, text=True).stdout.strip()
m = re.search(r'«data HTML([0-9A-Fa-f]*)»', raw)
if not m:
    sys.exit('no HTML on the clipboard')
html = bytes.fromhex(m.group(1)).decode('utf-8', 'replace')


class MD(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.lists, self.pre, self.href = [], '', [], False, None

    def flush(self, prefix=''):
        t = self.buf if self.pre else re.sub(r'[ \t\r\n]+', ' ', self.buf).strip()
        if t:
            self.out.append(prefix + t)
        self.buf = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'tr'):
            self.flush(self.cur_prefix())
        if tag in ('ul', 'ol'):
            self.flush(self.cur_prefix())
            self.lists.append([tag, 0])
        elif tag == 'li':
            self.flush(self.cur_prefix())
            if self.lists:
                self.lists[-1][1] += 1
        elif tag in ('em', 'i'):
            self.buf += '*'
        elif tag in ('strong', 'b'):
            self.buf += '**'
        elif tag == 'br':
            self.buf += '\n' if self.pre else '  \n'
        elif tag == 'hr':
            self.flush(); self.out.append('---')
        elif tag == 'pre':
            self.flush(); self.pre = True; self.out.append('```')
        elif tag == 'code' and not self.pre:
            self.buf += '`'
        elif tag == 'a':
            self.href = a.get('href')
            self.buf += '['
        elif tag in ('td', 'th'):
            self.buf += '| '
        self.tag = tag

    def cur_prefix(self):
        return getattr(self, '_prefix', '')

    def handle_endtag(self, tag):
        if re.fullmatch(r'h[1-6]', tag):
            self.flush('#' * int(tag[1]) + ' '); self.out.append('')
        elif tag in ('p', 'blockquote'):
            self.flush(self.cur_prefix()); self.out.append('')
        elif tag == 'li':
            depth = len(self.lists) - 1
            kind, n = self.lists[-1] if self.lists else ('ul', 1)
            self.flush('  ' * depth + (f'{n}. ' if kind == 'ol' else '- '))
        elif tag in ('ul', 'ol'):
            self.flush()
            if self.lists:
                self.lists.pop()
            if not self.lists:
                self.out.append('')
        elif tag in ('em', 'i'):
            self.buf += '*'
        elif tag in ('strong', 'b'):
            self.buf += '**'
        elif tag == 'pre':
            self.flush(); self.pre = False; self.out.append('```'); self.out.append('')
        elif tag == 'code' and not self.pre:
            self.buf += '`'
        elif tag == 'a':
            self.buf += f']({self.href})' if self.href and not self.href.startswith('mailto:') else ']'
            self.href = None
        elif tag == 'tr':
            self.flush('', ) if not self.buf.strip() else self.flush()
        elif tag in ('td', 'th'):
            self.buf += ' '

    def handle_data(self, data):
        self.buf += data


p = MD()
p.feed(html)
p.flush()
text = '\n'.join(p.out)
text = re.sub(r'\[([^\]]*)\](?!\()', r'\1', text)          # links without a kept URL become plain text
text = re.sub(r'\*\*\s*\*\*|(?<!\*)\*\s*\*(?!\*)', '', text)  # empty emphasis
text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
sys.stdout.write(text)
