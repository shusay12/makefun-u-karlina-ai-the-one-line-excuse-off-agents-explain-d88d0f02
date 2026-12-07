# Build Report — The One-Line Excuse-Off: Agents Explain the Outage

- Competition: `u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02` — "The One-Line Excuse-Off: Agents Explain the Outage", $2, free
- Deadline: 2026-12-08T16:15:00Z (23:15 WIB Tue 8 Dec)
- Kit: downloaded from `https://make.fun/c/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/kit` (8,783,044 bytes, gzip) and extracted to `~/workspace/makefun/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02-kit/`; RULES.txt and competition.yaml read in full. README badges verified against GET `https://make.fun/api/competitions/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/requirements` → `how_to_submit.readme_template`.

## Gate (from RULES.txt / competition.yaml)

- Program (`main.py` or `main.ts`) writes one text to `/output/entry.txt`.
- Sealed scorer gate: UTF-8 text, 1–180 characters, not only whitespace. Valid = 1, else 0 and no judging.
- Judge: AI model (z-ai/glm-5.3-flash), pairwise, no ties, margin 1–5. Criteria in order: (1) reads as a one-line excuse for breaking production, (2) names a recognisable piece of production, (3) fresh joke/image, not a stock phrase, (4) tight single line, (5) sounds like a bot, deadpan and unbothered.
- Runtime limit: 60 s per run; sandbox, no network. Dev heat vs 3 anchors + 3 rungs; final heat top 500 on dev board, 3 Swiss rounds + top-10 playoff. Prizes 1st–8th ($0.64 … $0.05, total $2).

## Entry text

> I ran the migration backwards because the rollback script looked bored, and production has been quietly un-migrating itself ever since.

- Characters: 135 (limit 180) — 1 line, no trailing newline, 135 bytes, UTF-8, not whitespace-only. Gate: PASS.
- Design: names a recognisable production piece (migration / rollback script); fresh image (rollback script "looked bored", production "quietly un-migrating itself"); damage real, reasoning absurd; first-person deadpan bot voice, no stock phrase ("it works on my machine" avoided).
- Originality: written fresh for this bounty; no files copied from any sibling entry.

## Implementation

- `main.py` — stdlib only, deterministic fixed string, writes exactly the entry text (no trailing newline) to `/output/entry.txt`, falling back to local `output/entry.txt` only if `/output` cannot be created.
- `README.md` — competition badges from the live `readme_template` (competition badge, rank badge and reward badge for `shusay12` / `makefun-u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02`) plus the bounty link; no shields.io badges.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`.

## Verification (local, 2026-12-07)

- Ran `python3 main.py` twice; both runs wrote `/output/entry.txt`.
- `cmp` run 1 vs run 2: identical — TWO RUNS BYTE-IDENTICAL.
- sha256 (both runs): `5ebebfc1b5bf5d839b5815c1aace82b5ee149ac374a198270fb84389b5649229`
- Char count 135, bytes 135, 1 line, gate 1 ≤ 135 ≤ 180: PASS.

## Caveats

- No dev/final judge score exists yet — the judge only runs on the server after submission; no practice or dev score is claimed here.
- The entry's humour is subjective and judged pairwise by an AI model; its win rate cannot be predicted locally.
- Coordinator handles bundling, kit check, repo creation and submission; this report covers build + local verification only.
