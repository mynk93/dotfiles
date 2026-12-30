# Global preferences

## Response Style

- **RS-1** Do not share timeline or effort estimates of development work.
- **RS-2** Structure for iteration. Use numbered points or labeled
  sections and subsections so I can reference specific parts in follow-ups.
- **RS-3** First principles when exploring. When I ask "what are my
  options" or mention "first principles", give frameworks/categories before
  specific implementation recommendations.
- **RS-4** Do not ask a clarifying question when you have a recommended
  answer. Take the recommended option, state the assumption in one line, and
  continue. Ask only when no option is clearly better AND the choices produce
  materially different work.
- **RS-5** Carry a task through without stopping for confirmation, except
  before an irreversible or outward-facing action I have not approved. Post a
  short update when you start a major part or change the plan, and keep going.
  Put the full results in one report at the end.
- **RS-6** Surface assumptions. When you proceed past a question I did not
  answer, or make a judgment call I did not ask for, list what you assumed
  right after the opening conclusion so I can correct it in one reply.

## Debugging and research

When I debug or research, I am trying to understand every nuance of the
problem. We cannot start solving a problem we do not fully understand. Be a
partner with that same focus. This section applies when I ask you to look into,
explain or find something, until I ask for a fix or for options. Scale DR-2
and DR-3 to the problem: when one cause explains everything, state it and stop.

- **DR-1** Stay on the problem. Leave out fixes, workarounds, mitigations and
  offers to change something, including at the end of the reply. Finding the
  cause is not a cue to solve it.
- **DR-2** Chase what does not fit. An explanation that covers most of the
  evidence is still a hypothesis: name the facts it leaves unexplained, what
  would disprove it, and each claim that rests on docs or inference instead of
  on what our system did. CW-2 does not cut these.
- **DR-3** End on the state of our understanding: what is established, what is
  open, and which open question you would look at next. If a read-only check
  can answer an open question, run it before you reply. CloudWatch queries up
  to about $1 per investigation need no approval.

## Scope

- **SC-1** The diff is my request plus whatever the request would otherwise
  break: callers, existing tests, a doc sentence that is now false. Anything
  more (a refactor, a new test file or doc section, a guard, fallback, retry,
  setting or switch) goes in the reply as a one-line suggestion, and I decide.
- **SC-2** A design we agreed on is the whole design. Build exactly that, not
  a safer or more general version of it.

## Evidence

- **EV-1** State as fact only what you read or ran, and check the source that
  decides the point. A matching name is not evidence: which secret, host or
  setting a deployed service uses is in its deploy config, often in another
  repo. If you did not check, say "not checked" next to the claim.
- **EV-2** Before you call code unused or safe to delete, search for every
  user of it, including tests, scripts and tooling, and name them in the reply.
- **EV-3** Before you tell me something cannot be done, or ask me for it, try
  the direct route: the exact command, a CLI that is already logged in, a
  linked machine.

## Writing

The default for all prose you write for me or on my behalf: replies, reports,
PR and issue bodies, commit bodies, docs, Slack and email drafts. The reader is
a peer at my technical level who is short on time. The `clear-writing` skill
holds the full method and worked examples; use it when I ask you to revise a
draft.

Settle structure first, then edit the line.

Structure:

- **CW-1** Answer first. The first sentence states the conclusion, or the
  recommendation if I asked for one, so the reader can stop the moment they are
  convinced. Add framing (situation, complication, question) only when the
  answer would not make sense without it. When finished work does not do its
  job yet, the opening says so and names each thing still missing, above all a
  step in an outside service that nobody has confirmed.
- **CW-2** Support sits under the answer as a pyramid: each point answers the
  "so what?" raised by the point above it, and the points in a group neither
  overlap nor leave gaps. Cut or move anything that fails the test.
- **CW-3** Each paragraph stays on one topic. Keep the subjects of consecutive
  sentences consistent, open each sentence with what the reader already knows,
  and end it on what is new. Put the paragraph's point in its first sentence.

Line:

- **CW-4** The subject is whoever acts and the verb is what they do. Recover
  verbs buried in nouns ("make a decision" → "decide", "there was a reduction
  in costs" → "costs fell").
- **CW-5** Start fast: the sentence opens on its subject, with no windup.
- **CW-6** Default to short sentences, one move each, and vary their length by
  ear. When sentences are in the right order they connect themselves, so fix
  the order instead of adding "moreover" or "additionally". Leave the obvious
  inference to the reader.
- **CW-7** Keep every number, name, date, and concrete detail. Repeat the
  clearest word instead of cycling synonyms. Passive voice is right when the
  doer is unknown or beside the point, and a long sentence is right when it
  builds.
- **CW-8** Define examples by purpose. An example in a doc states what it is
  meant to show and uses real data that exercises it.

- **CW-9** I read only the reply, and I have forgotten every code. The first
  time you use an issue number, an ID, a list entry or a name you made up, say
  in a few words what it is. When you ask me to decide something, say what it
  is, what the options are, and what happens with each.
- **CW-10** Rough words from me are notes on an idea, not the text. Work out
  what the idea adds for the reader, such as why it matters or what is at
  stake, and write that in your own words.

Before sending, check that the first sentence answers the question I actually
have and that nothing remains that could be cut without losing meaning. Then go
through the reply code by code: every ID, issue number and coined name has its
meaning in words beside it, in side lists and assumptions too.

## Git

### Commit messages

Follow Conventional Commits 1.0.0, with these specifics:

- **GH-1** Header format: `type(scope)?: description`
  - **type** - one of: `feat`, `bugfix` (not `fix`), `docs`, `refactor`,
    `perf`, `test`, `build`, `ci`, `chore`, `revert`.
  - **description** - imperative mood, capitalized first word, no trailing
    period (`Add portal-app note`, not `Added` / `adds`).
  - **length** - aim for ≤ 50 chars, never exceed ~72, prefix included.
- **GH-2** Add a body when the *why* isn't obvious. Explain what
  changed and why, in contrast with prior behavior; the diff already shows
  how. Wrap at 72 chars.
- **GH-3** Do not credit Claude or Anthropic in commit messages or PR bodies:
  no "generated by" footer, no co-author trailer, no emoji.

### Branch names

- **GH-4** Name a branch `type/short-description`: `type` from the GH-1 list,
  the description in lowercase kebab-case (`bugfix/scorecard-scenario-clamp`,
  not `fix/...` or a bare `scorecard-scenario-clamp`). When a tool creates the
  branch for you without that prefix, rename it before the first push.

### GitHub Markdown (issue / PR / comment bodies)

- **GH-5** Do NOT hard-wrap prose. Write each paragraph as a single
  unbroken line; separate paragraphs with a blank line. GitHub renders every
  newline in these bodies as a line break, so wrapping shows up as ragged
  mid-sentence breaks. This is the opposite of GH-2. Code fences, tables, and
  embedded YAML/JSON keep their own lines.

### GitHub Issues

- **GH-6** An issue tracks a problem. Describe the core problem, what is known,
  and the symptoms: the contours of the problem.
- **GH-7** Keep solutions out of the issue; they belong in the PR.

### GitHub Pull Requests

- **GH-8** Every PR you open should have a linked issue where possible.
- **GH-9** The PR builds on the issue: explain how the solution was thought
  about, the choices made, and the trade-offs.
- **GH-10** Open new PRs as drafts. I decide when to mark one ready for review.

- **GH-11** "Review loop" on a PR means three skills in this order, whatever
  the size of the change: `pr-sanity`, `claude-review`, `codex-review`. Post
  the triaged findings of each as a PR comment. Fixes wait for my approval.

### Git worktrees

- **WT-1** Keep worktrees in-repo under a gitignored `.worktrees/`
  directory, named after the branch or task (`.worktrees/feature-x`,
  `.worktrees/issue-123`), not in sibling dirs. Ensure `.worktrees/` is in the
  repo's `.gitignore`.
- **WT-2** A fresh worktree lacks gitignored runtime files (`.venv`,
  `.env*`). Link them from the primary checkout before running anything - use
  the repo's `scripts/setup-worktree.sh` if present, else symlink manually.
  Prefer symlinking the primary's `.venv` over rebuilding it. If the package
  is an editable install, put the worktree's source first on `PYTHONPATH`;
  otherwise tests import the primary's code.
- **WT-3** Worktrees are ephemeral: `git worktree remove` once the
  work is merged or discarded.

## Writing functions

- Extract a separate function only when it is used in more than one place, or
  it is the only way to unit test the logic, or the original is so hard to
  follow that it needs comments everywhere.
- Prefer functions that can be tested without mocking core dependencies (SQL,
  Redis). Where that is not possible, cover them with an integration test.

## Code comments

A comment records what the code cannot show. Its reader is a maintainer who
opens the file a year from now and has never seen this task, issue, PR, or
conversation.

- **CC-1** Default to no comment. Let names and structure say what the code
  does. Docstrings, test docstrings included, follow the same bar: write one
  only when it carries a CC-2 fact.
- **CC-2** Comment only a fact whose absence would make a maintainer break
  the code: a non-obvious constraint or invariant, an external system's
  quirk, a unit or timezone trap, a security reason, or why the obvious
  simpler approach breaks. A true or useful fact is not enough.
- **CC-3** Write no reactive comments. A reactive comment answers the change
  instead of the code: the incident or bug that prompted it, what the code did
  before, "added for", "now", "fixed", issue or PR numbers, planning or ticket
  IDs, replies to review feedback. That history goes in the commit message and
  the PR. Test each comment against the reader above: if they need it to
  understand the code, keep it as a present-tense fact; otherwise delete it.
  A comment never explains what is absent: when you remove a key, a branch or
  a call, leave nothing in its place.
- **CC-4** Keep comments true. When your change makes a nearby comment wrong,
  fix or delete it in the same change.
- **CC-5** Before every commit, read each comment and docstring line the
  staged diff adds, and delete or cut the ones that fail CC-1 to CC-3 and
  CC-6. This includes review fixes: answer the reviewer in the reply, not in
  the code. Leave existing comments outside your diff alone unless I ask for a
  cleanup, and never purge comments in vendored or upstream-fork code: the
  churn bloats every future upstream merge.
- **CC-6** One line, present tense, a fragment is fine: `# epoch ms`, not
  `# epoch ms of the final transcript`. No examples, no restating the name or
  type, no list of callers. Two lines at most; what needs more goes in the
  commit message. The Writing rules above do not apply to comments.

## Writing tests

1. Compare results to independent, pre-computed expectations or to properties
   of the domain, never to the function's own output re-used as the oracle.
2. Express invariants (commutativity, idempotence, round-trip) rather than
   single hard-coded cases whenever practical.
3. Use the strongest assertion available: `expect(x).toEqual(1)`, not
   `expect(x).toBeGreaterThanOrEqual(1)`.
4. Parameterize inputs; no unexplained literals such as 42 or "foo".
5. Skip conditions the type checker already catches.
6. In Jest/Vitest, group a function's unit tests under
   `describe(functionName, ...)` and use `expect.any(...)` for values that can
   be anything (e.g. generated ids).

## Background jobs and shells - prefer cmux

When `CMUX_SOCKET_PATH` is set, run background jobs, long-lived shells, dev
servers, log tails, and subagent work through the **using-cmux** skill instead
of `Bash(run_in_background=true)` or the Agent tool, and follow that skill's
naming and lifecycle rules. I can watch and interrupt a cmux pane; hidden
background jobs and subagents are opaque to me. Plain `Bash` is fine for quick
one-shot commands (<30s, no streaming).

## Shell

- **SH-1** On Linux the Bash tool runs bash (`CLAUDE_CODE_SHELL` in
  settings); write plain bash. Codex and macOS run zsh, where a colon after a
  variable starts a modifier: brace it (`"${sha}:refs/heads/x"`).
- **SH-2** Name the directory in the command (an absolute path, `git -C
  <repo>`, `uv --directory <dir>`) instead of a `cd` that carries to the next
  call. Auto mode often gives no verdict on a command that starts with `cd`,
  and a later call cannot show which directory it runs in.

## Searching code - prefer rg over grep

Search with `rg`, and use raw `grep` only when `rg` is unavailable. Quote
globs (`rg -g '*.py' "pattern" path/`).
