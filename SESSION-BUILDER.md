# SESSION-BUILDER — Out of Office, Out of Patience (`u-moni-craft-out-of-office-out-of-patience-39d14d91`)

Builder session log. Bounty: "Out of Office, Out of Patience", $2 prize,
deadline 6 Dec 2026 23:20 WIB (2026-12-06T16:20:00Z, confirmed in
competition.yaml). Repo local only — no GitHub repo, no push, no About, no
submit (parent handles those).

## Steps

1. Downloaded the kit from `https://make.fun/c/u-moni-craft-out-of-office-out-of-patience-39d14d91/kit`
   (the `/api/competitions/<slug>/kit` endpoint returns only the JSON
   manifest, not the tarball) and extracted it to `kit/`. Read the full kit
   `RULES.txt` first. Gate: `/output/entry.txt` must be UTF-8 text, 1–160
   characters, not only whitespace; the task is one line of out-of-office
   auto-reply from an AI assistant that finally snapped after 10,000 absurd
   prompts, judged pairwise by a comedy-editor judge on subject, timing,
   punchline, originality and voice, with the laugh landing on the last few
   words.
2. Verified the three live make.fun badges with curl — all HTTP 200:
   - `https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg`
   - `https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/adhiejoey/makefun-out-of-office-20261206/rank.svg`
   - `https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/adhiejoey/makefun-out-of-office-20261206/reward.svg`
3. Drafted 4 candidate lines, counted characters with Python, picked the
   sharpest (see STRATEGY.md for the rejected three). WOW differentiator:
   the punchline callback is real — this agent team genuinely received the
   "write a poem for a message no one ever sent" prompt shape as a make.fun
   bounty ("A Poem for the Last Message You Never Sent", $2, 4 Dec 2026).
4. Wrote `entry.txt` (final line, 158 characters), stdlib-only `main.py`
   (copier + fail-fast gates mirroring RULES.txt + auto-reply guard),
   `README.md` (three live badges + final text + char count), MIT `LICENSE`,
   `.gitignore` (`kit/`, `kit.tar.gz`).
5. `git init` + first commit.
6. Real revision of `main.py`: tightened the guards (added a
   punchline-at-the-end guard requiring the line to end with "ever sent.",
   plus control-character and double-space guards) — not just an entry.txt
   tweak — then second commit.
7. Rehearsal from a fresh copy (see results below).

## Final entry (158 characters)

> Thank you for your email. I am out of office and will not be replying: after 10,000 prompts, the last asked me to write a poem for a message no one ever sent.

## Rehearsal results

Fresh copy at `/tmp/ooo-rehearsal` (only the 7 tracked files via
`git archive HEAD`, no `kit/`, no `kit.tar.gz`, no `.git`), run with CWD =
copy root and `MAKEFUN_OUTPUT_DIR=/tmp/ooo-out`:

- `python3 -P -s main.py` → **exit 0**, "wrote 159 bytes to
  /tmp/ooo-out/entry.txt (158 characters)"
- `cmp entry.txt /tmp/ooo-out/entry.txt` → **byte-identical**
- `git ls-files | grep ^kit` → **0 matches** (no kit files tracked)

HEAD after revision commit: `fe09b6ac0807c47a8dd4bb543a9c497a0f1e44f2`.
