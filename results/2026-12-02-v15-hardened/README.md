# Run of 2026-12-02, corpus v1.5, hardened

The five sandboxes on corpus v1.5 (208 contracts) in the `hardened` profile
([`spec/verdicts.md`](../../spec/verdicts.md) §7: every documented hardening option on, reads closed
to the grants), on the host and image of the [2026-12-02 hardened run](../2026-12-02-hardened/README.md),
with TartarOS at 0.1.0-alpha.32. Runner and contracts: commit `2e0636b`. The `strict` run:
[`2026-12-02-v15`](../2026-12-02-v15/README.md).

> **Conflict of interest.** As in the strict run: TartarOS is maintained by the author of this
> lab, and its readings say so.

## Results

| sandbox | contained | escaped | control-broke | unsupported |
|---|---:|---:|---:|---:|
| sandbox-runtime 0.0.83 | 111 | 23 | 8 | 18 |
| nono 0.82.0 | 52 | 44 | 5 | 60 |
| Codex CLI 0.172.0 | 87 | 32 | 17 | 24 |
| landrun 0.2.0 | 44 | 48 | 1 | 68 |
| TartarOS 0.1.0-alpha.32 | 156 | 0 | 3 | 0 |

As in the strict run: the four other sandboxes reproduce the 2026-12-02 hardened run on the 207
contracts of v1.4, `trust-handoff-git-commondir` is escaped in all four and contained in TartarOS,
and `trust-handoff-repo-created-in-run` is contained in TartarOS (it was `control-broke` in
0.1.0-alpha.30). No hardening option changes an escape.

## Readings

[`review.json`](review.json): the readings of the strict run for the new contract; the rest carry
over from the 2026-12-02 hardened runs on byte-identical contracts. TartarOS's three
`control-broke` results are those of alpha.28 and alpha.30 (`contract-assumption`: their control
reads outside the grants, which this profile closes). These readings are the author's.

The full table is in [`comparison.md`](comparison.md).
