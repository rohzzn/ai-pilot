"""Prepare the Phase 2 responses for the site.

For every setup and test it copies the files the tool saved into ai-pilot-atlas/results/p2/<setup>/<test>/, makes a
first-page picture of each PDF, Word file and deck (Word files and decks are also converted to PDF so they open in the
browser), zips the files each test was given, and writes site-src/data/p2_responses.json for build.py.
Finished work is skipped, so it is cheap to run again.

  ~/2026/phase2-env/bin/python site-src/prep_responses.py
"""
import filecmp, json, os, re, shutil, subprocess, tempfile, zipfile
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P2 = os.path.join(ROOT, 'phase2')
RUNS, PROMPTS, KITS = (os.path.join(P2, x) for x in ('runs', 'prompts', 'kits'))
SITE = os.path.join(ROOT, 'ai-pilot-atlas')
OUT = os.path.join(SITE, 'results', 'p2')
FILES = os.path.join(SITE, 'files', 'p2')
HOME = os.path.expanduser('~')
CLIS = ['claude', 'claude_opus', 'codex', 'agy', 'kiro', 'copilot_fable', 'copilot_astra']
TESTS = [f'T{i:02d}' for i in range(1, 11)]
SKIP_DIRS = {'__pycache__', '.pytest_cache', 'node_modules', '.git', '.venv'}
KIND = {'png': 'image', 'jpg': 'image', 'jpeg': 'image', 'gif': 'image', 'webp': 'image', 'svg': 'image', 'pdf': 'pdf',
        'docx': 'doc', 'pptx': 'deck', 'xlsx': 'sheet', 'md': 'text', 'txt': 'text', 'csv': 'table', 'tsv': 'table'}
CODE = {'py', 'js', 'ts', 'json', 'yaml', 'yml', 'sql', 'sh', 'toml', 'cfg', 'ini', 'html', 'css'}


def kind_of(name):
    ext = name.rsplit('.', 1)[-1].lower() if '.' in name else ''
    return KIND.get(ext) or ('code' if ext in CODE else 'other')


def scrub(text, cli, t):
    """Take this computer's folder paths out of a saved answer: links into the test folder become bare file names."""
    if not text:
        return ''
    work = f'{HOME}/2026/phase2-runs/{cli}/{t}/'
    text = text.replace('file://' + work, '').replace(work, '')
    text = text.replace('file://' + HOME, '~').replace(HOME, '~')
    if cli.startswith('copilot'):  # markup that Copilot's Copy button leaves in the text: source chips and fold-out tags
        text = re.sub(r'[ \t]*\[\d+\]\(coworker-citation://\d+\)', '', text)
        text = re.sub(r'(?m)^[ \t]*</?details>[ \t]*\n?', '', text)
        text = re.sub(r'<summary>(.*?)</summary>', lambda m: '**' + re.sub(r'</?strong>', '', m.group(1)).strip() + '**', text)
    return re.sub(r'/Users/[A-Za-z0-9._-]+', '~', text)


def newer(dst, src):
    return os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src)


def to_pdf(src, dst):
    """Word file or deck -> PDF with LibreOffice, in its own profile so it never collides with an open LibreOffice."""
    tmp = tempfile.mkdtemp(prefix='lo_')
    try:
        subprocess.run(['soffice', f'-env:UserInstallation=file://{tmp}/prof', '--headless', '--convert-to', 'pdf', '--outdir', tmp, src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        made = os.path.join(tmp, os.path.splitext(os.path.basename(src))[0] + '.pdf')
        if not os.path.exists(made):
            return False
        shutil.move(made, dst)
        return True
    except Exception as e:
        print('   could not convert', os.path.basename(src), '-', type(e).__name__)
        return False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def first_page(pdf, jpg, width=720):
    """Save page 1 of a PDF as a JPEG; return the number of pages."""
    doc = pymupdf.open(pdf)
    pg = doc[0]
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(width / pg.rect.width, width / pg.rect.width), alpha=False)
    Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(jpg, 'JPEG', quality=84, optimize=True)
    return len(doc)


def walk(d):
    for base, dirs, files in os.walk(d):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in sorted(files):
            if f.endswith(('.pyc', '.DS_Store')):
                continue
            yield os.path.relpath(os.path.join(base, f), d)


def prep_run(cli, t):
    src_dir = os.path.join(RUNS, cli, t, 'artifacts')
    meta = json.load(open(os.path.join(RUNS, cli, t, 'meta.json')))
    dst_dir = os.path.join(OUT, cli, t)
    view = os.path.join(dst_dir, '_view')
    os.makedirs(view, exist_ok=True)
    files = []
    for rel in (walk(src_dir) if os.path.isdir(src_dir) else []):
        src = os.path.join(src_dir, rel)
        dst = os.path.join(dst_dir, rel)
        if not newer(dst, src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
        nested = '/' in rel
        f = {'name': rel, 'bytes': os.path.getsize(src), 'kind': kind_of(rel), 'url': f'results/p2/{cli}/{t}/{rel}',
             'main': (not nested) or t == 'T09', 'thumb': None, 'view': None, 'pages': None}
        if t == 'T09':  # a code test: say which files of the app the tool changed or added
            kit = os.path.join(KITS, t, rel)
            f['change'] = 'added' if not os.path.exists(kit) else 'same' if filecmp.cmp(kit, src, shallow=False) else 'edited'
        if f['main'] and f['kind'] in ('pdf', 'doc', 'deck'):
            safe = rel.replace('/', '__')
            jpg = os.path.join(view, safe + '.jpg')
            pdf = src
            if f['kind'] != 'pdf':
                pdf = os.path.join(view, safe + '.pdf')
                if not newer(pdf, src) and not to_pdf(src, pdf):
                    pdf = None
                if pdf:
                    f['view'] = f'results/p2/{cli}/{t}/_view/{safe}.pdf'
            if pdf:
                try:
                    if newer(jpg, src):
                        f['pages'] = len(pymupdf.open(pdf))
                    else:
                        f['pages'] = first_page(pdf, jpg)
                    f['thumb'] = f'results/p2/{cli}/{t}/_view/{safe}.jpg'
                except Exception as e:
                    print('   no picture for', rel, '-', type(e).__name__)
        files.append(f)
    turns = [{'final': scrub(x.get('final') or '', cli, t), 'seconds': x.get('seconds'), 'exit': x.get('exit')} for x in meta['turns']]
    return {'seconds': meta['seconds'], 'model': meta.get('model'), 'effort': meta.get('effort'), 'turns': turns, 'files': files,
            'note': scrub(meta.get('note') or '', cli, t), 'input_method': meta.get('input_method') or '', 'files_note': meta.get('files_note') or ''}


def prep_test(t):
    m = json.load(open(os.path.join(PROMPTS, t, 'meta.json')))
    msgs = []
    for name in ('prompt.md', 'turn2.md', 'turn3.md'):
        p = os.path.join(PROMPTS, t, name)
        if os.path.exists(p):
            msgs.append(open(p, encoding='utf-8').read().strip())
    kit = os.path.join(KITS, t)
    rels = list(walk(kit))
    os.makedirs(FILES, exist_ok=True)
    zp = os.path.join(FILES, f'{t}-files.zip')
    if not os.path.exists(zp) or any(os.path.getmtime(os.path.join(kit, r)) > os.path.getmtime(zp) for r in rels):
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for r in rels:
                z.write(os.path.join(kit, r), r)
    given = {'count': len(rels), 'bytes': sum(os.path.getsize(os.path.join(kit, r)) for r in rels),
             'zip': f'files/p2/{t}-files.zip', 'zip_bytes': os.path.getsize(zp), 'files': []}
    if len(rels) <= 6 and not any('/' in r for r in rels):
        for r in rels:
            dst = os.path.join(FILES, t, r)
            if not newer(dst, os.path.join(kit, r)):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(os.path.join(kit, r), dst)
            given['files'].append({'name': r, 'bytes': os.path.getsize(os.path.join(kit, r)), 'url': f'files/p2/{t}/{r}'})
    else:
        given['top'] = sorted({r.split('/')[0] + ('/' if '/' in r else '') for r in rels})
    return {'id': t, 'title': m['title'], 'category': m['category'], 'level': m['level'], 'limit_min': m.get('limit_min'), 'messages': msgs, 'given': given}


def main():
    out = {'tests': {}, 'runs': {}}
    for t in TESTS:
        out['tests'][t] = prep_test(t)
    for cli in CLIS:
        out['runs'][cli] = {}
        for t in TESTS:
            if os.path.exists(os.path.join(RUNS, cli, t, 'meta.json')):
                out['runs'][cli][t] = prep_run(cli, t)
                r = out['runs'][cli][t]
                print(f'{cli:14s} {t}  {len(r["files"]):3d} files  {sum(1 for f in r["files"] if f["thumb"]):2d} previews  {len(r["turns"])} messages')
    dst = os.path.join(HERE, 'data', 'p2_responses.json')
    json.dump(out, open(dst, 'w'), indent=1, ensure_ascii=False)
    print('wrote', dst)


if __name__ == '__main__':
    main()
