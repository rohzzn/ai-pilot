#!/usr/bin/env python3
"""Applies the vendor updates the Nov 23 refresh didn't have: items published Nov 18 to Dec 2, 2026,
including AWS re:Invent week and Amazon Ergo. Idempotent: re-running changes nothing new.
New features get 'added' = BATCH. Changed features get 'updated' = BATCH and, when the change came from
a different page, 'source2'. Every item cites the vendor page it came from.
Run: python3 -I site-src/updates_dec2.py   (then python3 -I site-src/build.py)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
BATCH = '2026-12-02'
PREVIEW = ('Beta', 'Preview', 'Research preview', 'Frontier', 'Coming soon')


def load(n):
    return json.load(open(os.path.join(DATA, n + '.json'), encoding='utf-8'))


def save(n, d):
    json.dump(d, open(os.path.join(DATA, n + '.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def add(d, cat, name, desc, plans, where, src, badges=('New',), logos=(), date='Dec 2026'):
    assert cat in {c['id'] for c in d['categories']}, (d['slug'], cat)
    if any(f['name'] == name for f in d['features']):
        return
    d['features'].append({'cat': cat, 'name': name, 'logos': [{'src': s, 'alt': a} for s, a in logos], 'badges': list(badges),
                          'desc': desc, 'plans': plans, 'where': where, 'date': date, 'extra': [], 'new': True,
                          'preview': any(b in PREVIEW for b in badges),
                          'source': {'url': src[0], 'label': src[1]}, 'added': BATCH})


def change(d, name, source2=None, **kw):
    f = next(f for f in d['features'] if f['name'] == name)
    f.update(kw)
    f['preview'] = any(b in PREVIEW for b in f['badges'])
    if source2 and source2[0] != f['source']['url']:
        f['source2'] = {'url': source2[0], 'label': source2[1]}
    if f.get('added') != BATCH:
        f['updated'] = BATCH


def model(d, name):
    return next(m for m in d['models'] if m['name'] == name)


def note(d, text):
    if text not in d['good_to_know']:
        d['good_to_know'].append(text)


def recount(d):
    d['models_note'] = f"{sum(1 for x in d['models'] if x['status'] == 'Current')} current, {len(d['models'])} listed"


# ------------------------------------------------------------------ AWS Quick (re:Invent week, Ergo, and Nov 20-23 items)
d = load('quick')
WN = 'https://aws.amazon.com/about-aws/whats-new/'
A = 'aws.amazon.com'
QDOCS = (WN + '2026/11/aws-quick-docs-preview/', A)
AAQ = ('https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work', 'aboutamazon.com')
PRO = (WN + '2026/11/aws-quick-proactive-capabilities/', A)
KIRO = (WN + '2026/11/aws-quick-kiro-integration-shared-license/', A)
CTX = (WN + '2026/12/aws-context-in-aws-quick/', A)
BRIEF = ('https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates', 'aboutamazon.com')
COST = (WN + '2026/12/ai-cost-governance/', A)
REG = (WN + '2026/12/aws-agent-registry-fleet-view-governance/', A)
WEB = (WN + '2026/11/aws-quick-launches-new-web-experience-updated-browser-extension-microsoft-365-add-ins/', A)
MLB = ('https://aws.amazon.com/blogs/machine-learning/new-in-aws-quick-more-capable-flows-an-updated-web-experience-and-agents-that-work-together/', A)
LANG = (WN + '2026/11/aws-quick-japanese-german-chinese-vietnamese/', A)
AIDS = (WN + '2026/11/aws-quick-ai-ready-existing-datasets/', A)
TLO = (WN + '2026/11/aws-quick-snowflake-databricks-3lo-end-user-permissions/', A)
ERGO = (WN + '2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/', A)

add(d, 'create', 'Quick Docs', 'Documents you and Quick write together in real time. Quick can draft in your style from past work and '
    'business data, review for accuracy, answer comments and make tracked edits, and every change shows who made it and '
    'where the information came from.', 'Preview; an admin requests access (from December)', 'Web · Desktop', QDOCS,
    badges=('New', 'Preview'), date='Nov 2026')
add(d, 'create', 'Quick Sheets and Quick Slides', 'Spreadsheets and presentations built for working with agents, with live links '
    'to your data so the numbers update as they change. Sheets handles more than 500 spreadsheet functions and pivot tables.',
    'Preview from January 2027', '', AAQ, badges=('New', 'Coming soon'))
add(d, 'agents', 'Proactive follow-ups', 'Quick watches your email, meetings, chats, documents, dashboards and the news for changes '
    'that affect your work, prepares the follow-up in your style, such as a revised proposal, and flags urgent items on your '
    'phone. It sends nothing without your approval.', 'Preview; an admin requests access', 'Web · Desktop · Mobile', PRO,
    badges=('New', 'Preview'), date='Nov 2026')
add(d, 'chat', 'Voice mode', 'Talk to Quick hands-free: ask what you missed in a call or which messages need you, or have it '
    "draft an email or start a research report while you're on the move.", 'Preview', '', AAQ, badges=('New', 'Preview'))
add(d, 'coding', 'Hand off to Kiro', 'Plan in the Quick desktop app, then Quick writes a task brief and starts Kiro coding '
    'sessions on your computer. You can run several at once and steer them from Quick, and Kiro asks before anything its '
    "settings don't allow.", 'Preview; an admin requests access', 'Desktop', KIRO, badges=('New', 'Preview'), date='Nov 2026')
add(d, 'plans', 'Shared Kiro and Quick credits', 'Kiro credit pooling now covers Quick: each $20-a-month Kiro seat adds 500 '
    'credits a month to a pool shared across your AWS account, with limits set in the Kiro console.',
    'New Quick customers on IAM Identity Center, or current Kiro pooling customers', 'US East (N. Virginia), Europe (Frankfurt)',
    KIRO, badges=('New', 'Preview'), date='Nov 2026')
add(d, 'integrations', 'Industry catalog', 'Ready-made plugins, agents, skills and connectors for seven industries: automotive, '
    'financial services, legal, life sciences, oil and gas, power and utilities, and telecom. The life sciences plugin reaches '
    'more than 500 public research datasets and partners such as Benchling. Healthcare is not one of the seven.',
    'Preview for all customers', 'Web · Desktop', AAQ, badges=('New', 'Preview'), date='Nov 2026')
add(d, 'surfaces', 'Quick on HP AI PCs', 'AWS and HP plan to offer Quick on select HP AI PCs in 2027. Quick would plan work in '
    'the cloud and do much of it on the PC, to use fewer tokens, keep more data on the device and keep working offline.',
    'Planned for 2027', 'HP AI PCs', AAQ, badges=('New', 'Coming soon'))
add(d, 'integrations', 'AWS Context', "Admins can connect Quick to AWS Context, a new AWS service that maps your organization's "
    "terms, metrics and rules from your data, so Quick's agents understand how your business works. Each person can turn it "
    'off for their own chats.', 'Quick admins using AWS Context', 'US East (N. Virginia), US West (Oregon), Europe (Ireland)', CTX)
add(d, 'integrations', 'Salesforce, Tableau and Informatica plugins', "New plugins bring Salesforce customer data and actions, "
    "Tableau's governed metrics and Informatica's data into Quick.", 'Announced at re:Invent', '', BRIEF,
    logos=[('salesforce.png', 'Salesforce')])
add(d, 'admin', 'AI spend dashboard and budgets', 'The AWS Billing console now shows Quick spending next to Bedrock and Kiro '
    'within minutes, by account, user or group, with budgets that alert you at limits you set. No extra cost.',
    'All AWS accounts (user and group budgets in preview)', 'AWS Billing console', COST)
add(d, 'admin', 'Quick agents in Agent Registry', "AWS Agent Registry's new fleet view lists agents running on Quick alongside "
    'other AWS agents, with risk signals and controls over who can find them.', 'AWS Agent Registry', 'AWS console', REG)
add(d, 'surfaces', 'New web app', 'The web app now works like the desktop app, with the same agents, skills and connectors, a '
    'daily briefing, Mission Control for agents waiting on you, a Library of your work, and agents that keep running after '
    'you close the tab. Work syncs across web, desktop and mobile, and the browser extension and the Word, Excel, PowerPoint '
    'and Outlook add-ins were updated too.', 'All plans', 'Web', WEB, date='Nov 2026',
    logos=[('word.png', 'Word'), ('excel.png', 'Excel'), ('powerpoint.png', 'PowerPoint'), ('outlook.png', 'Outlook')])
add(d, 'agents', 'Agents that work together', 'The agent you ask can bring in several specialist agents at once, each with its '
    'own instructions and knowledge, and combine their work into one answer that shows what each one added.', 'All plans',
    'Web · Desktop', MLB, date='Nov 2026')
add(d, 'integrations', 'Amplitude and Meta ads connectors', 'Ask about product analytics in Amplitude, or create and analyze '
    'Meta ad campaigns in plain English. Quick asks before it changes anything.', 'All plans', 'Web · Desktop', MLB,
    logos=[('meta.svg', 'Meta')], date='Nov 2026')
add(d, 'surfaces', 'Japanese, German, Chinese and Vietnamese', 'The app and its answers now come in Japanese, German, Chinese '
    '(Simplified and Traditional) and Vietnamese on web, desktop and mobile.', 'All plans', 'Web · Desktop · Mobile', LANG,
    date='Nov 2026')
add(d, 'files', 'AI-ready datasets', 'Data curators can add business descriptions and instructions to existing Quick Sight '
    'datasets and compare answer accuracy before and after, without rebuilding them.', 'Quick Sight authors', 'Web', AIDS,
    date='Nov 2026')
add(d, 'security', 'Snowflake and Databricks permissions per user', 'Chat, dashboards and apps query Snowflake or Databricks '
    'as each person, so the row- and column-level rules set there still apply.', 'Direct-query datasets', 'Web', TLO,
    logos=[('snowflake.svg', 'Snowflake'), ('databricks.svg', 'Databricks')], date='Nov 2026')
add(d, 'platform', 'Amazon Ergo', "Amazon's new open-weights model for coding and agent work, on Amazon Bedrock and in Kiro. "
    "AWS hasn't said whether Quick uses it.", 'Amazon Bedrock (pay per use)', 'Bedrock · Kiro', ERGO, logos=[('aws.png', 'AWS')])
if not any(m['name'] == 'Amazon Ergo' for m in d['models']):
    i = next(k for k, m in enumerate(d['models']) if m['name'] == 'Amazon Nova Act') + 1
    d['models'].insert(i, {
        'name': 'Amazon Ergo', 'api': 'amazon.ergo-1.0', 'status': 'Current', 'faded': False, 'logos': [{'src': 'aws.png', 'alt': 'AWS'}],
        'desc': "Amazon's open-weights reasoning model for coding and agent work, released December 1, 2026. It runs at more "
                "than 400 tokens per second on Bedrock. AWS hasn't said whether Quick uses it.",
        'fields': [['Type', 'Open-weight'], ['Released', 'Dec 2026'], ['Context window', '1M tokens'], ['Max output', '128K tokens'],
                   ['Takes in → gives back', 'Text → Text'],
                   ['Where you can use it', 'Amazon Bedrock, Kiro and AgentCore; weights on Hugging Face'],
                   ['Price', '$1 in / $3 out per 1M tokens ($0.03 cached input)'],
                   ['Intelligence Index', '38 (Artificial Analysis, Dec 2, 2026)']],
        'best_for': 'Fast, low-cost coding and agent tasks', 'added': BATCH})
recount(d)
note(d, 'Most re:Invent 2026 additions, such as Quick Docs, proactive follow-ups, voice mode, the Kiro handoff and the industry '
        'catalog, are previews, and some need an admin to request access.')
save('quick', d)

# ------------------------------------------------------------------ Claude
d = load('claude')
SN = ('https://support.claude.com/en/articles/12138966-release-notes', 'support.claude.com')
PN = ('https://platform.claude.com/docs/en/release-notes/overview', 'platform.claude.com')
AWSC = ('https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents', 'aboutamazon.com')
add(d, 'surfaces', 'Claude for Apple Watch', 'Have voice conversations with Claude from your Apple Watch.',
    'All plans; off by default on Enterprise, not in Claude for Intune', 'Apple Watch', SN, logos=[('apple.svg', 'Apple Watch')])
add(d, 'workspaces', 'New projects for Team and Enterprise', 'The new version of projects, where you hand Claude a stream of '
    'related work in one ongoing conversation, is in beta for Team and Enterprise. An owner turns it on; eligible Team '
    'organizations get it by default from December 9 unless an owner keeps it off.', 'Team, Enterprise', '', SN,
    badges=('New', 'Beta'), date='Nov 2026')
add(d, 'create', 'Install artifacts as apps', 'Install an artifact Claude made for you as an app on your Mac or Windows '
    'computer, with its own window and icon. It can work with the operating system like any other app.', '',
    'Desktop (Mac, Windows)', SN, badges=('New', 'Beta'), logos=[('apple.svg', 'macOS'), ('windows.png', 'Windows')], date='Nov 2026')
add(d, 'integrations', 'Send files to connected apps', "Claude can send a file to an app you've connected, or save a file that "
    'the app offers.', 'Pro, Max, Ultra; Team and Enterprise when an owner turns it on', '', SN, badges=('New', 'Beta'), date='Nov 2026')
add(d, 'surfaces', 'Refreshed mobile design', 'A new look for the Claude mobile apps, starting with iOS (needs iOS 26 or later). '
    'Your chats, projects and plan stay the same.', 'All plans', 'iOS first', SN, logos=[('apple.svg', 'iOS')], date='Nov 2026')
add(d, 'platform', 'Claude Managed Agents on Amazon Bedrock', "Build agents on Anthropic's Managed Agents harness as a service "
    'that AWS runs and bills, with AWS IAM controlling access.', 'AWS customers', 'Amazon Bedrock', PN, badges=('New', 'Beta'),
    logos=[('aws.png', 'AWS')])
add(d, 'security', 'Claude on-premises with AWS AI Factories', "Claude models can now run inside an organization's own data "
    'center through Amazon Bedrock in AWS AI Factories, so prompts and answers are processed on that hardware. Claude Code, '
    'Cowork and chat can be set to use it.', 'AWS AI Factories customers', 'Your data center', AWSC, logos=[('aws.png', 'AWS')])
add(d, 'admin', 'Compliance and analytics for new projects', 'The Compliance API and the Enterprise Analytics API now cover '
    'the new projects experience.', 'Enterprise', 'API', PN, badges=('New', 'Beta'), date='Nov 2026')
change(d, 'Reflect monthly recap', source2=SN, badges=['New'], plans='Free, Pro, Max, Ultra', where='Web · Desktop · Mobile',
       desc='A monthly recap of how you used Claude, under Settings > Reflect. It now covers Claude Code sessions and cloud '
            'Cowork tasks, estimates your time with Claude, and lets you delete stored recaps.',
       extra=['Out of beta Nov 2026'])
change(d, 'Computer use in Claude Desktop/Cowork', source2=SN, plans='Pro, Max, Ultra; Team and Enterprise (beta, rolling out)',
       extra=['Team and Enterprise from Nov 2026'])
m = model(d, 'Claude Sonnet 4.5')
m['status'] = 'Retired'
m['desc'] = ('Retired on the Claude API on Nov 30, 2026; Bedrock and Google Cloud set their own dates. '
             'Replace it with Sonnet 5.5.')
m = model(d, 'Claude Opus 4.8')
if not any(k == 'Fast mode' for k, _ in m['fields']):
    m['fields'].append(['Fast mode', 'Removed from the Claude API on Nov 30, 2026 (use Opus 5.5)'])
note(d, 'Claude Sonnet 4.5 left the Claude API on November 30, 2026. Anthropic recommends Sonnet 5.5.')
recount(d)
save('claude', d)

# ------------------------------------------------------------------ ChatGPT
d = load('chatgpt')
RN = ('https://help.openai.com/en/articles/6825453-chatgpt-release-notes', 'help.openai.com')
ERN = ('https://help.openai.com/en/articles/10128477-chatgpt-enterprise-edu-release-notes', 'help.openai.com')
AWSO = ('https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai', 'aboutamazon.com')
add(d, 'agents', 'Dot Activity view', 'See what your dot is working on, what it has finished and what it is keeping an eye on, '
    'and follow along in the chat when it uses its cloud computer.', 'Plus, Pro', 'Web · Desktop · Mobile', RN)
add(d, 'integrations', 'Sign in to websites with saved logins', 'ChatGPT Work and dots can sign in to websites with a login you '
    "approve from ChatGPT's password manager, a connected 1Password vault, or your phone's password manager. The password "
    "isn't shown to the AI model.", 'Plus, Pro, Business', 'Web · Desktop · Mobile', RN)
add(d, 'search', 'Live events and movie showtimes', 'Find concerts, sports, comedy and theater, or movies and showtimes nearby, '
    "then buy tickets on the provider's site. ChatGPT doesn't buy tickets itself.", 'Consumer plans in the US', '', RN)
add(d, 'plans', 'Gift cards', 'Buy digital ChatGPT gift cards in Settings. Recipients redeem them for subscriptions and credits.',
    'US', 'Web · Desktop', RN)
add(d, 'admin', 'SSO exemptions for outside members', "Workspace owners choose whether members from email domains the workspace "
    "hasn't verified must sign in with the workspace's single sign-on.", 'Enterprise, Edu, Healthcare', 'Admin console', ERN,
    date='Nov 2026')
add(d, 'platform', 'OpenAI models in your own data center', 'OpenAI models can now run on-premises through Amazon Bedrock in '
    'AWS AI Factories.', 'AWS AI Factories customers', 'Your data center', AWSO, logos=[('aws.png', 'AWS')])
change(d, 'Dots', source2=RN, plans='Pro, Business Premium; rolling out to Plus (18 and older)', extra=['Plus from Dec 2026'])
change(d, 'New mobile app design', source2=RN, badges=['New'], plans='Plus, Pro, Business (rolling out)',
       desc='Redesigned iOS and Android apps: pin your favorite features to the tab bar and find the rest under More.',
       extra=['Wider rollout Dec 2026'])
save('chatgpt', d)

# ------------------------------------------------------------------ Microsoft 365 Copilot (Dec 1 release notes)
d = load('copilot')
MR = ('https://learn.microsoft.com/en-us/copilot/microsoft-365/release-notes', 'learn.microsoft.com')
add(d, 'agents', 'Customer Service plugin in Cowork', 'A built-in Cowork plugin that helps service reps prioritize cases, check '
    'urgency and service levels, suggest likely fixes, match knowledge articles and draft replies for review. An admin turns it on.',
    'Microsoft 365 Copilot with Cowork', 'Web', MR)
add(d, 'agents', 'Chat with the Sales agent', 'Ask the Sales agent about opportunity research in chat, starting with short, '
    'action-focused answers and asking for deeper analysis when you need it.', 'Microsoft 365 Copilot (Sales)', 'Web', MR)
add(d, 'collab', 'Refreshed Copilot in Teams', 'Copilot in Teams moves to a simpler, chat-centered design that matches the new '
    'Copilot app, with easier navigation and new ways to organize work.', 'Microsoft 365 Copilot',
    'Teams on Windows, Mac, web and mobile', MR, logos=[('teams.png', 'Teams')])
change(d, 'Federated Copilot connectors', source2=MR,
       desc='MCP-based connectors that fetch third-party data in real time without storing or indexing it. They can now also '
            'create, update and delete content in those services with your own account and permissions, and ask you to '
            'confirm each change.', extra=['Write actions Dec 2026'])
save('copilot', d)

# ------------------------------------------------------------------ Gemini
d = load('gemini')
GE = ('https://docs.cloud.google.com/gemini/enterprise/docs/release-notes', 'docs.cloud.google.com')
WU = 'https://workspaceupdates.googleblog.com/2026/11/'
W = 'workspaceupdates.googleblog.com'
add(d, 'integrations', 'Microsoft 365 data store', 'One connection gives Gemini Enterprise SharePoint, OneDrive, Excel, Outlook '
    'mail, calendar, contacts and tasks, Teams, and Entra users and groups, replacing separate data stores. It can also send '
    'mail, schedule meetings, share files and post in Teams once an admin turns those actions on.', 'Gemini Enterprise', 'Web',
    GE, logos=[('sharepoint.png', 'SharePoint'), ('outlook.png', 'Outlook'), ('teams.png', 'Teams')], date='Nov 2026')
add(d, 'integrations', 'More third-party data stores', 'Gemini Enterprise made 82 more third-party data stores generally '
    'available on November 20, including Asana, Egnyte, GitLab, Hugging Face, Linear, Open Targets, PagerDuty, SurveyMonkey, '
    'Webex and Zapier, and added Datadog on December 1.', 'Gemini Enterprise', 'Web', GE,
    logos=[('asana.svg', 'Asana'), ('gitlab.svg', 'GitLab')])
add(d, 'create', 'Web apps in Canvas for business', 'Describe an app, dashboard or prototype and Canvas in Gemini Enterprise '
    'builds a working single-page web app you can preview, edit, export and share.', 'Gemini Enterprise', 'Web', GE, date='Nov 2026')
add(d, 'admin', 'Workspace connector actions', 'In the Google Calendar, Chat, Drive and Gmail connectors, read-only actions are '
    'on by default, and actions that change data stay off until an admin turns them on.', 'Gemini Enterprise', 'Admin console',
    GE, date='Nov 2026')
add(d, 'platform', 'Workspace MCP servers and CLI', 'Google-hosted MCP servers and an official Workspace command-line tool, now '
    'generally available, let outside AI agents work with Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks under '
    'admin controls, with confirmations and audit logs. From February 1, 2027, agents must use them instead of the regular '
    'Workspace APIs.', 'Google Workspace', 'API · CLI',
    (WU + 'mcp-servers-cli-standardized-usage-tiers-now-available.html', W), logos=[('mcp.svg', 'MCP')], date='Nov 2026')
add(d, 'workspaces', 'Interactive sites in Gemini Notebook', 'Type "make me a site" in a notebook to turn your sources into an '
    'interactive explainer, dashboard or tracker you can open and share.', 'Workspace and personal accounts (18+)', 'Web',
    (WU + 'transform-your-notes-and-research-into-dynamic-tools-with-Gemini-Notebook.html', W), date='Nov 2026')
add(d, 'learning', 'Flashcard upgrades in Gemini Notebook', 'Flashcards now pull in images from your sources, offer a stopwatch '
    'for timed practice, and can remind you to review on the mobile app.', 'Gemini Notebook users', 'Web · Mobile',
    (WU + 'new-study-enhancements-for-flashcards-in-Gemini-Notebook.html', W), date='Nov 2026')
add(d, 'create', 'Reusable media in Google Vids', 'Images, video and audio you use when generating video with Gemini Omni are '
    'saved in an Assets section, so you can reuse them in later videos in the same project.',
    'Workspace Business, Enterprise and Education plans', 'Google Vids',
    (WU + 'google-vids-now-lets-you-reuse-your-media-in-video-generation.html', W), date='Nov 2026')
add(d, 'admin', 'Workspace Studio data regions and sharing controls', 'Workspace Studio flows now follow US or EU data region '
    'rules, and admins can stop flows from emailing, posting or editing shared files on behalf of users.',
    'Workspace Business, Enterprise and Education plans', 'Admin console',
    (WU + 'google-workspace-studio-support-for-Data-Regions-is-now-generally-available.html', W), date='Nov 2026')
f = next(x for x in d['features'] if x['name'] == 'Workspace Studio data regions and sharing controls')
f['source2'] = {'url': WU + 'new-admin-setting-to-control-collaboration-steps-in-Workspace-Studio-flows.html', 'label': W}
change(d, 'Gemini 4 Neon', source2=GE, plans='Google AI Pro, Ultra; Gemini for business; Gemini Enterprise',
       extra=['In Gemini Enterprise since Nov 18; an admin turns it on'])
save('gemini', d)

# ------------------------------------------------------------------ Compare page
C = load('compare')
for b in C['best']:
    if b['slug'] == 'quick':
        b['metrics'] = [['You choose', 'Smart mode, thinking level'], ['Bedrock catalog', 'Claude, GPT, Ergo, Nova, Llama']]
        b['note'] = ("AWS sends each request to a Bedrock model it picks and doesn’t publish which one, so the independent "
                     "indexes can’t score it. Amazon’s new Ergo model scores 38, but AWS hasn’t said Quick uses it.")


def cell(feature, ai):
    row = next(r for g in C['grid'] for r in g['rows'] if r['feature'] == feature)
    return next(c for c in row['cells'] if c['ai'] == ai)


cell('Voice conversations', 'AWS Quick').update(status='Preview', label='Voice mode')
cell('Side-by-side editor', 'AWS Quick').update(status='Preview', label='Quick Docs')
cell('Coding agent', 'AWS Quick').update(label='Kiro handoff (separate)')
cell('Microsoft 365', 'Gemini').update(label='Microsoft 365 data store')
C['updated'] = 'Dec 2, 2026'
C['footer']['text'] = ('Scores from Artificial Analysis (Nov 23, 2026; Ergo Dec 2), Vals AI (Nov 16) and Arena (Nov 11). '
                       "Features and prices from each vendor's docs, linked on each AI's page.")
save('compare', C)

for s in ('quick', 'claude', 'gemini', 'chatgpt', 'copilot'):
    dd = load(s)
    new = sum(1 for f in dd['features'] if f.get('added') == BATCH)
    chg = sum(1 for f in dd['features'] if f.get('updated') == BATCH)
    print(f'{s:8} {new + chg:2} updates ({new} new, {chg} changed); {len(dd["features"])} features, {dd["models_note"]}')
