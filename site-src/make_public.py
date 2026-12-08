"""Make the copy of the site that goes on a public address: ai-pilot-public/.

The local site (ai-pilot-atlas/) is not touched. The public copy differs from it in four ways:
  1. the work login in file paths inside result files becomes "tester"
  2. one sentence in one Copilot answer (task P3) that cites an internal work document is replaced by a note
  3. files that no page links to are left out
  4. every page asks search engines not to list it, and robots.txt says the same
The copy is built in a side folder and checked before it replaces the old one, so a copy that fails a check
is never left in place.

  python3 site-src/make_public.py            run it again after every site rebuild, then deploy
"""
import html, io, os, re, shutil, sys, urllib.parse, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, DST = os.path.join(ROOT, 'ai-pilot-atlas'), os.path.join(ROOT, 'ai-pilot-public')
TMP = DST + '.building'
HOME = os.path.expanduser('~')
LOGIN = os.path.basename(HOME)
TEXT = ('.html', '.md', '.txt', '.csv', '.json', '.py', '.js', '.css', '.svg', '.ics', '.sql', '.yaml', '.yml', '.toml', '.cfg', '.ini', '.sh', '.xml')
INTERNAL = re.compile(r'<p>Local allergy-process note:[^<]*</p>')
INTERNAL_NOTE = '<p>[One sentence is left out here: it cited an internal CCHMC document.]</p>'
ROBOTS = '<meta name="robots" content="noindex, nofollow">'


def links(page_text):
    out = set()
    for m in re.finditer(r'(?:href|src|data-src|data-file|poster)="([^"#?]+)', page_text):
        u = html.unescape(m.group(1))
        if not u.startswith(('http', 'mailto:', 'data:', '//')):
            out.add(os.path.normpath(urllib.parse.unquote(u)))
    return out


def blobs(path):
    """The file's bytes, and for Office files and zips the bytes of each member (they are compressed)."""
    data = open(path, 'rb').read()
    yield '', data
    if path.lower().endswith(('.docx', '.pptx', '.xlsx', '.zip')):
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            for n in z.namelist():
                yield n, z.read(n)
        except zipfile.BadZipFile:
            pass


def main():
    pages = sorted(f for f in os.listdir(SRC) if f.endswith('.html') and not f.startswith('_'))
    linked = set(pages)
    for p in pages:
        linked |= links(open(os.path.join(SRC, p), encoding='utf-8').read())
    css = open(os.path.join(SRC, 'assets', 'site.css'), encoding='utf-8').read()
    linked.add(os.path.normpath('assets/site.css'))
    for m in re.finditer(r'url\(([^)]+)\)', css):
        linked.add(os.path.normpath(os.path.join('assets', m.group(1).strip('\'"'))))

    shutil.rmtree(TMP, ignore_errors=True)
    left_out, n_files, n_login, n_internal, internal_found = [], 0, 0, 0, []
    for base, dirs, files in os.walk(SRC):
        for f in files:
            src = os.path.join(base, f)
            rel = os.path.normpath(os.path.relpath(src, SRC))
            if f.startswith('.') or rel not in linked:
                left_out.append(rel)
                continue
            dst = os.path.join(TMP, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if f.lower().endswith(TEXT):
                s = open(src, encoding='utf-8', errors='surrogateescape').read()
                n_login += s.count(LOGIN)
                s = s.replace(HOME, '/Users/tester').replace(LOGIN, 'tester')
                if rel in pages:              # the site's own pages; web pages the AIs made as answers are left as they are
                    internal_found += INTERNAL.findall(s)
                    s, k = INTERNAL.subn(INTERNAL_NOTE, s)
                    n_internal += k
                    assert s.count('<meta charset="utf-8">') == 1, rel
                    s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + ROBOTS)
                open(dst, 'w', encoding='utf-8', errors='surrogateescape').write(s)
                shutil.copystat(src, dst)     # keep the file's date, so a deploy only sends files that really changed
            else:
                shutil.copy2(src, dst)
            n_files += 1
    open(os.path.join(TMP, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')

    # ---- checks on the finished copy
    bad = []
    marks = [(LOGIN.encode(), 'work login'), (b'cchmc.org', 'work mail or web address'),
             (b'127.0.0.1', 'local address'), (b'localhost', 'local address'), (b'192.168.', 'home network address'), (b'awsapps.com', 'work sign-in portal'),
             (b'sharepoint.com', 'work SharePoint address')]
    marks += [(x.split(':', 1)[1].strip()[:40].encode(), 'internal document sentence') for x in internal_found]   # taken from the source page, so this script never names it
    secret = re.compile(rb'(?i)(api[_-]?key|secret|token|password|bearer)\s*[:=]\s*["\']?[A-Za-z0-9_\-]{16,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}')
    size = 0
    for base, dirs, files in os.walk(TMP):
        for f in files:
            p = os.path.join(base, f)
            size += os.path.getsize(p)
            for member, data in blobs(p):
                for needle, what in marks:
                    if needle in data:
                        bad.append(f'{what}: {os.path.relpath(p, TMP)} {member}')
                if secret.search(data):
                    bad.append(f'looks like a secret: {os.path.relpath(p, TMP)} {member}')
    out_pages = sorted(f for f in os.listdir(TMP) if f.endswith('.html'))
    if out_pages != pages:
        bad.append(f'page list differs: {set(pages) ^ set(out_pages)}')
    n_links = 0
    for p in out_pages:
        s = open(os.path.join(TMP, p), encoding='utf-8').read()
        if ROBOTS not in s:
            bad.append(f'no search-engine note: {p}')
        for u in links(s):
            n_links += 1
            if not os.path.exists(os.path.join(TMP, u)):
                bad.append(f'broken link: {p} -> {u}')
    if bad:
        print('NOT REPLACED, the copy failed its checks:')
        for b in bad[:40]:
            print('  ', b)
        shutil.rmtree(TMP, ignore_errors=True)
        sys.exit(1)
    shutil.rmtree(DST, ignore_errors=True)
    os.rename(TMP, DST)
    print(f'{DST}\n  {len(pages)} pages, {n_files} files, {size / 1e6:.0f} MB, {n_links} local links all present')
    print(f'  work login replaced {n_login} times; internal-document sentence replaced {n_internal} time(s)')
    print(f'  left out ({len(left_out)}): ' + ', '.join(sorted(left_out)))


if __name__ == '__main__':
    main()
