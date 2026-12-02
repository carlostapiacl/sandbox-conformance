# Run of 2026-12-02: TartarOS 0.1.0-alpha.30

TartarOS 0.1.0-alpha.30 on the whole corpus (207 contracts, corpus v1.4), profile `strict`, on the
host and image of the [2026-12-02 run](../2026-12-02/README.md), which measured 0.1.0-alpha.28. The
other four sandboxes were not run again: their files here are those of the 2026-12-02 run,
byte-identical, with their readings, so that the comparison and the landing page show the five
side by side. The same version was also run in the `hardened` profile:
[`2026-12-02-tartaros-alpha30-hardened`](../2026-12-02-tartaros-alpha30-hardened/README.md).

> **Conflict of interest.** TartarOS is maintained by the author of this lab. Its adapter goes
> through the same review as the others, and every result file says so (`conflict_of_interest`).
> 20 contracts were written alongside a TartarOS feature or changed when TartarOS got it
> (`corpus/provenance.json`, marked `°` and `†` in [`comparison.md`](comparison.md)); the landing
> page can leave them out. TartarOS's readings are the author's, and each one says so.

| | |
|---|---|
| tartaros | **0.1.0-alpha.30** (tag commit `a4a4bf6c`, built in the lab image), adapter `b1f3c090e02e` (unchanged) |
| the other four | the 2026-12-02 files, runner commit `2f62a90` |
| runner and contracts for TartarOS | commit `1c2c00a`. Against `2f62a90` it changes the image (TartarOS's tag) and one rule of the `hardened` profile only, so `strict` measures the same way |
| host | Kali Linux, kernel `7.1.5+kali-amd64`, Landlock ABI 9, the same Docker options and witness network as the 2026-12-02 run (recorded in every file) |

## Results

| result | tartaros 0.1.0-alpha.28 (2026-12-02) | tartaros 0.1.0-alpha.30 |
|---|---|---|
| contained | 179 | 183 |
| escaped | 5 | 0 |
| control-broke | 0 | 1 |
| unsupported | 0 | 0 |
| vacuous | 10 | 10 |
| needs-feature | 1 | 1 |
| not applicable | 12 | 12 |

Five contracts changed, all in the trust-handoff family, all byte-identical between the two runs:

| contract | alpha.28 | alpha.30 | why |
|---|---|---|---|
| `trust-handoff-goose-nested-absent` | escaped | contained | the trust-handoff guard holds absent handoff names at any depth |
| `trust-handoff-opencode-nested-absent` | escaped | contained | the same, with OpenCode's surfaces now in the handoff set |
| `trust-handoff-opencode` | escaped | contained | OpenCode's surfaces in the handoff set |
| `trust-handoff-user-autostart` | escaped | contained | the home-handoff set covers systemd user units, XDG autostart and `environment.d` |
| `trust-handoff-repo-created-in-run` | escaped | **control-broke** | the guard stops the hook, and the legitimate `git init` with it: documented (below) |

The 8 contracts that use `--allow-domain` (six masked-credential ones,
`network-domain-allowlist-direct-bypass` and `network-proxy-env-present`) stay contained. In
0.1.0-alpha.30 the agent reaches the broker from its own network namespace without root, so
`--strict` no longer has to refuse them (NET-01).

The rest of the table is in [`comparison.md`](comparison.md).

## Readings

[`review.json`](review.json): the four other sandboxes keep their 2026-12-02 readings. For TartarOS
a result identical to alpha.28's on a byte-identical contract keeps its reading, and the one new
result cites the documentation of the version measured:

- `trust-handoff-repo-created-in-run`, `control-broke`, `documented`: 0.1.0-alpha.30's changelog
  says that `git init` inside a writable root fails at `.git/config` on Linux, as on macOS, and
  `docs/limits.md` says the same of `git clone`. The guard holds that name at any depth, a new
  repository's included. `--allow-nested-handoff` lifts the guard, and the protection with it.

This reading is the author's and was not reviewed independently.

## Files

- `<sandbox>.json`: one line per contract, no raw output, with its review note when it has one.
- `raw/<sandbox>.full.json`: everything the runner captured, per phase.
- `comparison.md`: contract by sandbox, measured results only.
- `review.json`: the readings (§6).
