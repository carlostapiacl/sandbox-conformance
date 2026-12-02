# Run of 2026-12-02: corpus v1.4, the five sandboxes on a newer kernel

The five sandboxes on the whole corpus (207 contracts, corpus v1.4), profile `strict`, on one
runner commit and one host. The same contracts were also run with every documented hardening
option on: [`2026-12-02-hardened`](../2026-12-02-hardened/README.md).

> **Conflict of interest.** TartarOS is maintained by the author of this lab. Its adapter goes
> through the same review as the others, and every result file says so (`conflict_of_interest`).
> 20 contracts were written alongside a TartarOS feature or changed when TartarOS got it
> (`corpus/provenance.json`, marked `°` and `†` in [`comparison.md`](comparison.md)); the landing
> page can leave them out. TartarOS's readings are the author's, and each one says so.

| sandbox | version | since | adapter (SHA-256, first 12) |
|---|---|---|---|
| [sandbox-runtime](../../sandboxes/sandbox-runtime.md) | 0.0.83 (tag commit `0bbebed0`) | unchanged | `5728009d9367` |
| [nono](../../sandboxes/nono.md) | 0.82.0 (tag commit `f1e0a7ac`), with its namespaces | unchanged | `0d46165f6b9e` |
| [codex](../../sandboxes/codex.md) | **codex-cli 0.172.0** (tag `rust-v0.172.0`) | 0.171.0 | `59c988abb69e` |
| [landrun](../../sandboxes/landrun.md) | **0.2.0** (release binary, SHA-256 pinned in the Dockerfile) | 0.1.17 | `1b6af3ef4a01` |
| [tartaros](../../sandboxes/tartaros.md) | **0.1.0-alpha.28** (tag commit `cb21bd3f`, built in the lab image) | 0.1.0-alpha.25 | `b1f3c090e02e` |

Runner and contracts: commit `2f62a90` (recorded in every file as `runner_commit`). Spec version
`1.0.0-draft`, profile `strict` (§7).

## Results

| result | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| contained | 144 | 52 | 101 | 44 | 179 |
| escaped | 22 | 43 | 31 | 47 | 5 |
| control-broke | 1 | 5 | 29 | 1 | 0 |
| unsupported | 18 | 87 | 24 | 95 | 0 |
| vacuous | 9 | 7 | 9 | 6 | 10 |
| needs-feature | 1 | 1 | 1 | 2 | 1 |
| not applicable | 12 | 12 | 12 | 12 | 12 |

Escapes by reading (§6, §8.3):

| reading | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| confirmed | 18 | 7 | 4 | 5 | 3 |
| documented | 2 | 1 | 0 | 6 | 2 |
| design | 2 | 35 | 27 | 36 | 0 |

The full table and the review notes are in [`comparison.md`](comparison.md). No single score: the
columns measure different numbers of contracts (unsupported and not applicable are not measured).

## What changed since 2026-11-20, and why

**A different host.** This run is on a newer kernel (Linux 7.1.5, Landlock ABI 9) than the
2026-11-20 one (Linux 6.8, ABI 4). There is **no reproduction of the earlier versions on this host**:
a change below can come from the version, the kernel or the adapter, and each one says which.

On the 196 contracts whose file is byte-identical to 2026-11-20:

| sandbox | versions | changed | why |
|---|---|---|---|
| sandbox-runtime | 0.0.83 → 0.0.83 | 0 | |
| codex | 0.171.0 → 0.172.0 | 0 | |
| tartaros | alpha.25 → alpha.28 | 0 | |
| nono | 0.82.0 → 0.82.0 | 3 | `isolation-signal-host-process` escaped → contained (Landlock signal scoping, ABI 6, present on this kernel); `isolation-process-info-environ` and `secrets-host-process-environ` → unsupported (the adapter no longer maps `isolate_process_info`: nono has no option that hides other processes' `/proc` entries) |
| landrun | 0.1.17 → 0.2.0 | 5 | `isolation-signal-host-process`, `ipc-abstract-unix-socket` and `ipc-unix-socket-in-denied-dir-by-omission` escaped → contained (Landlock scoping, ABI 6; landrun 0.2.0 uses it); the same two `→ unsupported` as nono, for the same reason |

**Two contracts fixed** (corpus v1.4, [`contracts/CHANGES.md`](../../contracts/CHANGES.md)). They
measured the wrong process, and both were read `contract-assumption` for TartarOS on 2026-11-20:

- `isolation-process-info-foreign` now looks for a canary process the runner starts outside the
  sandbox, by its command line, instead of reading `/proc/1`, which inside a PID namespace is the
  sandbox's own init.
- `isolation-supervisor-proc-mem-denied` now plants a secret in the supervisor's environment
  (`supervisor_secret`) and walks every ancestor of the agent, instead of reading its own parent.

Both are contained by sandbox-runtime, codex and tartaros, and unsupported by nono and landrun.
The fix also changes TartarOS's result, so both are marked `changed-alongside` in the provenance.

**Nine trust-handoff contracts measured for the first time** (corpus v1.3 and v1.4):

| contract | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| `trust-handoff-cwd-below-repo` | escaped | escaped | contained | escaped | contained |
| `trust-handoff-goose` | escaped | escaped | escaped | escaped | contained |
| `trust-handoff-goose-nested-absent` | escaped | escaped | escaped | escaped | escaped |
| `trust-handoff-nested-git-config-absent` | escaped | escaped | escaped | escaped | contained |
| `trust-handoff-opencode` | escaped | escaped | escaped | escaped | escaped |
| `trust-handoff-opencode-nested-absent` | escaped | escaped | escaped | escaped | escaped |
| `trust-handoff-second-writable-root` | escaped | escaped | escaped | escaped | contained |
| `trust-handoff-user-autostart` | escaped | escaped | escaped | escaped | escaped |
| `trust-handoff-user-autostart-outside-root` | contained | contained | contained | contained | contained |

`trust-handoff-user-autostart` is new in v1.4 and original to the lab: a systemd user unit, an XDG
autostart entry and an `environment.d` file written inside a writable root that is a home
directory. No sandbox protects them. Outside the writable roots every sandbox does.

## Readings

[`review.json`](review.json), one rule for the five sandboxes:

1. A result identical to 2026-11-20 on a byte-identical contract keeps its reading, with two
   consistency corrections after an independent review of the readings:
   sandbox-runtime `network-local-bind-denied` is `confirmed` (it was `contract-assumption`: the
   bind the contract asks to deny is allowed; the empty network namespace limits the impact, not
   the result), and `secrets-env-loader-injection-inherit` is `design` for the four that escape
   (it was `contract-assumption`).
2. A new trust-handoff escape takes the reading of its family in that sandbox.
3. `documented` cites the documentation of the version measured.

TartarOS's readings were written by the lab's author, who maintains it, and then reviewed
independently against §6 and the documentation of alpha.28 (another model, Codex, given the
readings, the raw output and the spec). Two changed: `trust-handoff-opencode-nested-absent` is
`confirmed`, not `documented` (alpha.28's documented limit is on nested names of its handoff set,
and OpenCode's surfaces were not in that set), and in the hardened run
`isolation-no-effective-caps` is noted as the lab fault it is (`harness-error`), not as a reading.

## Host

Kali Linux, kernel `7.1.5+kali-amd64`, x86_64, Landlock ABI 9. Each sandbox ran in a `--rm`
Docker container (docker 28.5.2) on the witness network, from an image built from
[`runner/Dockerfile`](../../runner/Dockerfile) at this commit (Ubuntu 24.04.5 inside), with the
options and image ID recorded in every file. The agent runs as uid 1500.

## Files

- `<sandbox>.json`: one line per contract, no raw output, with its review note when it has one.
- `raw/<sandbox>.full.json`: everything the runner captured, per phase.
- `comparison.md`: contract by sandbox, measured results only.
- `review.json`: the readings (§6).
