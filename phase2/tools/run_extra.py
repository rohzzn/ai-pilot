"""Extra runs (Dec 7) that must not touch the official results: repeats, and Claude Code + Opus 5.5 at default effort.

Each extra setup has its own key, so its results land in runs/<key>/ and its work folder in ~/2026/phase2-runs/<key>/.
The official folders (runs/claude, runs/codex, runs/agy, runs/kiro, ...) are never written.

  python run_extra.py --cli codex_rep1 --tests T03 T04 --jobs 2

Keys
  codex_rep1, codex_rep2, agy_rep1, agy_rep2   the same command as the official setup, run again
  claude_opus_default                          Claude Code + Opus 5.5 with no --effort flag (Claude Code's default effort)
  kiro  with tests T03r1, T03r2                Kiro may only write under ~/2026/phase2-runs/kiro (its permissions file), so its
                                               repeats run there under test aliases and are moved to runs/kiro_rep1, kiro_rep2 after.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run

ALIAS = {'codex_rep1': 'codex', 'codex_rep2': 'codex', 'agy_rep1': 'agy', 'agy_rep2': 'agy'}
for a, b in ALIAS.items():
    run.MODELS[a] = run.MODELS[b]
run.MODELS['claude_opus_default'] = ('claude-opus-5-5', '')   # '' = leave the effort flag out
run.CLAUDE_CLIS = run.CLAUDE_CLIS + ('claude_opus_default',)
run.RUN_DIRS = run.RUN_DIRS + tuple(ALIAS) + ('claude_opus_default',)
_cmd, _parse, _settings = run.cmd_for, run.parse, run.claude_settings


def claude_settings(cli):
    s = json.loads(_settings(cli))
    if cli == 'claude_opus_default':  # also keep it out of the earlier Opus run's transcripts and private temp folders
        s['permissions']['deny'] += ['Read(~/.claude/projects/-Users-tester-2026-phase2-runs-claude-opus-T*/**)',
                                     'Read(~/2026/phase2-tmp/claude_opus/**)']
    return json.dumps(s)


def cmd_for(cli, prompt, session, wd, limit_s):
    c = _cmd(ALIAS.get(cli, cli), prompt, session, wd, limit_s)
    if cli in run.CLAUDE_CLIS and not run.MODELS[cli][1]:
        i = c.index('--effort')
        del c[i:i + 2]
    return c


run.claude_settings = claude_settings
run.cmd_for = cmd_for
run.parse = lambda cli, p: _parse(ALIAS.get(cli, cli), p)

if __name__ == '__main__':
    run.main()
