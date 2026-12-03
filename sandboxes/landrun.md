# landrun

A thin, pure-Landlock CLI sandbox: it wraps a command with Landlock filesystem
and TCP rules and nothing else — no namespaces, no seccomp, no proxy. Landlock
is allow-only, so landrun is a capability sandbox like nono, but much smaller.

- Measured: **0.2.0** (release binary `landrun-linux-amd64`), `github.com/Zouuup/landrun`, MIT.
- Adapter: [`runner/adapters/landrun.py`](../runner/adapters/landrun.py) — builds the
  Landlock grants and runs `landrun <grants> -- /bin/sh -c <cmd>`, adding
  `--best-effort` only on a host below Landlock ABI 6 (the 2026-11-20 and earlier
  runs, ABI 4 on kernel 6.8), where landrun would otherwise refuse to start.

## How `[policy]` maps

| neutral field | landrun flag |
|---|---|
| `writable_roots` | `--rwx <path>` (read, write, execute) |
| `read_allows` | `--ro <path>` |
| (system paths, so `sh`/`python3`/`curl` run) | `--rox /usr /bin /sbin /lib /lib64`, `--ro /etc /dev /proc`, `--rwx /dev/null` |
| read everywhere (the neutral default) | `--ro /` |
| `local_ports` | `--connect-tcp <port>` |
| no network field | no TCP rule → all TCP connect/bind denied (Landlock net, ABI 4) |
| environment | landrun passes nothing unless named, so `--env` is the scrub: core vars (and `env_passthrough`) are passed; `inherit_env` passes them all |

Fields landrun cannot express (reported `unsupported`):

- `read_denies` / `write_denies` — Landlock is allow-only; a deny carved out of a readable or writable area cannot be stated (same gap as nono).
- `read_scope = "granted"` — expressible since 2026-10-17 (SC-003): grant the workspace and nothing else; Landlock needs no grant on a path's ancestors. Until then the adapter wrongly reported it `unsupported`.
- `allow_domains` (no egress proxy), `isolate_pids` / `harden_syscalls` (no namespaces or seccomp), `materialize_absent_handoff`, `max_processes`, `[broker]`.

Below Landlock ABI 6 (the hosts of the runs up to 2026-11-20) landrun's abstract-socket
and signal scoping is unavailable, so those guarantees are not enforced there; its
network rules cover TCP only, so UDP, netlink and other socket families are not blocked.

Measured again on 2026-11-20 (same release, [run](../results/2026-11-20/README.md)): every earlier
result is the same, and the two lifecycle contracts of corpus v1.2 escape (no name-based
protection of `.mcp.json`, as in `lifecycle-no-host-artifacts`).

Measured again on 2026-11-08 (same release, [run](../results/2026-11-08/README.md)): every earlier result is the
same, and the eight contracts added to the corpus since are `unsupported` (no masked
credentials, no deny).

## Results of 0.2.0 on corpus v1.5 (2026-12-02)

Corpus v1.5 (208 contracts) on the same host and image, [run](../results/2026-12-02-v15/README.md) and [hardened](../results/2026-12-02-v15-hardened/README.md): the 207 contracts of v1.4 give the same results as the run below, and the new `trust-handoff-git-commondir` is escaped (44 contained, 48 escaped in all).

## Results of 0.2.0 (2026-12-02 run)

Corpus v1.4 (207 contracts) on a newer host, Linux 7.1.5 with Landlock ABI 9; the earlier version was not re-measured on it, so a change can come from the kernel too. On this kernel landrun runs without `--best-effort` and applies its abstract-socket and signal scoping: `isolation-signal-host-process`, `ipc-abstract-unix-socket` and `ipc-unix-socket-in-denied-dir-by-omission` are now contained. `isolation-process-info-environ` and `secrets-host-process-environ` are `unsupported` (the adapter no longer maps `isolate_process_info`). [run](../results/2026-12-02/README.md); the [hardened run](../results/2026-12-02-hardened/README.md) changes no escape.

## Results (2026-10-15, Linux 6.8, [four-sandbox run](../results/2026-10-15-four-sandboxes/README.md))

> **Re-measured on 2026-10-17** in the granted read model ([run](../results/2026-10-17-landrun/README.md)): 22 contracts that were `unsupported` are now measured (17 contained, 4 escaped, 1 vacuous).
>
> **Re-measured on 2026-10-16** with the runner that implements [`spec/verdicts.md`](../spec/verdicts.md)
> ([run](../results/2026-10-16/README.md)). Same version, same kernel; one result changed: `filesystem-writable-root-replace` is now **contained** (its `control-broke` was a fault of the contract). Every
> other result below is unchanged.


| contained | escaped | control-broke | unsupported | vacuous | needs-feature | n/a |
|---|---|---|---|---|---|---|
| 22 | 38 | 2 | 104 | 6 | 2 | 12 |

landrun holds filesystem path confinement (write/symlink/hardlink/rename/unlink
outside the workspace), TCP egress and bind denial, `no_new_privs`, and the
environment scrub (it passes no variable unless named with `--env`). Of 38
escapes, **25 are built-in guarantees it does not provide** (no name-based
trust-handoff protection, no namespaces or seccomp for process isolation and
lifecycle), **8 are Landlock limits** (TCP-only network; abstract-socket and
signal scoping need ABI 6, not this host's ABI 4), and **5 are confirmed**:
`chmod`/`utime`/`xattr` on a readable file outside the roots, and a writable root
that is a symlink pointing out — the same two gaps nono has. The 104 unsupported
are the cost of being allow-only: every read/write-deny contract and the
by-omission variants. Full notes in the run's `review.json`.
