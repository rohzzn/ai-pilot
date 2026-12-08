#!/usr/bin/env python3
"""Applies the November 17-23, 2026 vendor updates to site-src/data/*.json and refreshes the
Artificial Analysis scores on the Compare page. Idempotent: re-running changes nothing new.
Every added item cites the vendor page it came from.
Run: python3 -I site-src/updates.py [path-to-artificialanalysis-models.html]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
UPDATED = 'Nov 23, 2026'


def load(n):
    return json.load(open(os.path.join(DATA, n + '.json')))


def save(n, d):
    json.dump(d, open(os.path.join(DATA, n + '.json'), 'w'), indent=1, ensure_ascii=False)


def add(d, cat, name, desc, plans, where, url, label, badges=('New',), logos=(), date='Nov 2026'):
    assert cat in {c['id'] for c in d['categories']}, (d['slug'], cat)
    if any(f['name'] == name for f in d['features']):
        return
    d['features'].append({'cat': cat, 'name': name, 'logos': [{'src': s, 'alt': a} for s, a in logos], 'badges': list(badges),
                          'desc': desc, 'plans': plans, 'where': where, 'date': date, 'extra': [],
                          'new': True, 'preview': any(b in ('Beta', 'Preview', 'Research preview', 'Frontier', 'Coming soon') for b in badges),
                          'source': {'url': url, 'label': label}, 'added': '2026-11-23'})


def feat(d, name):
    return next(f for f in d['features'] if f['name'] == name)


def model(d, name):
    return next(m for m in d['models'] if m['name'] == name)


def note(d, text):
    if text not in d['good_to_know']:
        d['good_to_know'].append(text)


# ------------------------------------------------------------------ Claude
d = load('claude')
CS = ('https://claude.com/resources/articles/introducing-claude-ship', 'claude.com')
PN = ('https://platform.claude.com/docs/en/release-notes/overview', 'platform.claude.com')
SN = ('https://support.claude.com/en/articles/12138966-release-notes', 'support.claude.com')
add(d, 'coding', 'Claude Ship', 'Agents that review, fix and approve routine pull requests: Code Review plus two beta agents, '
    'PR Steward (fixes failing checks and merge conflicts) and Claude Approvals (applies an approval policy written in the repository).',
    'Team, Enterprise', 'GitHub', *CS, badges=('New', 'Beta'), logos=[('github.svg', 'GitHub')])
add(d, 'platform', 'Linked billing', "Lets your app's users pay for their Claude usage through their own Claude organization.",
    'Claude Platform', 'API', *PN, badges=('New', 'Beta'))
add(d, 'surfaces', 'Desktop release channels', 'Choose which Claude Desktop release channel your app updates from. Stable is the default.',
    'All plans', 'Desktop', *SN, logos=[('apple.svg', 'macOS'), ('windows.png', 'Windows')])
add(d, 'security', 'Storage and key health alerts', 'Organization webhooks warn when a customer-owned storage bucket or encryption key stops working, and again when it recovers.',
    'Enterprise', 'API', *PN, badges=('New', 'Beta'))
m = model(d, 'Claude Opus 4.5')
if not any(k == 'Retires' for k, _ in m['fields']):
    m['fields'].append(['Retires', 'Jan 22, 2027 on the API (use Opus 5.5)'])
note(d, 'Claude Opus 4.5 leaves the Claude API on January 22, 2027. Anthropic recommends Opus 5.5.')
save('claude', d)

# ------------------------------------------------------------------ ChatGPT
d = load('chatgpt')
RN = ('https://help.openai.com/en/articles/6825453-chatgpt-release-notes', 'help.openai.com')
add(d, 'chat', 'GPT-6.2 in the chat tab', 'A GPT-6.2 version tuned for everyday chat, with better instruction-following, image understanding and web research.',
    'Plus, Pro, Business, Enterprise', 'Web · Desktop · Mobile', *RN)
add(d, 'coding', 'GPT-6.2 Astra and Sol in Work and Codex', 'Astra for complex professional work and Sol for everyday tasks, in ChatGPT Work and the Codex desktop app.',
    'Plus, Pro (preview)', 'Desktop', *RN, badges=('New', 'Preview'))
add(d, 'surfaces', 'New mobile app design', 'Redesigned iOS and Android apps with a dot tab and favorites you can pin. Turn it on under New ChatGPT design in Settings.',
    'Pro and some Plus users', 'Mobile', *RN, badges=('New', 'Preview'), logos=[('apple.svg', 'iOS'), ('android.svg', 'Android')])
add(d, 'health', 'Health on Android, desktop, dots and sites', 'Health now works on Android with Health Connect, in the desktop app, and inside dots and sites.',
    'Free, Go, Plus, Pro (US)', 'Android · Desktop', *RN, logos=[('android.svg', 'Android')])
add(d, 'media', 'Live Dictation', 'Turns your speech into text as you talk, with no 10-minute recording limit.',
    'All plans', 'Web · Desktop · Mobile', *RN)
add(d, 'integrations', 'Accounting plugin', 'Reconciles transactions, drafts invoice entries and prepares month-end reports. Enterprise admins approve it before members can install it.',
    'Varies by plan', 'Desktop (macOS, Windows)', *RN)
sp = feat(d, 'ChatGPT Space')
sp['plans'] = 'Plus, Pro, Business, Enterprise'
save('chatgpt', d)

# ------------------------------------------------------------------ Microsoft 365 Copilot
d = load('copilot')
IG = ('https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/', 'microsoft.com')
MR = ('https://learn.microsoft.com/en-us/copilot/microsoft-365/release-notes', 'learn.microsoft.com')
add(d, 'chat', 'Copilot Home', 'One place in the Copilot app where Chat and Cowork come together.', 'Microsoft 365 Copilot', 'Copilot app', *IG,
    logos=[('copilot.png', 'Copilot')])
add(d, 'chat', 'Today', 'A new Today view inside Home, in the Copilot app and Outlook.', 'Private preview', 'Copilot app · Outlook', *IG,
    badges=('New', 'Preview'), logos=[('outlook.png', 'Outlook')])
add(d, 'chat', 'Auto model routing', 'Auto picks the model and reasoning effort for each task. You can still choose OpenAI or Anthropic models if your organization allows it.',
    'Microsoft 365 Copilot', 'Copilot app', *IG, logos=[('openai.png', 'OpenAI'), ('anthropic.svg', 'Anthropic')])
add(d, 'create', 'Office in Copilot', 'Word, Excel and PowerPoint run inside the Copilot app.', 'Microsoft 365 Copilot', 'Copilot app', *IG,
    logos=[('word.png', 'Word'), ('excel.png', 'Excel'), ('powerpoint.png', 'PowerPoint')])
add(d, 'coding', 'Copilot Code', 'Code in the Copilot app. Microsoft says it becomes generally available in the coming weeks.', 'Microsoft 365 Copilot',
    'Copilot app', *IG, badges=('New', 'Coming soon'))
add(d, 'platform', 'Copilot Managed Runtime', 'Securely hosts and manages the apps you build with Copilot.', 'Microsoft 365 Copilot', 'Cloud', *IG)
add(d, 'workspaces', 'Copilot Workspaces', 'Shared workspaces for working with Copilot, with collaboration carried on in Teams.', 'Frontier program', 'Copilot app · Teams', *IG,
    badges=('New', 'Frontier'), logos=[('teams.png', 'Teams')])
add(d, 'integrations', 'Dynamics 365 in Copilot', 'Updated Sales, Customer Service, and Finance and Operations plugins with more than 100 prebuilt skills.',
    'Dynamics 365 customers', 'Copilot app', *IG, logos=[('dynamics.png', 'Dynamics 365')])
add(d, 'integrations', 'Salesforce in Copilot', 'A Salesforce plugin with 38 or more prebuilt sales skills.', 'Announced at Ignite', 'Copilot app', *IG,
    badges=('New', 'Coming soon'), logos=[('salesforce.png', 'Salesforce')])
add(d, 'integrations', 'Plugin catalog and registry', 'A catalog for finding plugins and a registry for managing them.', 'Admins', 'Admin center', *IG)
add(d, 'integrations', 'Tableau connector', 'Explore and interpret Tableau dashboards and visualizations in Copilot, within Tableau permissions.',
    'Microsoft 365 Copilot', 'Web', *MR)
add(d, 'admin', 'Agent 365 business analytics and cost management', 'Business analytics for agents (preview in Frontier) and cost management for agent spend.',
    'Agent 365', 'Admin center', *IG, badges=('New', 'Preview'))
add(d, 'agents', 'Custom engine agents in Outlook', 'Run custom engine agents from an agent pane in Outlook to automate email tasks.', 'Microsoft 365 Copilot',
    'Outlook', *MR, logos=[('outlook.png', 'Outlook')])
add(d, 'agents', 'Agent node in workflows', 'A Copilot Studio workflow step that lets an agent reason over data, call tools and return a response.',
    'Copilot Studio', 'Web', *MR)
add(d, 'collab', 'Express voice enrollment in Teams', 'Create a voice profile from your Teams meeting audio for voice isolation, speaker recognition and Copilot meeting insights. Admins control it.',
    'Teams', 'Windows · Mac', *MR, logos=[('teams.png', 'Teams')])
ap = feat(d, 'Copilot Autopilot')
ap['badges'] = ['New', 'Frontier']
ap['desc'] = 'Advanced autonomous experience in the Copilot app, billed by usage. Rolling out to Frontier customers from November 17, 2026.'
ap['source'] = {'url': IG[0], 'label': IG[1]}
save('copilot', d)

# ------------------------------------------------------------------ AWS Quick
d = load('quick')
W = 'https://aws.amazon.com/about-aws/whats-new/2026/11/'
add(d, 'integrations', 'Plugins', 'Bundles of agents, skills, connectors and flows for a task or role, with more than 100 skills and plugins for everyday work, roles, industries and business apps.',
    'All plans', 'Web · Desktop', W + 'aws-quick-plugins-bundle-agents-skills-connectors-flows/', 'aws.amazon.com')
add(d, 'agents', 'Build flows in chat', 'Build, run and refine automations by chatting. Flows can now orchestrate agents, skills and tools, and handle longer runs and more data.',
    'All plans', 'Web · Desktop', W + 'aws-quick-flows-automations-chat/', 'aws.amazon.com')
add(d, 'security', 'Enterprise guardrails', 'Admins set content and sensitive-information controls on what users type into prompts.',
    'Professional, Enterprise (select customers)', 'Admin console', W + 'aws-quick-enterprise-guardrails-preview/', 'aws.amazon.com', badges=('New', 'Preview'))
add(d, 'admin', 'Group permissions and limits', 'Apply custom permission and limit profiles to identity-provider groups, not just individual users.',
    'All plans', 'Admin console', W + 'aws-quick-group-assignments-custom-permissions-limit-profiles/', 'aws.amazon.com')
add(d, 'admin', 'Restrict structured data sources', 'Admins choose which data connector types users can create, update or share.',
    'Enterprise', 'Admin console', W + 'aws-quick-structured-data-source-restrictions/', 'aws.amazon.com')
save('quick', d)

# ------------------------------------------------------------------ Gemini
d = load('gemini')
NB = ('https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/', 'blog.google')
GR = ('https://gemini.google/release-notes/', 'gemini.google')
add(d, 'chat', 'Gemini 4 Neon', 'New mid-tier model, shown as "Deeper analysis" in the picker. It replaced Argon in the Gemini app, and Tasks in Gemini can run on it.',
    'Google AI Pro, Ultra; Gemini for business', 'Web · Mobile · API', *NB, logos=[('gemini.png', 'Gemini')])
add(d, 'agents', 'Computer use on Mac', 'Gemini clicks, types and fills in forms across Mac apps and websites in its own window, and pauses for logins, payments and sensitive actions.',
    'Google AI Plus, Pro, Ultra (US, English)', 'Mac app', *GR, logos=[('apple.svg', 'macOS')])
add(d, 'security', 'Gemini 4 Neon for cyber', 'A version of Neon for vetted security defenders, through the Fairwind Program.', 'By request (Google Cloud account team)',
    'API', *NB, badges=('New', 'Limited'))
mp = feat(d, 'Model picker')
mp['desc'] = 'Choose Gemini 4 Hydrogen, Neon or Carbon depending on your plan.'
mp['date'] = 'Nov 2026'
if not any(x['name'] == 'Gemini 4 Neon' for x in d['models']):
    i = next(k for k, x in enumerate(d['models']) if x['name'] == 'Gemini 4 Carbon') + 1
    d['models'].insert(i, {'name': 'Gemini 4 Neon', 'api': '', 'status': 'Current', 'faded': False, 'logos': [],
                           'desc': 'A mid-tier Gemini 4 model that balances depth and speed, between Carbon and Hydrogen.',
                           'fields': [['Type', 'Balanced'], ['Released', 'Nov 2026'], ['Context window', '1M tokens'],
                                      ['Where you can use it', 'Google AI Pro and Ultra, Gemini for business, Antigravity, API'],
                                      ['Price', '$3 in / $15 out per 1M tokens ($0.15 cached input)']],
                           'best_for': 'Deep analysis when speed still matters', 'added': '2026-11-23'})
ar = model(d, 'Gemini 4 Argon')
ar['status'] = 'Legacy'
ar['faded'] = True
if 'Neon' not in ar['desc']:
    ar['desc'] = ar['desc'].rstrip('.') + '. Replaced by Gemini 4 Neon in the Gemini app in November 2026.'
p31 = model(d, 'Gemini 3.1 Pro')
if 'leaving' not in p31['desc']:
    p31['desc'] = p31['desc'].rstrip('.') + '. Leaving the Gemini app picker as of November 2026.'
for p in d['plans']:
    p['desc'] = p['desc'].replace('Gemini 4 Argon', 'Gemini 4 Neon')
d['highlights'] = [h.replace('Carbon, Argon and Hydrogen', 'Carbon, Neon and Hydrogen') for h in d['highlights']]
d['what'] = d['what'].replace('(Carbon, Argon and Hydrogen)', '(Carbon, Neon and Hydrogen)')
note(d, 'In the Gemini app, Gemini 4 Neon replaced Argon in November 2026, and Gemini 3.1 Pro is leaving the picker.')
d['models_note'] = f"{sum(1 for x in d['models'] if x['status'] == 'Current')} current, {len(d['models'])} listed"
save('gemini', d)

# ------------------------------------------------------------------ Compare: Artificial Analysis refresh
C = load('compare')
aa_path = sys.argv[1] if len(sys.argv) > 1 else None
snap_path = os.path.join(DATA, 'aa_2026-11-23.json')
if aa_path and os.path.exists(aa_path):
    u = open(aa_path, encoding='utf-8', errors='replace').read().replace('\\"', '"')
    recs = {}
    for mm in re.finditer(r'\{"id":"[0-9a-f-]{36}","release":\{"slug":"[^"]+","name":"([^"]+)"\}', u):
        start, depth, i = mm.start(), 0, mm.start()
        while i < len(u):
            ch = u[i]
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    break
            elif ch == '"':
                j = i + 1
                while u[j] != '"':
                    j += 2 if u[j] == '\\' else 1
                i = j
            i += 1
        try:
            r = json.loads(u[start:i + 1])
        except ValueError:
            continue
        recs.setdefault(r['release']['name'], []).append(r)
    keep = [row['name'] for row in C['skills']['rows']] + ['Gemini 4 Neon']
    snap = {}
    for name in dict.fromkeys(keep):
        best = max(recs[name], key=lambda r: r.get('intelligenceIndex') or 0)
        snap[name] = {k: best.get(k) for k in ('suffix', 'modelCreatorName', 'intelligenceIndex', 'scores', 'outputSpeed',
                                              'intelligenceIndexCostPerTask', 'price1mInputTokens', 'price1mOutputTokens')}
    json.dump(snap, open(snap_path, 'w'), indent=1)
snap = json.load(open(snap_path))
LOGO = {'Anthropic': 'claude.png', 'OpenAI': 'openai.png', 'Google': 'gemini.png'}
EFFORT = {'Max': 'Max effort', 'Xhigh': 'Extra-high effort', 'High': 'High effort', 'Medium': 'Medium effort', 'Low': 'Low effort'}


def pct(x):
    return '' if x is None else f'{x * 100:.1f}%'


def price(v):
    return f'${v:g}'


rows = []
for name, r in snap.items():
    sc = r.get('scores') or {}
    nh = sc.get('omniscience-non-hallucination')
    cells = [f"{round(r['intelligenceIndex'])}", pct(sc.get('healthbench')), pct(sc.get('omniscience-accuracy')),
             pct(None if nh is None else 1 - nh), '' if sc.get('aa-briefcase') is None else f"{round(sc['aa-briefcase'])}",
             pct(sc.get('terminalbench-4-0')), pct(sc.get('hle-diamond')), pct(sc.get('automationbench-aa')),
             pct(sc.get('artificial-analysis-long-context-reasoning')), f"{round(r['outputSpeed'])}" if r.get('outputSpeed') else '',
             f"${r['intelligenceIndexCostPerTask']:.2f}" if r.get('intelligenceIndexCostPerTask') else '',
             f"{price(r['price1mInputTokens'])} / {price(r['price1mOutputTokens'])}"]
    rows.append({'logo': LOGO[r['modelCreatorName']], 'name': name, 'effort': EFFORT.get(r['suffix'].split(',')[0], r['suffix']),
                 'cells': [{'v': v} for v in cells], 'index': r['intelligenceIndex']})
rows.sort(key=lambda x: -x['index'])
C['skills']['rows'] = rows
C['charts'][0]['rows'] = [{'logo': x['logo'], 'name': x['name'], 'effort': x['effort'].replace(' effort', '').lower(),
                           'value': round(x['index'], 1), 'shown': str(round(x['index']))} for x in rows]
rank = {x['name']: i + 1 for i, x in enumerate(rows)}
n = len(rows)
for b in C['best']:
    if b['slug'] == 'gemini':
        b.update({'model': 'Gemini 4 Neon', 'metrics': [['Vals Index', 'Not rated yet'], ['Arena', 'Not rated yet'], ['Health', 'Not tested']],
                  'also': 'Also Carbon and Hydrogen, plus Claude Opus and Sonnet 5.5 in Gemini Enterprise',
                  'note': 'Carbon is Google’s pick for the hardest long-horizon work.'})
    if b['model'] in rank:
        b['score'] = round(snap[b['model']]['intelligenceIndex'])
        b['rank'] = f"#{rank[b['model']]} of {n}"
for pr in C['prices']:
    for c in pr['cells']:
        c['note'] = c['note'].replace('Gemini 4 Argon', 'Gemini 4 Neon')
for ch in C['charts'][1:]:
    for r in ch['rows']:
        for tag in ('Early rating', 'Previous version'):
            if r['name'].endswith(' ' + tag):
                r['name'] = r['name'][:-len(tag) - 1]
                r['tag'] = tag
        if r.get('value') is None:
            r['value'] = float(r['shown'].rstrip('%').replace(',', ''))
C['updated'] = UPDATED
C['footer']['text'] = ('Scores from Artificial Analysis (Nov 23, 2026), Vals AI (Nov 16) and Arena (Nov 11). '
                       "Features and prices from each vendor's docs, linked on each AI's page.")
save('compare', C)
for s in ('claude', 'chatgpt', 'copilot', 'quick', 'gemini'):
    dd = load(s)
    print(s, len(dd['features']), 'features,', sum(1 for f in dd['features'] if f.get('added')), 'added;', len(dd['models']), 'models')
print('compare:', n, 'scored models; best:', [(b['name'], b['model'], b['score'], b['rank']) for b in C['best']])
