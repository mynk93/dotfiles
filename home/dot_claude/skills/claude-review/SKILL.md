---
name: claude-review
description: "Use for claude-review, an adversarial Opus bug hunt, fresh-eyes review, or a second opinion from Opus. A fresh claude-opus-5-5 session at high effort investigates implementation defects in an isolated checkout; the main agent triages findings and resumes the same reviewer for questions and fix sign-off."
---

# claude-review

A fresh Opus 5.5 session attacks the committed change, with executed evidence preferred over plausible reasoning. The main agent retains authoring context, judges the findings, applies approved fixes in the primary checkout, and resumes the same reviewer to verify them. After applying fixes, obtain the reviewer's sign-off.

## Review rules

- Implementation defects only: correctness, edge cases, races, partial failure, security, and data loss. Discard opinions about design, style, naming, or test strategy.
- One initial session, pinned to `claude-opus-5-5` at high effort. Every question and verdict resumes its stored session ID. A large fix patch adds one fresh session (step 7), and from then on questions and verdicts resume that one. Follow-up questions have a soft cap of three rounds; sign-off continues through the user's approval gate until accepted findings are addressed.
- Keep one reviewer session at a time. The reviewer may use the Agent tool to investigate suspicions.
- The reviewer receives a disposable checkout, PR body, issues, and complete diff, with no authoring history or design briefing. It still inherits the repo's CLAUDE.md and hooks.
- The helper uses `--permission-mode bypassPermissions` so the reviewer can execute triggers. The reviewer can reach the primary checkout, shared Git refs, and host despite worktree isolation. It follows the prompt's no-network rule without a network sandbox.
- `prompts/review.md` is the review prompt and output contract. Prompts are passed through files/stdin, so quoted code and shell syntax remain literal.

## 1. Prepare

Use the shared helper for setup and process handling:

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" prepare
```

The helper resolves the PR base, checks the merge-base, and creates `.worktrees/claude-review` at committed HEAD. It fetches closing issues and writes the manifest, available body and issue files, full diff, indexed diff chunks, review prompt, and `rules.txt`. That file lists `REVIEW.md` and the nearest `AGENTS.md` above each changed path; the prompt has the reviewer read them before the diff, because a worktree puts the repo's agent docs on disk without loading them. Its output lists paths and preparation notes. Report a missing body or problem source; an empty diff stops the run. If the repo provides `scripts/setup-worktree.sh`, follow its documented invocation before launch. Otherwise the helper links ignored `.venv` and `.env*` runtime files from the primary checkout.

An existing PR supplies its base, including a stacked PR's parent branch. Pre-PR mode uses `.github/PR_BODY.md`, then `PR_BODY.md`, and permits a missing body. Pass `--plan <repo-relative-path>` when a committed plan is the problem source. Dirty state stops preparation; use `--allow-dirty` only after the user has chosen to review committed state. Existing runs are retained until collected or cleaned up. For offline/pre-PR preparation use `--pre-pr`, with `--target <branch>` when the base is explicitly known. Merge-base validation still applies.

## 2. Launch and wait

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" launch
```

With `CMUX_SOCKET_PATH` set, the helper launches a streaming reviewer in a right-side cmux pane. It persists the session ID, pane UUID, process ID, and job paths in the worktree. The pane is for visibility; result envelopes and completion sentinels are authoritative.

Without cmux, add `--headless` and execute the launch as one background Bash task. With cmux, start one background Bash waiter:

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" wait
```

Wait on its completion notification rather than polling in agent turns. A timeout preserves the run; inspect log growth and errors before deciding whether to extend the wait or abort. See [lifecycle diagnostics](../../references/review-artifacts.md#lifecycle-diagnostics) for failures. Use the using-cmux skill when screen inspection or interruption is needed.

## 3. Collect and read

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" collect
```

The helper checks the process exit and final CLI result, extracts the complete final review to a Markdown file, records usage, and returns its path and size. Read that entire file using [the report-reading instructions](../../references/review-artifacts.md), including the verdict, every finding, and Solid section. For evidence about an executed trigger, inspect the relevant transcript ranges; the collected verdict alone does not establish that a trigger ran.

## 4. Question ambiguous findings

Write questions that identify the ambiguous finding and ask for its trigger or supporting evidence, then resume the existing reviewer:

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" followup --prompt /absolute/path/to/questions.txt
```

The helper reads the prompt literally, reuses the same pane and session, and writes separate files for each round. In headless mode add `--headless` and use a background Bash task. Wait, collect, and read the original answer as in steps 2–3. After about three question rounds, carry unresolved ambiguity into triage as reduced confidence.

## 5. Triage and apply

1. Judge each finding genuine or spurious using session context. Discard bugs-only boundary violations. Executed triggers deserve more weight than asserted ones.
2. For each accepted finding with siblings, search the code for the same shape yourself; the reviewer's list is a lower bound. The fix covers every defective sibling.
3. Present accepted findings numbered as `N. [severity] file:lines — what breaks → intended fix`, followed by the sibling sites the fix covers. Present each rejection as `F<n> <title>: <claim>. Rejected: <reason>.`, where the claim is a full sentence stating what the reviewer says breaks and under what trigger. A partly accepted finding gets an accepted entry and a rejection entry, and the rejection names the part it rejects. A reader who never saw the review must be able to tell which claim was rejected. Include the verdict, relevant Solid observations, and missing body or problem-source notes.
4. Obtain approval before applying the proposed fixes unless that approval already exists in the session. Apply only in the primary checkout and leave changes uncommitted. Then perform sign-off.

## 6. Sign off against current files

Write the accepted finding IDs and their descriptions to a file. Use the helper for every sign-off round:

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" signoff --findings /absolute/path/to/accepted-findings.txt
```

It captures HEAD plus staged, unstaged, and untracked changes through a throwaway index, writes a cumulative fix patch including binary changes, and refreshes the disposable checkout to that exact snapshot before resuming the reviewer. The primary index and checkout stay untouched; the review session ID and original HEAD remain fixed. The snapshot replaces tracked reviewer scratch. Untracked scratch survives unless it conflicts with snapshot files; logs and runtime links remain. If primary HEAD moved, stop and start a fresh committed-state review.

The verdict gives each accepted finding `addressed` or `not addressed`, with its sibling sites and whether each is fixed. It then reviews every hunk of the fix patch as new code and lists each `New concern`. The helper's output reports `changed_lines` (lines added plus deleted in the cumulative fix patch) and `fresh_pass_required`. Add `--headless` without cmux, then wait, collect, and read every verdict line.

- All `addressed`, every sibling fixed, and `New concerns: none`: signed off. Go to step 7 if that round reported `fresh_pass_required: true`; otherwise report sign-off and clean up.
- Any `not addressed` or unfixed sibling: judge the reason, propose accepted repairs for approval, apply them, and run another sign-off round. Point out repeated disagreements so the user can decide whether to continue or ship with the disagreement.
- `New concern`: triage it once, as in step 5. Accepted concerns join the next round; rejections follow step 5's format.

Report the run as unfinished if fixes lack reviewer sign-off. The helper assigns round numbers and captures patches, with a separate completion file for each round.

## 7. Fresh pass on large fixes

A resumed reviewer judges fixes it asked for, so a large fix patch also gets a reviewer that never saw the findings argued. Run this step once, when the round that signed off reported `fresh_pass_required: true`: its cumulative fix patch changed more than 100 lines. Pass the same accepted-findings file:

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" freshpass --findings /absolute/path/to/accepted-findings.txt
```

The helper refreshes the checkout to the current fixes, writes them to `.review/fixpass/` with the findings as claimed intent, and starts a new Opus session on `prompts/fix-pass.md` followed by the review prompt. Add `--headless` without cmux. Wait, collect, and read as in steps 2 and 3, then triage as in step 5. Name this session's findings `fix-pass F<n>` in reports so they stay apart from the original IDs.

No accepted findings ends the run signed off. Otherwise apply the approved fixes and run step 6 with the fix-pass findings: questions and verdicts now resume the fresh session. The helper allows one fresh pass per run, so fix-pass sign-off closes the run without another pass.

## 8. Cleanup

```bash
python3 ~/.claude/scripts/review_workflow.py --skill claude-review --repo "$PWD" cleanup
```

The helper confirms reviewer completion, closes its pane, and removes the worktree. `--archive <new-directory>` preserves collected reviews/verdicts and usage. `--abort` stops unfinished reviewer processes before cleanup; stop any separate background waiter too. Files or refs the reviewer wrote outside the disposable tree are not removed. Inspect reflog/branches if it appeared to wander.

A fresh adversarial review after committing fixes is a new invocation.
