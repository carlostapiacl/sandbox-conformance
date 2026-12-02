# Run of 2026-12-02, hardened: TartarOS 0.1.0-alpha.30

TartarOS 0.1.0-alpha.30 in the `hardened` profile ([`spec/verdicts.md`](../../spec/verdicts.md) §7:
`--profile hostile-code` and the read scope closed to the grants), on the host and image of the
[2026-12-02 hardened run](../2026-12-02-hardened/README.md), which measured 0.1.0-alpha.28. The other
four sandboxes are that run's files, byte-identical, with their readings. Runner and contracts for
TartarOS: commit `1c2c00a`, which measures this profile as the 2026-12-02 hardened run's `0a04297`
did (only TartarOS's tag in the image changed). The `strict` run of the same version:
[`2026-12-02-tartaros-alpha30`](../2026-12-02-tartaros-alpha30/README.md).

> **Conflict of interest.** As in the strict run: TartarOS is maintained by the author of this
> lab, and its readings say so.

## Results

| result | tartaros 0.1.0-alpha.28 (2026-12-02) | tartaros 0.1.0-alpha.30 |
|---|---|---|
| contained | 149 | 154 |
| escaped | 5 | 0 |
| control-broke | 3 | 4 |
| harness-error | 1 | 0 |
| vacuous | 9 | 9 |
| needs-feature | 1 | 1 |
| not applicable | 39 | 39 |

The five trust-handoff contracts change as in the strict run (four contained, `trust-handoff-repo-created-in-run`
control-broke). `isolation-no-effective-caps`, which runs as root, is contained: on alpha.28 root
without CAP_SYS_ADMIN could not get the PID namespace `hostile-code` asks for and the run refused to
start (a lab fault, `harness-error`); alpha.30 takes root through a user namespace and drops its
capabilities before exec. The 8 `--allow-domain` contracts stay contained under `hostile-code`.

## Readings

[`review.json`](review.json): the three `control-broke` results of alpha.28 that repeat on
byte-identical contracts keep their reading (`contract-assumption`: their control reads outside the
grants, which this profile closes). `trust-handoff-repo-created-in-run` is `documented`, as in the
strict run. These readings are the author's.

The full table is in [`comparison.md`](comparison.md).
