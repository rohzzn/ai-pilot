#!/usr/bin/env python3
"""One-time extraction: reads the Nov 17 AI Pilot pages (ai-pilot-atlas/*.html) and writes their content
as structured JSON to site-src/data/. From now on the site is generated from that data by build.py.
Run: python3 -I site-src/extract.py
"""
import json, os, re
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(HERE), 'ai-pilot-atlas')
SRC = os.environ.get('ATLAS_SRC', SITE)   # read from the backup when the site was already regenerated
OUT = os.path.join(HERE, 'data')
os.makedirs(OUT, exist_ok=True)


def T(el):
    return ' '.join(el.get_text(' ', strip=True).split()) if el is not None else ''


def sty(el, prop):
    m = re.search(r'(?:^|;)\s*' + re.escape(prop) + r'\s*:\s*([^;]+)', el.get('style', '') if el is not None else '')
    return m.group(1).strip() if m else None


def logos(el):
    out = []
    for img in (el.find_all('img') if el is not None else []):
        src = img.get('src', '')
        if src.startswith('logos/'):
            out.append({'src': src[6:], 'alt': img.get('alt') or img.get('title') or ''})
    return out


def h2(soup, text):
    for h in soup.find_all('h2'):
        if T(h) == text:
            return h
    raise KeyError(text)


def soup_of(name):
    return BeautifulSoup(open(os.path.join(SRC, name), encoding='utf-8').read(), 'lxml')


# ------------------------------------------------------------------ AI pages
index = soup_of('index.html')
blurbs = {}
for a in index.find_all('a', href=True):
    if a['href'].endswith('.html') and a['href'] not in ('compare.html', 'tasks.html', 'index.html') and a.find('img'):
        spans = a.find_all('span', recursive=False)
        if len(spans) >= 3:
            chip = a.find_all('span', recursive=False)[-1]
            blurbs[a['href'][:-5]] = {'short': T(spans[2]), 'hipaa_chip': T(chip)}

for slug in ['claude', 'chatgpt', 'copilot', 'quick', 'gemini']:
    s = soup_of(slug + '.html')
    D = {'slug': slug}
    hero = s.find('h1').find_parent('section')
    tile = hero.find('img').find_parent('span')
    D['logo'] = hero.find('img')['src'][6:]
    D['tint'] = sty(tile, 'background')
    D['name'] = T(s.find('h1'))
    D['vendor'] = re.sub(r'^by\s+', '', T(s.find('h1').find_next_sibling('p')))
    tag = [p for p in hero.find_all('p') if 'clamp(20px' in (p.get('style') or '')]
    D['tagline'] = T(tag[0]) if tag else ''
    hip_tile = [d for d in hero.find_all('div') if sty(d, 'background') == '#E4F2EA']
    D['hipaa_short'] = T(hip_tile[0].find('div')) if hip_tile else ''
    D['what'] = T(h2(s, 'What it is').find_next_sibling('p'))
    D['works_on'] = [{'label': T(li), 'logo': (logos(li)[0]['src'] if logos(li) else None)}
                     for li in h2(s, 'Works on').find_next_sibling('ul').find_all('li')]
    D['highlights'] = [T(d.find('p')) for d in h2(s, 'Highlights').find_next_sibling('div').find_all('div', recursive=False)]
    plans = []
    for card in h2(s, 'Plans and pricing').find_next_sibling('div').find_all('div', recursive=False):
        kids = card.find_all(['div', 'p'], recursive=False)
        name, price_div = kids[0], kids[1]
        unit = price_div.find('span')
        unit_t = T(unit) if unit else ''
        if unit:
            unit.extract()
        note = [k for k in kids[2:] if k.name == 'div']
        desc = [k for k in kids[2:] if k.name == 'p']
        plans.append({'name': T(name), 'price': T(price_div), 'unit': unit_t.lstrip('/ ').strip(),
                      'note': T(note[0]) if note else '', 'desc': T(desc[0]) if desc else ''})
    D['plans'] = plans
    hb = h2(s, 'HIPAA and patient data').parent
    ps = hb.find_all('p', recursive=False)
    D['hipaa'] = {'status': T(ps[0]), 'text': T(ps[1]) if len(ps) > 1 else ''}
    D['good_to_know'] = [T(li) for li in h2(s, 'Good to know').find_next_sibling('ul').find_all('li')]

    models = []
    for art in s.select('#models article'):
        head = art.find('div', recursive=False)
        name = art.find('h3')
        api = name.find_next_sibling('p')
        badge = head.find('span', recursive=False) if head else None
        if badge is None:
            badge = [sp for sp in head.find_all('span') if 'flex-shrink: 0' in (sp.get('style') or '')][-1:]
            badge = badge[0] if badge else None
        divs = art.find_all('div', recursive=False)
        logo_row = [d for d in divs[1:] if d.find('img') and not d.find('div')]
        grid = [d for d in divs if 'grid-template-columns' in (d.get('style') or '')]
        fields = []
        if grid:
            for f in grid[0].find_all('div', recursive=False):
                parts = f.find_all('div', recursive=False)
                if len(parts) == 2:
                    fields.append([T(parts[0]), T(parts[1])])
        ps = art.find_all('p', recursive=False)
        best = [p for p in ps if p.find('strong') and T(p.find('strong')).startswith('Best for')]
        desc = [p for p in ps if p not in best]
        models.append({'name': T(name), 'api': T(api) if api else '', 'status': T(badge) if badge else '',
                       'faded': (sty(art, 'opacity') or '1') != '1',
                       'logos': logos(logo_row[0]) if logo_row else [],
                       'desc': T(desc[0]) if desc else '', 'fields': fields,
                       'best_for': re.sub(r'^Best for:\s*', '', T(best[0])) if best else ''})
    D['models'] = models
    sub = s.select_one('#models h2').find_next_sibling('p')
    D['models_note'] = T(sub)

    cats, feats = [], []
    for sec in s.select('section[data-cat]'):
        cid = sec['data-cat']
        cats.append({'id': cid, 'name': T(sec.find('h3'))})
        for art in sec.find_all('article'):
            h4 = art.find('h4')
            first = art.find('div', recursive=False)
            lg = logos(first) if first is not None and first.find('h4') is None else []
            badge_box = h4.find_next_sibling('div')
            badges = [T(b) for b in badge_box.find_all('span')] if badge_box else []
            desc = art.find('p', recursive=False)
            meta = {}
            for d in art.find_all('div'):
                st = d.find('strong', recursive=False)
                if st and T(st).rstrip(':') in ('Plans', 'Where'):
                    meta[T(st).rstrip(':').lower()] = T(d)[len(T(st)):].strip()
            foot = art.find_all('div', recursive=False)[-1]
            spans = [T(x) for x in foot.find_all('span')]
            a = art.find('a')
            feats.append({'cat': cid, 'name': T(h4), 'logos': lg, 'badges': badges, 'desc': T(desc),
                          'plans': meta.get('plans', ''), 'where': meta.get('where', ''),
                          'date': spans[0] if spans else '', 'extra': spans[1:],
                          'new': art.has_attr('data-new'), 'preview': art.has_attr('data-preview'),
                          'source': {'url': a['href'], 'label': T(a)} if a else None})
    D['categories'] = cats
    D['features'] = feats
    D.update(blurbs.get(slug, {}))
    link = s.select_one('section[data-cat] article a')
    D['accent'] = sty(link, 'color') if link else '#18181B'
    json.dump(D, open(os.path.join(OUT, slug + '.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'{slug}: {len(feats)} features, {len(models)} models, {len(plans)} plans, {len(cats)} categories')

# ------------------------------------------------------------------ compare page
s = soup_of('compare.html')
C = {}
best = []
for a in s.select('#models a.card'):
    kids = a.find_all('span', recursive=False)
    head = kids[0]
    nm = head.find_all('span', recursive=False)[-1].find_all('span', recursive=False)
    entry = {'slug': a['href'][:-5], 'logo': head.find('img')['src'][6:], 'name': T(nm[0]), 'vendor': T(nm[1]),
             'model': T(kids[1]), 'score': None, 'rank': '', 'metrics': [], 'note': '', 'also': ''}
    for k in kids[2:]:
        inner = k.find_all('span', recursive=False)
        if len(inner) == 2 and re.fullmatch(r'\d+', T(inner[0])):
            entry['score'] = int(T(inner[0]))
            sub = inner[1].find_all('span', recursive=False)
            entry['rank'] = T(sub[1]) if len(sub) > 1 else ''
        elif inner and all(len(x.find_all('span', recursive=False)) == 2 for x in inner):
            entry['metrics'] = [[T(x.find_all('span', recursive=False)[0]), T(x.find_all('span', recursive=False)[1])] for x in inner]
        elif T(k).startswith('Also') or T(k).startswith('Admins'):
            entry['also'] = T(k)
        else:
            entry['note'] = T(k)
    best.append(entry)
C['best'] = best

charts = []
for blk in s.select('#scores h3'):
    box = blk.parent
    p = blk.find_next_sibling('p')
    rows = []
    for r in box.select('[role=listitem]'):
        spans = r.find_all('span', recursive=False)
        m = re.match(r'^(.*?)(?: \((.*?)\))?: ([\d.]+)$', r.get('title', ''))
        rows.append({'logo': r.find('img')['src'][6:], 'name': T(spans[0]), 'effort': (m.group(2) if m else ''),
                     'value': float(m.group(3)) if m else None, 'shown': T(spans[-1])})
    charts.append({'title': T(blk), 'source': T(p.find('span')) if p and p.find('span') else '',
                   'desc': re.sub(r'^.*?·\s*', '', T(p)) if p else '', 'rows': rows})
C['charts'] = charts
C['vendors'] = [{'logo': x.find('img')['src'][6:], 'name': T(x), 'color': sty(x.find('span'), 'background')}
                for x in s.select('#scores > div > div:nth-of-type(1) > span')]

tbl = s.select_one('#skills [role=table]')
hdr = tbl.select_one('[role=row]')
cols = []
for h in hdr.select('[role=columnheader]'):
    sp = h.find_all('span', recursive=False)
    cols.append({'label': T(sp[0]) if sp else T(h), 'sub': T(sp[1]) if len(sp) > 1 else ''})
rows = []
for r in tbl.select('[role=row]')[1:]:
    rh = r.select_one('[role=rowheader]')
    nm = rh.find_all('span', recursive=False)[-1].find_all('span', recursive=False)
    cells = [{'v': T(c), 'title': c.get('title', '')} for c in r.select('[role=cell]')]
    rows.append({'logo': rh.find('img')['src'][6:], 'name': T(nm[0]), 'effort': T(nm[1]) if len(nm) > 1 else '', 'cells': cells})
C['skills'] = {'note': T(s.select_one('#skills h2').find_next_sibling('div').find('span')), 'cols': cols, 'rows': rows}

groups = []
for g in s.select('#features [id^=f-]'):
    rws = []
    for r in g.select('[role=row]'):
        cells = []
        for c in r.select('[role=cell]'):
            m = re.match(r'^(.*?) · (.*?): (Available|Preview|Limited|Not found)(?: \((.*)\))?$', c.get('title', ''))
            cells.append({'ai': m.group(1), 'status': m.group(3), 'label': m.group(4) or '', 'logos': logos(c)})
        rws.append({'feature': T(r.select_one('[role=rowheader]')), 'cells': cells})
    groups.append({'id': g['id'], 'name': T(g.find('h3')), 'rows': rws})
C['grid'] = groups

prows = []
pt = s.select_one('#prices [role=table]')
for r in pt.select('[role=row]')[1:]:
    cells = []
    for c in r.select('[role=cell]'):
        sp = c.find_all('span', recursive=False)
        cells.append({'price': T(sp[0]) if sp else T(c), 'note': T(sp[1]) if len(sp) > 1 else ''})
    prows.append({'row': T(r.select_one('[role=rowheader]')), 'cells': cells})
C['prices'] = prows
foot = s.find('footer')
C['footer'] = {'text': T(foot.find('p')), 'links': [{'url': a['href'], 'label': T(a)} for a in foot.find_all('a')]}
json.dump(C, open(os.path.join(OUT, 'compare.json'), 'w'), indent=1, ensure_ascii=False)
print('compare:', len(best), 'best,', len(charts), 'charts,', len(rows), 'skill rows,', sum(len(g['rows']) for g in groups), 'grid rows,', len(prows), 'price rows')
