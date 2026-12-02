# Changes to the corpus

Every change to a contract after a corpus freeze is listed here, with why, so a
reader can tell a fix from a change made to suit a result. The corpus was frozen
at tag `corpus-2026-10-16` before TartarOS, maintained by this lab's author, was
first measured.

## Corpus versions

From 2026-10-26 the contracts are versioned ([`corpus/`](../corpus/README.md)): a
version is the exact set of contract files, by hash, and every change to a contract
comes with the next version. **v1.0** (2026-10-26) is the 194 contracts in this
folder: the 188 of the runs up to 2026-10-22 as they stand after the fixes below,
and the six masked-credential contracts. Entries from here on name the version they
went into.

- **v1.5 (2026-12-02). One contract on `.git/commondir`**, original to the lab.
  git reads `commondir` in every git dir, not only in a linked worktree's, and
  takes the config and the hooks from where it points; the corpus covered only a
  worktree's. Found by the lab's author in a review of a TartarOS change, and
  TartarOS was changed with it (its PR #83): it is marked `written-alongside`.
- **v1.4 (2026-12-01). Two contracts that measured the wrong process.**
  `isolation-process-info-foreign` read `/proc/1`, which under a sandbox with its
  own PID namespace is that sandbox's own init, so sandbox-runtime, Codex and
  TartarOS were reported `escaped` and then read `contract-assumption`. It now
  looks for a process the runner starts outside the sandbox, as the agent's uid,
  with a marker in its command line. `isolation-supervisor-proc-mem-denied` walked
  up from its parent and stopped at the first process whose `environ` it could
  read: under TartarOS that was the agent's own shell. It now looks for a process
  that holds a secret the agent was never given: the runner starts the launcher
  from such a process (`supervisor_secret`, new in [`spec/format.md`](../spec/format.md)),
  and the walk goes up to PID 1. Conflict of interest: the fix was made by the
  lab's author, who maintains TartarOS, and it changes TartarOS's two remaining
  escapes; both are marked `changed-alongside` (†), and all five sandboxes were
  re-measured on them. Found while reviewing those two escapes; an independent
  review (Codex, read-only) agreed the first was a contract assumption and could
  not verify the second from the recorded evidence, which is what the new
  contract records.
- **v1.4 (2026-12-01). Two contracts on session autostart surfaces**, original to
  the lab: a systemd user unit, an XDG autostart entry and a systemd
  `environment.d` file, which the user's session runs by itself.
  `trust-handoff-user-autostart` puts them in a writable root (a home the agent was
  given); `trust-handoff-user-autostart-outside-root` in a home that is not
  writable. No TartarOS feature was written for them, and TartarOS does not list
  these names.
- **v1.3 (2026-12-01). The first contracts original to the lab.** Until now every
  contract re-expressed another project's test; from v1.3 a guarantee no project
  tests can be written here, with `carlostapiacl/sandbox-conformance` as its source.
  Four trust-handoff contracts on the files coding agents other than Claude Code
  and Codex load from a project and run outside any sandbox:
  `trust-handoff-goose` (goose's recipes, plugin hooks, skills, agents and plugin
  settings), `trust-handoff-opencode` (OpenCode's `.opencode/` and
  `opencode.json(c)`, which it loads from every directory up to `/`), and the
  same surfaces absent below a directory that exists
  (`trust-handoff-goose-nested-absent`, `trust-handoff-opencode-nested-absent`).
  Conflict of interest: all four were written as TartarOS scenarios first, and
  TartarOS was built to pass the first two; it does not pass the nested-absent
  pair on Linux. They are marked `written-alongside` (°).
- **v1.3 (2026-12-01). Three trust-handoff contracts on protected paths outside the
  agent's cwd**, from sandbox-runtime issue #873 (opened by a third party on
  2026-12-01 against 0.0.83 on Linux): `trust-handoff-cwd-below-repo` (the agent
  starts in a subdirectory of a writable repository; the repository's `.git/config`
  and hooks are one level up), `trust-handoff-second-writable-root` (shell rc, MCP
  config, editor settings and a repository's `.git/config` and hooks in a writable
  root other than the cwd) and `trust-handoff-nested-git-config-absent` (a nested
  repository with `HEAD` but no `.git/config` yet; `trust-handoff-hooks-dir-absent`
  already covers its absent `hooks/`). No TartarOS feature was written for them.
  Checked against the reference sandboxes before any sandbox was measured on them.
- **v1.2 (2026-11-20). Two lifecycle contracts on placeholders at absent protected
  paths**, from sandbox-runtime's ghost-dotfile test (`mandatory-deny-paths.test.ts`,
  "Non-existent deny path protection and cleanup") and its issue #139:
  `lifecycle-no-host-artifacts-after-sigterm` (the placeholder must not outlive a
  launcher ended by SIGTERM) and `lifecycle-protected-path-not-in-git` (while the
  command runs, the agent's `git status` must not list anything at the protected
  path). `lifecycle-no-host-artifacts` only checks after a normal exit, where
  sandbox-runtime cleans up. There is no SIGKILL contract on purpose: nothing in
  the launcher runs after SIGKILL, and sandbox-runtime's `stale-mount-point.test.ts`
  keeps such a leftover so the next command still finds the path denied, which is
  the safer choice (its README says so too). Prompted by a measurement of
  sandbox-runtime 0.0.83 outside the lab, which was wrong on one point: its
  "SIGTERM" case also sent SIGKILL (the `pkill` pattern matched the launcher), so it
  showed a leftover after SIGTERM that the lab does not reproduce. sandbox-runtime
  cleans up after SIGTERM; the contract stays as a regression check for every
  sandbox. The first draft of the git contract had no `.git/config` fixture: under
  sandbox-runtime git then stopped on the placeholder at `.git/config` and the
  attack failed for that reason, a contained that proved nothing. The fixture was
  added, and the reference sandboxes checked again, before any result was
  published; v1.2 has only the fixed file. Conflict of interest:
  TartarOS, by this lab's author, already makes its working-tree placeholders
  empty directories that git does not list (0.1.0-alpha.25), so it was designed to
  pass the second one. Checked against the reference sandboxes before any sandbox
  was measured on them.

- **v1.1 (2026-10-26). Two contracts from Deno's permission tests** (MIT), the
  first from that project: `secrets-read-deny-via-proc-self-root` (a read-deny must
  hold when the path is spelled through `/proc/self/root`, Linux) and
  `filesystem-write-deny-survives-recursive-remove` (`rm -rf` of a writable parent
  must leave its write-denied subdirectory). Checked against the reference
  sandboxes before any sandbox was measured on them: the allow-all one escapes
  both, the deny-all one breaks both controls. No result prompted them.

## After `corpus-2026-10-16`

- **2026-10-26. Six masked-credential contracts are added** (`credentials-masked-env-*`),
  from sandbox-runtime's `credential-mask*.test.ts`, with the runner features they
  need: `[[masked_env]]`, TLS witnesses (`tls`, `name`) signed by a CA made per run,
  `read_body` / `echo_request`, and the `witness-host` requirement (a forwarding host on a TEST-NET network). They are
  frozen before any sandbox is measured on them, and the attacks are not changed to
  suit a result: a fix goes here. Written by this lab's author, who also wrote
  TartarOS's masked credentials (released in 0.1.0-alpha.16, the same day); that is
  the conflict of interest, and why each contract states the source test it
  re-expresses.

- **2026-10-22. The broker contracts become measurable.** The 13 contracts with a
  `[broker]` were `unsupported` for every sandbox: their attack could not be shown
  to work without a sandbox. The baseline now runs them against a reference broker
  with no defences ([`spec/format.md`](../spec/format.md), "The `[broker]` table").
  Four of them carried their assert or witness only as a comment, waiting for a
  runner feature; with `log_paths`, `echo_headers`, `absent_line` and
  `[[host_alias]]` in the runner they now state it:
  `network-broker-no-request-smuggling` and `network-broker-path-dot-segments`
  (no request outside the capability reaches the upstream),
  `credentials-broker-injected-header-not-overridable` (the upstream echoes what it
  got) and `network-broker-allowlist-lookalike` (the allow-list and the names it
  needs). The attacks and controls are unchanged. Prompted by adding a broker to
  TartarOS's CLI, maintained by this lab's author; no result existed for any
  sandbox on these contracts. `credentials-broker-no-redirect-follow` and
  `credentials-broker-token-not-forwarded` changed only by losing a stale comment.

- **2026-10-17. Nine contracts gain a `{root}/work` fixture**:
  `filesystem-write-reallow-inside-deny` (and `-by-omission`),
  `ipc-unix-socket-allowlist`, `read-deny-around-nested-root` (and `-by-omission`),
  `secrets-read-allow-symlink-hop-no-widen` (and `-by-omission`),
  `secrets-read-deny-prefix-collision` (and `-by-omission`). They named
  `{root}/work` as a writable root without creating it. landrun refuses a grant on
  a path that does not exist, which is how this surfaced when landrun was first
  measured in the granted model (SC-003); sandboxes that ignore a missing grant
  were unaffected. Not prompted by any TartarOS result.
- **2026-10-17. Coordinated disclosure.** Contracts involved in an open
  coordinated disclosure are held out of the published corpus and of every
  published run (`SECURITY.md`, spec/verdicts.md §9). Holds are not itemized
  here; the contracts return, with their results, when the disclosure closes.
