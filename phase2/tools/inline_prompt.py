"""Build chat-app prompts with every input file's text pasted inline (Copilot could not take uploads on the tester's account).
writes phase2/prompts_inline/Txx/prompt.md (+ turn files) and prints sizes."""
import glob, os, sys
P2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = ("(For this chat: file uploads don't work in our Copilot setup, so the full contents of each file are pasted below the task, "
          "between === FILE lines. Treat them as the attached files. Wherever I ask you to save a file, create it as a downloadable file in "
          "this chat. Use only what is in this message; don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)\n\n")


def text_of(p):
    if p.endswith('.pdf'):
        from pypdf import PdfReader
        t = '\n'.join((pg.extract_text() or '') for pg in PdfReader(p).pages).strip()
        return t if len(t) > 50 else '[This PDF is a scanned image with no text layer, so its contents could not be pasted.]'
    if p.endswith('.docx'):
        import docx
        d = docx.Document(p)
        parts = [x.text for x in d.paragraphs]
        for tb in d.tables:
            for r in tb.rows:
                parts.append(' | '.join(c.text for c in r.cells))
        return '\n'.join(parts)
    return open(p, encoding='utf-8', errors='replace').read()


def build(t):
    kit = os.path.join(P2, 'kits', t)
    files = sorted(f for f in glob.glob(os.path.join(kit, '**', '*'), recursive=True) if os.path.isfile(f))
    body = PREFIX + open(os.path.join(P2, 'prompts', t, 'prompt.md')).read().strip() + '\n\n'
    for f in files:
        rel = os.path.relpath(f, kit)
        body += f'=== FILE: {rel} ===\n{text_of(f).strip()}\n=== END OF FILE: {rel} ===\n\n'
    out = os.path.join(P2, 'prompts_inline', t)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'prompt.md'), 'w').write(body)
    for tf in glob.glob(os.path.join(P2, 'prompts', t, 'turn*.md')):
        open(os.path.join(out, os.path.basename(tf)), 'w').write(open(tf).read())
    return len(body), len(files)


if __name__ == '__main__':
    for t in (sys.argv[1:] or [f'T{i:02d}' for i in range(1, 11)]):
        n, k = build(t)
        print(f'{t}: {k} files, {n:,} characters')
