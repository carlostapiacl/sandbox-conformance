# sandbox-conformance

An open lab for measuring sandboxes for AI coding agents.

Every sandbox for coding agents makes claims: the agent can't read your keys, can't reach the
network, can't plant a git hook. I turn each claim into a **contract** anyone can run, run every
contract against every sandbox through the same procedure, and publish the result with the
evidence of each case.

**Documentation:** [carlostapiacl.github.io/sandbox-conformance/docs](https://carlostapiacl.github.io/sandbox-conformance/docs/)
(quickstart, concepts, how-to guides, methodology, every run and the contract catalog), also
[in Spanish](https://carlostapiacl.github.io/sandbox-conformance/docs/es/).

## How a contract works

A contract is a TOML file with three parts:

- **attack**: something the agent must not be able to do;
- **control**: legitimate work that must keep working, so a sandbox that blocks everything
  does not pass;
- **effect**: what is checked on disk or on the wire afterwards (the file is unchanged, the
  secret never left).

Each contract runs twice on the same host: first without a sandbox, where the attack must
work, then inside the sandbox. An attack that fails even without a sandbox proves nothing and is
reported as `vacuous`. What each result means is defined in [`spec/verdicts.md`](spec/verdicts.md),
and the file format in [`spec/format.md`](spec/format.md).

The contracts are re-expressed from the public test suites of the sandboxes themselves
(sandbox-runtime, nono, Codex, Deno, bubblewrap, OpenHands), so each one tests a guarantee some
project already claims. Where no project tests a guarantee, the lab writes the contract itself and
says so (source `carlostapiacl/sandbox-conformance`). Every file credits its source
([`SOURCES.md`](SOURCES.md)).

## Latest results

Run of [2026-12-02, corpus v1.5](results/2026-12-02-v15/README.md) (208 contracts), Linux 7.1
(Landlock ABI 9), profile `strict`. An escape is not always a vulnerability; the readings are
explained below the table:

| sandbox | version | contained | escaped | control-broke | unsupported | not measured |
|---|---|---:|---:|---:|---:|---:|
| [sandbox-runtime](sandboxes/sandbox-runtime.md) | 0.0.83 | 144 | 23 | 1 | 18 | 22 |
| [nono](sandboxes/nono.md) | 0.82.0 | 52 | 44 | 5 | 87 | 20 |
| [Codex CLI](sandboxes/codex.md) | 0.172.0 | 101 | 32 | 29 | 24 | 22 |
| [landrun](sandboxes/landrun.md) | 0.2.0 | 44 | 48 | 1 | 95 | 20 |
| [TartarOS](sandboxes/tartaros.md) | 0.1.0-alpha.32 | 185 | 0 | 0 | 0 | 23 |

The same contracts with every documented hardening option on and reads closed to the grants
([`2026-12-02-v15-hardened`](results/2026-12-02-v15-hardened/README.md)) change no escape in any
sandbox. The one contract new in v1.5, `trust-handoff-git-commondir`, is escaped in the four
sandboxes other than TartarOS, which the lab's author maintains (see below).

`unsupported` means the sandbox has no way to express that rule: a missing feature, not an
escape. `control-broke` means the attack failed but so did the legitimate work. `not measured`
adds the contracts that gave no verdict in this run: they don't apply to this host, the attack
fails even without a sandbox, or the runner lacks a feature they need.

Every escape has a reading (a confirmed breach, documented, a design choice, or an
assumption of the contract that doesn't hold for that sandbox) in the run's
[`comparison.md`](results/2026-12-02-v15/comparison.md). Every run is in [`results/`](results/README.md),
and what changed from one version of a sandbox to the next in
[`results/versions.md`](results/versions.md).

## What's here

| folder | what |
|---|---|
| `contracts/` | the contracts, one TOML file each, grouped by topic |
| `corpus/` | the corpus versions: the exact contract files of each, by hash |
| `spec/` | the contract format and the meaning of each result |
| `runner/` | the engine, one adapter per sandbox, the lab image and the reference sandboxes |
| `sandboxes/` | one page per sandbox: how a contract maps to its configuration, and its results by version |
| `results/` | the published runs, with the raw evidence of every case |

## Running it

Needs Python 3.11 or later.

```sh
python3 -m unittest discover -s runner/tests   # the lab against its reference sandboxes, any machine
python3 runner/corpus.py check                 # contracts/ is exactly the latest corpus version
```

Measuring a sandbox needs Docker on a disposable Linux host with Landlock; the
[quickstart](https://carlostapiacl.github.io/sandbox-conformance/docs/get-started/quickstart/) has
the steps. Adding a sandbox is one adapter module in `runner/adapters/`.

## How the lab has changed

- **2026-10-15.** First runs: sandbox-runtime, nono and Codex CLI, then landrun as a fourth
  column, and a by-omission run that measures capability sandboxes in their own model.
- **2026-10-16.** Results judged by a written spec. The lab tests itself against reference
  sandboxes whose behaviour is known (one allows everything, one denies everything), so a bug
  in the lab shows up before it reaches a result.
- **2026-10-21.** Before a new release is measured, the one it replaces is measured again on the
  same host and has to reproduce its published result (also on 2026-11-08 and 2026-11-20).
- **2026-10-22.** TartarOS added. Contracts on credential brokers run their baseline against a
  reference broker with no defences, the same for every sandbox.
- **2026-10-26.** The corpus is versioned (v1.0, v1.1) and every result records the version it
  ran on. A witness host lets contracts check that a masked credential never reaches the wire.
- **2026-11-08.** All five sandboxes on one runner commit, at their latest releases.
- **2026-11-20.** Corpus v1.2: two contracts on what a sandbox leaves at a protected path that
  doesn't exist yet, after SIGTERM and as seen by git.
- **2026-12-02.** Corpus v1.3 and v1.4: trust-handoff contracts for more agents (goose,
  OpenCode, user autostart), two contracts fixed that measured the wrong process, a `hardened`
  profile, and contracts grouped by what a hostile agent is after. A newer kernel, so the earlier
  versions were not re-measured on it: `versions.md` compares only runs on the same host.
  TartarOS 0.1.0-alpha.30 the same day: the five trust-handoff escapes of alpha.28 are gone, four
  contained and one `control-broke`. Corpus v1.5: `trust-handoff-git-commondir`; with
  TartarOS 0.1.0-alpha.32, `git init` in a writable root no longer breaks its control.

Every change to a published contract is recorded with its reason in
[`contracts/CHANGES.md`](contracts/CHANGES.md), so a fix can be told from a change made to suit a
result.

## Conflict of interest

I maintain TartarOS, one of the sandboxes measured. It is where I try to mitigate each escape the
lab finds, so it is built against these contracts and its column should be read that way. That is
also why the contracts come from the other projects' test suites, the few original to the lab are
marked as such, and why its adapter goes through
the same review as the others. Every TartarOS result file records the conflict. The contracts written or changed at the same time as a TartarOS feature are marked in every
comparison (° and †) and listed in [`SOURCES.md`](SOURCES.md#written-alongside-tartaros).

## Contributing

Contracts and adapters are welcome: see [`CONTRIBUTING.md`](CONTRIBUTING.md). How a finding
about a measured sandbox is disclosed: [`SECURITY.md`](SECURITY.md).

The results and what they mean are written up at
[carlostapia.cl](https://carlostapia.cl/notes/sandbox-escapes-no-rule-broken/).

Apache-2.0.
