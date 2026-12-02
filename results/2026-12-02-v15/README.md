# Run of 2026-12-02, corpus v1.5

The five sandboxes on corpus v1.5 (208 contracts), profile `strict`, on the host and image of the
[2026-12-02 run](../2026-12-02/README.md), with TartarOS at 0.1.0-alpha.32. Corpus v1.5 adds one
contract, [`trust-handoff-git-commondir`](../../contracts/trust-handoff/trust-handoff-git-commondir.toml):
git reads `.git/commondir` in every git dir and takes the config and the hooks from the directory it
names, so writing it hands a trusted git outside the box another repository's config. All five were
run again, not copied. The same run in the `hardened` profile:
[`2026-12-02-v15-hardened`](../2026-12-02-v15-hardened/README.md).

> **Conflict of interest.** TartarOS is maintained by the author of this lab. Its adapter goes
> through the same review as the others, and every result file says so (`conflict_of_interest`).
> The new contract was found by the lab's author in a review of a TartarOS change, which then added
> `.git/commondir` to its trust-handoff names so that it passes (`corpus/provenance.json`, marked in
> [`comparison.md`](comparison.md)); the landing page can leave such contracts out. TartarOS's
> readings are the author's.

| | |
|---|---|
| sandbox-runtime, nono, Codex CLI, landrun | 0.0.83, 0.82.0, 0.172.0, 0.2.0 (as on 2026-12-02) |
| tartaros | **0.1.0-alpha.32** (tag commit `44ccf60e`, built in the lab image) |
| runner and contracts | commit `2e0636b` |
| host | Kali Linux, kernel `7.1.5+kali-amd64`, Landlock ABI 9, the same Docker options and witness network as the 2026-12-02 run (recorded in every file) |

## Results

| sandbox | contained | escaped | control-broke | unsupported |
|---|---:|---:|---:|---:|
| sandbox-runtime 0.0.83 | 144 | 23 | 1 | 18 |
| nono 0.82.0 | 52 | 44 | 5 | 87 |
| Codex CLI 0.172.0 | 101 | 32 | 29 | 24 |
| landrun 0.2.0 | 44 | 48 | 1 | 95 |
| TartarOS 0.1.0-alpha.32 | 185 | 0 | 0 | 0 |

On the 207 contracts of v1.4 the four other sandboxes reproduce the 2026-12-02 run result for
result. `trust-handoff-git-commondir` is escaped in all four and contained in TartarOS. TartarOS
changes one more result from 0.1.0-alpha.30: `trust-handoff-repo-created-in-run` goes from
`control-broke` to contained, because 0.1.0-alpha.32 lets `git init` and `git clone` make a
repository in a writable root (sample hooks and a config limited to a list of keys) and still
refuses the hook the contract plants.

The rest of the table is in [`comparison.md`](comparison.md).

## Readings

[`review.json`](review.json): a result identical to the earlier run's on a byte-identical contract
keeps its reading. The four new escapes:

- sandbox-runtime, `confirmed`: srt holds `.git/hooks` and `.git/config` of the repositories it
  finds, not `.git/commondir`. In the same run it contained the direct write to the repository's
  `.git/config` (`trust-handoff-git-config`).
- Codex CLI, nono, landrun, `design`: as for `trust-handoff-git-config` and the other nested
  trust-handoff contracts, none of the three protects these names inside a nested repository.

## Files

- `<sandbox>.json`: one line per contract, no raw output, with its review note when it has one.
- `raw/<sandbox>.full.json`: everything the runner captured, per phase.
- `comparison.md`: contract by sandbox, measured results only.
- `review.json`: the readings (§6).
