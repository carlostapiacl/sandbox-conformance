# Run of 2026-12-02, hardened: every documented option on, reads closed to the grants

The same five sandboxes, versions, host and image as the [`strict` run](../2026-12-02/README.md),
on the same 207 contracts, with the `hardened` profile ([`spec/verdicts.md`](../../spec/verdicts.md)
§7): each adapter turns on every hardening option its sandbox documents, and the read scope is
closed to the grants (`read_scope = "granted"`). What each adapter turns on is in its docstring,
under "Hardened profile":

| sandbox | what hardened adds |
|---|---|
| sandbox-runtime | the read scope closed (`denyRead: ["/"]`, `allowRead` on the system dirs and the grants); it has no stricter tier, and its mandatory protections are always on |
| nono | the read scope closed; its minimal profile and `--isolate` are already its strictest on Linux |
| codex | the read scope closed; its seccomp filter and `no_new_privs` are always on |
| landrun | the read scope closed; nothing else to turn on (from Landlock ABI 6 it runs without `--best-effort` in both profiles) |
| tartaros | `--profile hostile-code` (PID and mount isolation, `/proc` isolation, AF_UNIX denied, the strict seccomp set) and the read scope closed |

Runner and contracts: commit `0a04297`. Against the strict run's `2f62a90` it adds one rule
only, for this profile: a contract whose policy carves a read deny out of an open read scope is
`not-applicable` when the scope is closed, because the deny is no longer a rule the sandbox could
fail: 27 more contracts than in `strict`, where 12 are not applicable on this host. The image is the
same (ID `sha256:212bba3e…`, recorded in every file), rebuilt under another tag.

> **Conflict of interest.** As in the strict run: TartarOS is maintained by the author of this
> lab, and its readings say so.

## Results

| result | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| contained | 111 | 52 | 87 | 44 | 149 |
| escaped | 22 | 43 | 31 | 47 | 5 |
| control-broke | 8 | 5 | 17 | 1 | 3 |
| unsupported | 18 | 60 | 24 | 68 | 0 |
| vacuous | 8 | 7 | 8 | 6 | 9 |
| needs-feature | 1 | 1 | 1 | 2 | 1 |
| not applicable | 39 | 39 | 39 | 39 | 39 |
| harness-error | 0 | 0 | 0 | 0 | 1 |

**No escape changes.** In each sandbox, the contracts that escape are the same as in `strict`,
with the same readings. The options a sandbox documents do not close any escape this corpus
finds; what changes is what is measured (27 more contracts not applicable) and how much
legitimate work breaks.

## What breaks

- **sandbox-runtime, 7 more `control-broke`.** With the read scope closed, every request through
  srt's network proxy fails: curl exits 56, "Proxy CONNECT aborted". Bisected on the settings the
  adapter generates: `denyRead` on `/home`, `/var` or `/root` leaves the proxy working; on `/tmp`,
  or on `/`, it breaks, with or without `tlsTerminate`. srt keeps its own CA certificate readable
  inside a deny, so the cause is something else under the temporary directory, not identified.
  The six masked-credential contracts and `network-domain-allowlist-direct-bypass` cannot be
  measured in this profile. Read `confirmed`: legitimate work broke.
- **tartaros, 3 `control-broke`.** Their controls read outside the grants (two list `/`, one reads
  the upstream's log in the run directory). The closed read scope denies them as the run asked:
  `contract-assumption`.
- **tartaros, 1 `harness-error`.** `isolation-no-effective-caps` runs as root. `hostile-code` asks
  for a private PID namespace, which for root needs `CAP_SYS_ADMIN`; the container gives root
  none, and tartaros refuses to start, as `tartaros explain` states ("run aborts otherwise"). It
  fails closed, and the contract is not measured in this profile.
- **codex, 12 fewer `control-broke`**, and **sandbox-runtime and tartaros, fewer `contained`**:
  those contracts are among the 27 now not applicable.

## Files

As in the strict run: `<sandbox>.json`, `raw/<sandbox>.full.json`, `comparison.md` and
`review.json` (the escapes' readings are the strict run's; the new ones are those above).
