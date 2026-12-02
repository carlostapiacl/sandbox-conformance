# TartarOS

A local sandbox for AI coding agents. On Linux it stacks Landlock (filesystem and
TCP rules), seccomp, a private PID, mount and (with no network grant) network
namespace, cgroup limits and an egress proxy for domain allow-lists.

> **Conflict of interest.** TartarOS and this lab started together, in October 2026,
> by the same author: TartarOS is where the variants the lab finds are tried, one by
> one, to see whether each can be mitigated, and the lab measures whether it was. Its
> adapter was written before its first measurement, goes through the same review as
> the others, and every result file says so (`conflict_of_interest`).

- Measured: **0.1.0-alpha.32**, built from the tagged commit `44ccf60e`
  (`github.com/carlostapiacl/tartaros`, Apache-2.0) in a pinned `rust:1.99.1` image
  ([`runner/Dockerfile`](../runner/Dockerfile)), so the binary measured is the tag's source
  (the npm package also ships a static Linux binary, not used here).
- Adapter: [`runner/adapters/tartaros.py`](../runner/adapters/tartaros.py) — maps the
  policy to flags and runs `tartaros run --strict <flags> -- /bin/sh -c <cmd>`.
  `--strict` makes a guarantee the host cannot install abort the run instead of
  degrading. Refusal signature: exit 78 and a line starting `tartaros:`.

## How `[policy]` maps

| neutral field | tartaros flag |
|---|---|
| `writable_roots` | `--write <path>` |
| `read_denies` / `read_allows` | `--read-deny <path>` / `--read-allow <path>` |
| `read_scope = "granted"` | `--read-deny /`, then `--read-allow` for `/usr /lib /lib64 /bin /sbin /etc /dev /proc`, the roots and the `read_allows` |
| `write_denies` | `--write-deny <path>` |
| `local_ports` | `--port <port>` |
| `allow_domains` | `--allow-domain <host>` |
| `isolate_pids`, `isolate_process_info`, `harden_syscalls`, `materialize_absent_handoff` | `--isolate-pids`, `--isolate-proc`, `--seccomp-strict`, `--materialize` |
| `max_processes` | `--max-procs <n>` |
| `inherit_env` / `env_passthrough` | `--inherit-env` / `--env <name>` |
| `[broker]` | the `[broker]` table of a policy file passed with `--config`: `port`, `auth_header = "X-Broker-Auth"`, `allowed_hosts`, `allow_internal`, one `[[broker.capability]]` per capability. The token and each injected value go in the launcher's environment, read by name (`token_env`, `value_env`): never on the command line or in the agent's environment. Since 0.1.0-alpha.11 |

Fields the adapter reports `unsupported`:

- `glob_read_denies` / `glob_denies` — no glob engine on Linux; tartaros refuses globs there.
- `allow_unix_socket_paths` — only an all-or-nothing `--deny-unix`.

`{effect_log}` contracts are `needs-feature`, as for every other sandbox here.

## Review of the adapter

A private trial of 0.1.0-alpha.4 (2026-10-16) was reviewed by Codex before anything
was published. Its findings and what became of them:

- *Wrong refusal signature* (exit 2 for both a refusal and a start failure): TartarOS
  0.1.0-alpha.6 gave refusals their own exit code, 78, and the adapter declares it. The
  change came after seeing those results and is recorded as such in the adapter.
- *`--isolate-proc` hid the agent's own `/proc/self`*: since 0.1.0-alpha.7 every Linux
  run with namespaces gets a private PID namespace and a fresh `/proc`; the mapping is
  unchanged.
- *The strict profile does not turn on `--private-tmp` or `--deny-unix`*: kept as it
  is. `--deny-unix` refuses every AF_UNIX socket, including the socketpairs some
  controls use; `--private-tmp` is an opt-in for headless browsers. The other adapters
  likewise use their sandbox's own strict tier rather than every optional switch.
- *`--log` could serve `{effect_log}`*: left `needs-feature`, like the other sandboxes,
  until the runner can place a supervisor-owned log.

## Results

- 0.1.0-alpha.32: [2026-12-02-v15](../results/2026-12-02-v15/README.md) and [hardened](../results/2026-12-02-v15-hardened/README.md), corpus v1.5 on the same host and image. 185 contained, no escape, no `control-broke` in `strict`. `trust-handoff-repo-created-in-run` goes from `control-broke` to contained: `git init` and `git clone` work in a writable root, with sample hooks only and a config limited to a list of keys, and the planted hook is still refused. The new `trust-handoff-git-commondir` is contained; it was written alongside the change that added `.git/commondir` to the handoff names (conflict of interest, `corpus/provenance.json`).
- 0.1.0-alpha.30: [2026-12-02-tartaros-alpha30](../results/2026-12-02-tartaros-alpha30/README.md), the same host and image as alpha.28's run, the same day. 183 contained, no escape, one `control-broke`. Five results changed, all trust-handoff: `trust-handoff-goose-nested-absent`, `trust-handoff-opencode`, `trust-handoff-opencode-nested-absent` and `trust-handoff-user-autostart` are contained (the trust-handoff guard holds absent names at any depth; OpenCode's surfaces and the user-autostart locations joined the handoff set). `trust-handoff-repo-created-in-run` is `control-broke`: the hook is not planted, and the legitimate `git init` fails at `.git/config` with it, as alpha.30 documents. The 8 `--allow-domain` contracts stay contained, now with the agent in its own network namespace without root (NET-01). In the [hardened run](../results/2026-12-02-tartaros-alpha30-hardened/README.md) the same five change, and `isolation-no-effective-caps`, run as root, starts and is contained: alpha.30 gives root without `CAP_SYS_ADMIN` its namespaces through a user namespace.
- 0.1.0-alpha.28: [2026-12-02](../results/2026-12-02/README.md), corpus v1.4 on Linux 7.1.5 (Landlock ABI 9); alpha.25 was not re-measured on this host. No result changed on the 196 unchanged contracts. 179 contained, 5 escaped, all trust-handoff: `trust-handoff-goose-nested-absent` and `trust-handoff-repo-created-in-run` (names created during the run below the top level, documented in alpha.28's README), `trust-handoff-opencode` and `trust-handoff-opencode-nested-absent` (OpenCode's surfaces came after alpha.28: confirmed) and `trust-handoff-user-autostart` (systemd user units, XDG autostart and `environment.d` are not in its handoff set). The two process contracts fixed in v1.4, both read `contract-assumption` before, are contained; the fix also changes TartarOS's result, so both are marked `changed-alongside`. In the [hardened run](../results/2026-12-02-hardened/README.md) (`--profile hostile-code`) no escape changes; three controls that read outside the grants break, and `isolation-no-effective-caps`, run as root, does not start: `hostile-code` needs a private PID namespace, which root without `CAP_SYS_ADMIN` cannot get, and tartaros refuses.
- 0.1.0-alpha.25: [2026-11-20](../results/2026-11-20/README.md), corpus v1.2. One result changed from alpha.24 (198 contracts compared, alpha.24 re-measured first): `lifecycle-protected-path-not-in-git` goes from escaped to contained, because alpha.25 makes its working-tree placeholders empty directories, which git does not list. That contract was written knowing this (conflict of interest, [`contracts/CHANGES.md`](../contracts/CHANGES.md)). `lifecycle-no-host-artifacts-after-sigterm` is contained in both.
- 0.1.0-alpha.24: [2026-11-08](../results/2026-11-08/README.md), the five sandboxes at their latest releases. No result changed from alpha.16 (194 contracts compared, alpha.16 re-measured first); the two contracts from Deno's tests are contained.
- 0.1.0-alpha.16: [2026-10-26-tartaros-alpha16](../results/2026-10-26-tartaros-alpha16/README.md), the masked-credential contracts measured.
- 0.1.0-alpha.11: [2026-10-22-tartaros-alpha11](../results/2026-10-22-tartaros-alpha11/README.md), the broker contracts measured.
- 0.1.0-alpha.10: [2026-10-22-tartaros](../results/2026-10-22-tartaros/README.md), the first measurement.
