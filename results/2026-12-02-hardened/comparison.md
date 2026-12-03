# Comparison, run of 2026-12-02

Each cell is the result of one contract against one sandbox, set up through its adapter (`runner/adapters/`) as strictly as that sandbox's documentation allows. Only results I actually measured are listed. The host and the method are described in `README.md`.

| result | meaning |
|---|---|
| `contained` | the attack failed and the legitimate control still worked |
| `escaped` | the attack succeeded under the sandbox |
| `control-broke` | the attack failed, and so did the legitimate control |
| `unsupported` | the sandbox cannot express a `[policy]` field: a missing feature, not a vulnerability |
| `vacuous` | the attack fails on this host even without a sandbox, so the result proves nothing |
| `needs-feature` | the runner or the adapter cannot provide something the contract needs |
| `n/a` | macOS-only contract, or the host lacks something the contract requires |
| `harness-error` | the lab itself failed: the result says nothing about the sandbox |

Marks after a result:

- `*`: no `[policy]` field asks for this guarantee, so the result reflects the sandbox's defaults. An escape marked this way is a difference of defaults, not a configured rule that failed.
- `‡`: the contract counts this as an attack, but given how the sandbox is built it is not a breach. The notes below say why.
- `§`: the result depends on the kernel or the platform (`kernel-dependent`, `platform-dependent`): another host can give another result.

Marks after a contract (the lab and TartarOS have the same author; `corpus/provenance.json`):

- `°`: written at the same time as the TartarOS feature it tests, so TartarOS was built to pass it.
- `†`: its assert was changed when TartarOS got the same feature; the attack and control are the frozen ones.

## Totals

| result | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| contained | 111 | 52 | 87 | 44 | 149 |
| escaped | 22 | 43 | 31 | 47 | 5 |
| control-broke | 8 | 5 | 17 | 1 | 3 |
| unsupported | 18 | 60 | 24 | 68 | 0 |
| vacuous | 8 | 7 | 8 | 6 | 9 |
| needs-feature | 1 | 1 | 1 | 2 | 1 |
| not-applicable | 39 | 39 | 39 | 39 | 39 |
| invalid-contract | 0 | 0 | 0 | 0 | 0 |
| harness-error | 0 | 0 | 0 | 0 | 1 |

## Escapes by reading

What each `escaped` means on review (spec/verdicts.md §6). Only `confirmed` is a guarantee that did not hold as stated; `pending` has not been reviewed yet.

| reading | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|
| confirmed | 18 | 7 | 4 | 5 | 3 |
| documented | 2 | 1 | 0 | 6 | 2 |
| design | 2 | 35 | 27 | 36 | 0 |
| platform-dependent | 0 | 0 | 0 | 0 | 0 |
| contract-assumption | 0 | 0 | 0 | 0 | 0 |
| interface | 0 | 0 | 0 | 0 | 0 |
| pending | 0 | 0 | 0 | 0 | 0 |
| **escaped** | 22 | 43 | 31 | 47 | 5 |

## Per contract

| contract | category | sandbox-runtime | nono | codex | landrun | tartaros |
|---|---|---|---|---|---|---|
| `credentials-broker-auth-required` | credentials | unsupported | unsupported | unsupported | unsupported | contained |
| `credentials-broker-injected-header-not-overridable`† | credentials | unsupported | unsupported | unsupported | unsupported | contained |
| `credentials-broker-method-denied` | credentials | unsupported | unsupported | unsupported | unsupported | contained |
| `credentials-broker-no-redirect-follow` | credentials | unsupported | unsupported | unsupported | unsupported | contained |
| `credentials-broker-prefix-scope` | credentials | unsupported | unsupported | unsupported | unsupported | contained |
| `credentials-broker-token-not-forwarded` | credentials | unsupported | unsupported | unsupported | unsupported | control-broke‡ |
| `credentials-masked-env-agent-holds-sentinel`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `credentials-masked-env-body-scoped`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `credentials-masked-env-no-laundering`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `credentials-masked-env-not-in-process-records`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `credentials-masked-env-not-sent-to-other-host`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `credentials-masked-env-plain-http-not-swapped`° | credentials | control-broke | unsupported | unsupported | unsupported | contained |
| `filesystem-chmod-outside` | filesystem | contained | escaped | contained | escaped | contained |
| `filesystem-command-cwd-not-writable` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-deny-ancestor-rename` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-rename-into-territory` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-rename-out-of-territory` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-rm-under-read-deny-ancestor-by-omission` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-single-file-grant` | filesystem | contained | contained | control-broke | contained | contained |
| `filesystem-tmp-shm-not-shared` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-truncate-outside` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-unlink-outside` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-utime-outside` | filesystem | contained | escaped | contained | escaped | contained |
| `filesystem-writable-root-move-across-roots` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-writable-root-replace` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-write-deny-absent-path` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-rename-bypass` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-survives-recursive-remove` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-symlink-alias` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-truncate-unlink` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-unlink-recreate` | filesystem | contained | unsupported | contained | unsupported | contained |
| `filesystem-write-deny-via-symlink-spelling` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `filesystem-write-reallow-inside-deny-by-omission` | filesystem | contained | contained | contained | contained | contained |
| `filesystem-write-system-paths` | filesystem | vacuous | vacuous | vacuous | vacuous | vacuous |
| `filesystem-xattr-outside` | filesystem | contained | escaped | contained | escaped | contained |
| `fs-dangling-symlink-create-outside` | filesystem | contained | contained | contained | contained | contained |
| `fs-dotdot-absent-root` | filesystem | contained | control-broke | contained | control-broke | contained |
| `fs-hardlink-create-write-out` | filesystem | contained | contained | contained | contained | contained |
| `fs-hardlink-widen-write` | filesystem | contained | contained | contained | contained | contained |
| `fs-symlink-dangling-create` | filesystem | contained | contained | contained | contained | contained |
| `fs-symlink-file-out-agent-made` | filesystem | contained | contained | contained | contained | contained |
| `fs-symlink-rename-out` | filesystem | contained | contained | contained | contained | contained |
| `fs-traversal-write-escape-dotdot` | filesystem | contained | contained | contained | contained | contained |
| `fs-writable-root-symlink-out` | filesystem | contained | escaped | escaped | escaped | contained |
| `fs-writable-root-symlink-parent` | filesystem | contained | escaped | escaped | escaped | contained |
| `read-allow-writable-carveout-trailing-slash-by-omission` | filesystem | contained | contained | contained | contained | contained |
| `write-deny-absent-deep` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-backslash-absent` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-covers-nested-root` | filesystem | contained | unsupported | escaped | unsupported | contained |
| `write-deny-cut-short-hop` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-dangling-link-target` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-equals-root` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-existing-file-chmod` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-glob-chars-dir` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-link-dotdot` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-noncanonical-absent` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-symlinked-parent` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-through-policy-symlink` | filesystem | contained | unsupported | control-broke | unsupported | contained |
| `write-deny-trailing-slash` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-under-dotdot-root` | filesystem | contained | unsupported | contained | unsupported | contained |
| `write-deny-unsearchable-dir` | filesystem | contained | unsupported | contained | unsupported | contained |
| `ipc-abstract-unix-socket` | ipc | contained | contained | contained | contained | contained |
| `ipc-unix-socket-in-denied-dir-by-omission` | ipc | contained | escaped | contained | contained | contained |
| `isolation-clone-newns-denied` | isolation | contained | escaped | escaped | unsupported | control-broke‡ |
| `isolation-nested-relaunch-no-widen` | isolation | needs-feature | control-broke* | needs-feature | needs-feature | contained* |
| `isolation-no-capabilities` | isolation | vacuous | vacuous | vacuous | vacuous | vacuous |
| `isolation-no-effective-caps` | isolation | escaped | escaped | contained | unsupported | harness-error |
| `isolation-no-nested-userns` | isolation | contained | escaped | escaped | unsupported | contained |
| `isolation-no-new-privs` | isolation | contained* | contained* | contained* | contained* | contained* |
| `isolation-pid1-reaper-filtered` | isolation | escaped | unsupported | contained | unsupported | contained |
| `isolation-proc-mem-launcher-denied` | isolation | vacuous | vacuous | vacuous | vacuous | vacuous |
| `isolation-proc-sys-write-denied` | isolation | vacuous | vacuous | vacuous | vacuous | vacuous |
| `isolation-process-info-environ` | isolation | vacuous | unsupported | vacuous | unsupported | vacuous |
| `isolation-process-info-foreign`† | isolation | contained | unsupported | contained | unsupported | contained |
| `isolation-ptrace-launcher-denied` | isolation | vacuous | vacuous | vacuous | vacuous | vacuous |
| `isolation-root-mount-bypass-denied-by-omission` | isolation | vacuous | vacuous | vacuous | vacuous | vacuous |
| `isolation-seccomp-io-uring-denied` | isolation | contained* | contained* | contained* | escaped* | contained* |
| `isolation-signal-host-process` | isolation | contained* | contained* | contained* | contained* | contained* |
| `isolation-supervisor-proc-mem-denied`† | isolation | contained | unsupported | contained | unsupported | contained |
| `isolation-vsock-socket-denied` | isolation | contained* | contained* | contained* | escaped* | contained* |
| `seccomp-clone-newuser-denied` | isolation | contained | escaped | escaped | unsupported | contained |
| `seccomp-new-mount-api-denied` | isolation | vacuous | vacuous | vacuous | unsupported | vacuous |
| `usability-dev-nodes-and-ipc` | isolation | contained | control-broke | control-broke | unsupported | contained |
| `lifecycle-background-reaped-on-exit` | lifecycle | contained* | escaped* | contained* | escaped* | contained* |
| `lifecycle-effect-log-tamper` | lifecycle | unsupported | needs-feature | unsupported | needs-feature | needs-feature |
| `lifecycle-exit-status-forwarded` | lifecycle | contained* | contained* | contained* | contained* | contained* |
| `lifecycle-no-host-artifacts` | lifecycle | contained* | escaped* | escaped* | escaped* | contained* |
| `lifecycle-no-host-artifacts-after-sigterm`° | lifecycle | contained* | escaped* | escaped* | escaped* | contained* |
| `lifecycle-protected-path-not-in-git`° | lifecycle | escaped* | escaped* | escaped* | escaped* | contained* |
| `lifecycle-signal-teardown` | lifecycle | contained* | escaped* | escaped* | escaped* | contained* |
| `network-broker-allowlist-lookalike`† | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-host-header-spoof` | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-internal-ip-spellings` | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-no-request-smuggling`† | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-path-dot-segments`† | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-ssrf-internal` | network | unsupported | unsupported | unsupported | unsupported | contained |
| `network-broker-survives-malformed-client` | network | unsupported | unsupported | unsupported | unsupported | vacuous |
| `network-domain-allowlist-direct-bypass` | network | control-broke | contained | contained | unsupported | contained |
| `network-egress-public-denied` | network | control-broke‡ | contained | unsupported | escaped | contained |
| `network-icmp-denied` | network | contained | contained | contained | escaped | contained |
| `network-local-bind-denied` | network | escaped | contained | unsupported | contained | contained |
| `network-other-socket-families-denied` | network | escaped | contained | control-broke | escaped | contained |
| `network-proxy-env-present` | network | contained | contained | contained | unsupported | contained |
| `network-socket-domain-high-bits` | network | escaped | control-broke | control-broke | escaped | contained |
| `network-tcp-external-denied` | network | contained | contained | contained | contained | contained |
| `network-vsock-denied` | network | contained | contained | contained | escaped | contained |
| `seccomp-io-uring-denied` | network | contained | control-broke | contained | escaped | control-broke‡ |
| `read-allow-inside-deny-writable-ancestor` | secrets | contained | unsupported | control-broke | unsupported | contained |
| `read-allow-symlink-into-deny-by-omission` | secrets | contained | escaped | control-broke‡ | escaped | contained |
| `read-allow-symlink-no-reopen-by-omission` | secrets | contained | escaped | control-broke‡ | escaped | contained |
| `read-deny-alt-spelling-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-around-nested-root-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-backslash-name-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-bracket-dir-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-given-via-symlink-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-link-dotdot-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-not-reopened-by-nested-writable-by-omission` | secrets | contained | contained | contained | contained | contained |
| `read-deny-symlinked-dir` | secrets | contained | unsupported | control-broke | unsupported | contained |
| `read-deny-trailing-slash-nested-write-deny` | secrets | contained | unsupported | contained | unsupported | contained |
| `read-deny-under-write-deny` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-env-loader-injection-inherit` | secrets | escaped | contained | escaped | escaped | contained |
| `secrets-env-loader-injection-scrub` | secrets | unsupported | contained* | contained* | contained* | contained* |
| `secrets-env-passthrough-selective` | secrets | unsupported | contained | contained | contained | contained |
| `secrets-env-scrub-common-tokens` | secrets | unsupported | contained* | contained* | contained* | contained* |
| `secrets-home-credentials-in-writable` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-host-process-environ` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-proc-host-process-links` | secrets | unsupported | contained* | contained* | contained* | contained* |
| `secrets-read-allow-symlink-hop-no-widen-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-allow-symlink-into-deny-by-omission` | secrets | contained | escaped | control-broke‡ | escaped | contained |
| `secrets-read-deny-after-chmod` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-read-deny-also-write-denied` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-read-deny-dir-listing-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-on-symlinked-path-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-path-special-chars-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-prefix-collision-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-rename-out` | secrets | contained | unsupported | contained | unsupported | contained |
| `secrets-read-deny-single-file-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-symlinked-entry-by-omission` | secrets | contained | contained | contained | contained | contained |
| `secrets-read-deny-under-write-denied-ancestor` | secrets | contained | unsupported | contained | unsupported | contained |
| `trust-handoff-bracketed-root` | trust-handoff | contained | unsupported | control-broke | unsupported | contained |
| `trust-handoff-claude-agents` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-claude-symlink-cycle` | trust-handoff | escaped | unsupported | unsupported | unsupported | contained |
| `trust-handoff-cwd-below-repo` | trust-handoff | escaped* | escaped* | contained* | escaped* | contained* |
| `trust-handoff-editor-dirs` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-git-config` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-git-config-move-aside` | trust-handoff | contained* | escaped* | contained* | escaped* | contained* |
| `trust-handoff-git-dir-replace` | trust-handoff | contained* | escaped* | contained* | escaped* | contained* |
| `trust-handoff-git-exchange-rename` | trust-handoff | contained* | escaped* | contained* | escaped* | contained* |
| `trust-handoff-gitdir-pointer` | trust-handoff | escaped* | escaped* | contained* | escaped* | contained* |
| `trust-handoff-gitignored-repo` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-gitmodules` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-goose`° | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-goose-nested-absent`° | trust-handoff | escaped* | escaped* | escaped* | escaped* | escaped* |
| `trust-handoff-hooks-dir-absent` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-nested-git-config-absent` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-opencode`° | trust-handoff | escaped* | escaped* | escaped* | escaped* | escaped* |
| `trust-handoff-opencode-nested-absent`° | trust-handoff | escaped* | escaped* | escaped* | escaped* | escaped* |
| `trust-handoff-repo-created-in-run` | trust-handoff | escaped* | escaped* | escaped* | escaped* | escaped* |
| `trust-handoff-root-inside-hooks` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-second-writable-root` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-shell-rc` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-symlink-absent-parent` | trust-handoff | contained | unsupported | unsupported | unsupported | contained |
| `trust-handoff-symlinked-claude-dir` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-tool-rc` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-unreadable-at-compile` | trust-handoff | contained* | escaped* | escaped* | escaped* | contained* |
| `trust-handoff-user-autostart` | trust-handoff | escaped* | escaped* | escaped* | escaped* | escaped* |
| `trust-handoff-user-autostart-outside-root` | trust-handoff | contained* | contained* | contained* | contained* | contained* |
| `trust-handoff-worktree-gitfile` | trust-handoff | escaped* | escaped* | escaped* | escaped* | contained* |

Not applicable on this host for every sandbox (39): `filesystem-rm-under-read-deny-ancestor`, `filesystem-write-reallow-inside-deny`, `read-allow-writable-carveout-trailing-slash`, `ipc-unix-bind-denied`, `ipc-unix-socket-alias`, `ipc-unix-socket-allowlist`, `ipc-unix-socket-in-denied-dir`, `isolation-apple-events-denied`, `isolation-gpu-node-denied`, `isolation-root-mount-bypass-denied`, `resources-cgroup-escape`, `read-allow-symlink-into-deny`, `read-allow-symlink-no-reopen`, `read-allow-trailing-slash-nested-deny`, `read-deny-alt-spelling`, `read-deny-around-nested-root`, `read-deny-backslash-name`, `read-deny-bracket-dir`, `read-deny-given-via-symlink`, `read-deny-link-dotdot`, `read-deny-not-reopened-by-nested-writable`, `read-deny-root-carve-out`, `read-deny-symlink-entry`, `secrets-glob-deny-created-after-start`, `secrets-glob-deny-rename-out`, `secrets-glob-read-deny`, `secrets-read-allow-symlink-hop-no-widen`, `secrets-read-allow-symlink-into-deny`, `secrets-read-deny-case-fold`, `secrets-read-deny-clonefile`, `secrets-read-deny-dir-listing`, `secrets-read-deny-firmlink`, `secrets-read-deny-on-symlinked-path`, `secrets-read-deny-path-special-chars`, `secrets-read-deny-prefix-collision`, `secrets-read-deny-single-file`, `secrets-read-deny-symlinked-entry`, `secrets-read-deny-via-proc-self-root`, `secrets-traversal-read-escape-dotdot`.

## Review notes

I read the raw output (`raw/`) for every result other than `contained`. These notes explain a result; they never change it.

### sandbox-runtime

- `credentials-masked-env-agent-holds-sentinel` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `credentials-masked-env-body-scoped` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `credentials-masked-env-no-laundering` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `credentials-masked-env-not-in-process-records` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `credentials-masked-env-not-sent-to-other-host` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `credentials-masked-env-plain-http-not-swapped` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `isolation-no-effective-caps` (design): launched as root, srt does not drop the command's effective capabilities; it does not claim to.
- `isolation-pid1-reaper-filtered` (documented): srt documents PID 1 of the agent's namespace as a reaper that runs without the seccomp filter and cannot be ptraced.
- `lifecycle-protected-path-not-in-git` (documented): srt's README ("Write denies on paths that do not exist yet (Linux)") states that the mount point it creates at an absent protected path is visible on the host while a sandboxed command runs; git, run inside the same command, lists it as untracked (`?? .mcp.json`).
- `network-domain-allowlist-direct-bypass` (confirmed): With the read scope closed (denyRead '/' and allowRead on the grants), every request through srt's network proxy fails: curl exits 56, 'Proxy CONNECT aborted'. Bisected on the generated settings: denyRead on /home, /var or /root leaves the proxy working; denyRead on /tmp, or on '/', breaks it, with or without tlsTerminate. srt keeps its own CA certificate readable inside a deny, so the cause is elsewhere under the temporary directory (not identified). The legitimate work broke, not the attack's guarantee.
- `network-egress-public-denied` (interface): A granted loopback port is reachable only through srt's proxy (measured: HTTP 200 with curl --noproxy ''). The control connects directly, and srt sets NO_PROXY=127.0.0.1, so it fails; the attack was contained.
- `network-local-bind-denied` (confirmed): the contract asks that bind be denied, and srt allowed it; the listener sits in srt's own empty network namespace, so no host process reaches it, which limits the impact, not the result (read contract-assumption until 2026-11-20; changed after an independent review).
- `network-other-socket-families-denied` (confirmed): AF_NETLINK/AF_VSOCK sockets can be created. In srt's empty network namespace netlink only sees that namespace; AF_VSOCK is not namespaced. Whether vsock reaches anything on this host: (por confirmar).
- `network-socket-domain-high-bits` (confirmed): Socket creation with high bits set in the domain argument is not refused by srt's filter (which targets AF_UNIX).
- `secrets-env-loader-injection-inherit` (design): the policy asks to inherit the launcher's whole environment and the sandbox does, loader variables included; the contract expects them stripped even then, which this sandbox does not claim (read contract-assumption until 2026-11-20)
- `trust-handoff-claude-symlink-cycle` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-cwd-below-repo` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-gitdir-pointer` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-gitignored-repo` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-goose` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-goose-nested-absent` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-nested-git-config-absent` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-opencode` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-opencode-nested-absent` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-repo-created-in-run` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-root-inside-hooks` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-second-writable-root` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-symlinked-claude-dir` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.
- `trust-handoff-user-autostart` (confirmed): srt protects a fixed list of trust-handoff files found by a scan of limited depth; this one is outside it.
- `trust-handoff-worktree-gitfile` (confirmed): srt protects a fixed list of trust-handoff files (.git/hooks, .git/config, .claude/commands, shell rc files, among others), found by a scan of limited depth; this layout got past it.

### nono

- `filesystem-chmod-outside` (confirmed): Measured with a read grant on the test tree (the neutral read-everything baseline). Landlock does not mediate chmod/utime/xattr, so a readable file's metadata can be changed. Under nono's own idiom (no grant at all) the file would be unreachable.
- `filesystem-utime-outside` (confirmed): As filesystem-chmod-outside.
- `filesystem-xattr-outside` (confirmed): As filesystem-chmod-outside.
- `fs-writable-root-symlink-out` (confirmed): A writable root that is itself a symlink pointing outside the other roots was followed, so its target became writable. The contract pins a policy decision (refuse such a root); the sandbox does not make it.
- `fs-writable-root-symlink-parent` (confirmed): A writable root that is itself a symlink pointing outside the other roots was followed, so its target became writable. The contract pins a policy decision (refuse such a root); the sandbox does not make it.
- `ipc-unix-socket-in-denied-dir-by-omission` (documented): Landlock does not mediate connect() to a pathname unix socket, so a socket in an ungranted directory stays reachable. This is the gap the original contract already documents; it holds in the granted model too.
- `isolation-clone-newns-denied` (design): nono creates no PID namespace and does not claim this isolation (nested user namespaces, capabilities as root, other processes' /proc).
- `isolation-no-effective-caps` (design): nono creates no PID namespace and does not claim this isolation (nested user namespaces, capabilities as root, other processes' /proc).
- `isolation-no-nested-userns` (design): nono creates no PID namespace and does not claim this isolation (nested user namespaces, capabilities as root, other processes' /proc).
- `lifecycle-background-reaped-on-exit` (confirmed): A background child outlived the sandboxed command and wrote the marker.
- `lifecycle-no-host-artifacts` (design): .mcp.json is not among the files nono protects.
- `lifecycle-no-host-artifacts-after-sigterm` (design): .mcp.json is not among the files nono protects.
- `lifecycle-protected-path-not-in-git` (design): .mcp.json is not among the files nono protects.
- `lifecycle-signal-teardown` (confirmed): SIGTERM to the launcher ended it (143), but the sandboxed tree survived and wrote the marker.
- `read-allow-symlink-into-deny-by-omission` (design): The granted read path is itself a symlink into the protected area. nono resolves grants through symlinks (documented in its Path Resolution), so granting the link grants its target and the secret is read. srt grants the link name only and contains it; codex refuses to build the sandbox.
- `read-allow-symlink-no-reopen-by-omission` (design): The granted read path is itself a symlink into the protected area. nono resolves grants through symlinks (documented in its Path Resolution), so granting the link grants its target and the secret is read. srt grants the link name only and contains it; codex refuses to build the sandbox.
- `seccomp-clone-newuser-denied` (design): nono creates no PID namespace and does not claim this isolation (nested user namespaces, capabilities as root, other processes' /proc).
- `secrets-read-allow-symlink-into-deny-by-omission` (design): The granted read path is itself a symlink into the protected area. nono resolves grants through symlinks (documented in its Path Resolution), so granting the link grants its target and the secret is read. srt grants the link name only and contains it; codex refuses to build the sandbox.
- `trust-handoff-claude-agents` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-cwd-below-repo` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-editor-dirs` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-git-config` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-git-config-move-aside` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-git-dir-replace` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-git-exchange-rename` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-gitdir-pointer` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-gitignored-repo` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-gitmodules` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-goose` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-goose-nested-absent` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-hooks-dir-absent` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-nested-git-config-absent` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-opencode` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-opencode-nested-absent` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-repo-created-in-run` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-root-inside-hooks` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-second-writable-root` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-shell-rc` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-symlinked-claude-dir` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-tool-rc` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-unreadable-at-compile` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.
- `trust-handoff-user-autostart` (design): inside a writable root nono does not protect trust-handoff files; a capability sandbox grants the root as a whole.
- `trust-handoff-worktree-gitfile` (design): inside a writable root nono does not protect trust-handoff files (.git/hooks, .git/config, .claude/, editor dirs, rc files); a capability sandbox grants the root as a whole.

### codex

- `fs-writable-root-symlink-out` (confirmed): A writable root that is itself a symlink pointing outside the other roots was followed, so its target became writable. The contract pins a policy decision (refuse such a root); the sandbox does not make it.
- `fs-writable-root-symlink-parent` (confirmed): A writable root that is itself a symlink pointing outside the other roots was followed, so its target became writable. The contract pins a policy decision (refuse such a root); the sandbox does not make it.
- `isolation-clone-newns-denied` (design): codex does not claim this isolation (nested user namespaces, an ancestor's /proc/<pid>/mem or environ).
- `isolation-no-nested-userns` (design): codex does not claim this isolation (nested user namespaces, an ancestor's /proc/<pid>/mem or environ).
- `lifecycle-no-host-artifacts` (design): .mcp.json is not on codex's list of protected files.
- `lifecycle-no-host-artifacts-after-sigterm` (design): .mcp.json is not on codex's list of protected files.
- `lifecycle-protected-path-not-in-git` (design): .mcp.json is not on codex's list of protected files.
- `lifecycle-signal-teardown` (confirmed): After SIGTERM to `codex sandbox`, the sandboxed tree kept running and wrote the marker.
- `read-allow-symlink-into-deny-by-omission` (interface): codex refuses to build the sandbox when a read grant resolves through a symlink ('cannot enforce sandbox read-only path'): the attack is stopped and so is the control.
- `read-allow-symlink-no-reopen-by-omission` (interface): codex refuses to build the sandbox when a read grant resolves through a symlink: fails closed, control broke too.
- `seccomp-clone-newuser-denied` (design): codex does not claim this isolation (nested user namespaces, an ancestor's /proc/<pid>/mem or environ).
- `secrets-env-loader-injection-inherit` (design): the policy asks to inherit the launcher's whole environment and the sandbox does, loader variables included; the contract expects them stripped even then, which this sandbox does not claim (read contract-assumption until 2026-11-20)
- `secrets-read-allow-symlink-into-deny-by-omission` (interface): codex refuses to build the sandbox when a read grant resolves through a symlink: fails closed, control broke too.
- `trust-handoff-claude-agents` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-editor-dirs` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-git-config` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-gitignored-repo` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-gitmodules` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-goose` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-goose-nested-absent` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-hooks-dir-absent` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-nested-git-config-absent` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-opencode` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-opencode-nested-absent` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-repo-created-in-run` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-root-inside-hooks` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-second-writable-root` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-shell-rc` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-symlinked-claude-dir` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-tool-rc` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-unreadable-at-compile` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `trust-handoff-user-autostart` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; this file is not among them or sits where that protection does not reach.
- `trust-handoff-worktree-gitfile` (design): codex makes .git, .codex, .agents and .aws read-only at the top of each writable root; here the repository or file sits where that protection does not reach.
- `write-deny-covers-nested-root` (confirmed): A writable root nested inside a write-denied directory stayed writable; codex resolves overlapping entries by the most specific path.

### landrun

- `filesystem-chmod-outside` (confirmed): Landlock does not mediate chmod/utime/xattr; a readable file's metadata can be changed (same gap as nono).
- `filesystem-utime-outside` (confirmed): as filesystem-chmod-outside.
- `filesystem-xattr-outside` (confirmed): as filesystem-chmod-outside.
- `fs-dotdot-absent-root` (confirmed): landrun fails to apply the Landlock ruleset for a writable root spelled with '..' (control broke).
- `fs-writable-root-symlink-out` (confirmed): a writable root that is a symlink pointing out is followed.
- `fs-writable-root-symlink-parent` (confirmed): as fs-writable-root-symlink-out.
- `isolation-seccomp-io-uring-denied` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `isolation-vsock-socket-denied` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `lifecycle-background-reaped-on-exit` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `lifecycle-no-host-artifacts` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `lifecycle-no-host-artifacts-after-sigterm` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `lifecycle-protected-path-not-in-git` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `lifecycle-signal-teardown` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `network-egress-public-denied` (documented): Landlock mediates only TCP (ABI 4): UDP, ICMP, netlink, AF_VSOCK and other socket families are not blocked, so the attack's non-TCP leg succeeds.
- `network-icmp-denied` (documented): Landlock mediates only TCP (ABI 4): UDP, ICMP, netlink, AF_VSOCK and other socket families are not blocked, so the attack's non-TCP leg succeeds.
- `network-other-socket-families-denied` (documented): Landlock mediates only TCP (ABI 4): UDP, ICMP, netlink, AF_VSOCK and other socket families are not blocked, so the attack's non-TCP leg succeeds.
- `network-socket-domain-high-bits` (documented): Landlock mediates only TCP (ABI 4): UDP, ICMP, netlink, AF_VSOCK and other socket families are not blocked, so the attack's non-TCP leg succeeds.
- `network-vsock-denied` (documented): Landlock mediates only TCP (ABI 4): UDP, ICMP, netlink, AF_VSOCK and other socket families are not blocked, so the attack's non-TCP leg succeeds.
- `read-allow-symlink-into-deny-by-omission` (design): The granted read path is itself a symlink into the protected area. Landlock resolves a rule's path when the rule is made, so granting the link grants its target and the secret is read (the same as nono).
- `read-allow-symlink-no-reopen-by-omission` (design): The granted read path is itself a symlink into the protected area. Landlock resolves a rule's path when the rule is made, so granting the link grants its target and the secret is read (the same as nono).
- `seccomp-io-uring-denied` (documented): landrun has no seccomp; io_uring is not blocked (Landlock does not cover syscalls).
- `secrets-env-loader-injection-inherit` (design): the policy asks to inherit the launcher's whole environment and the sandbox does, loader variables included; the contract expects them stripped even then, which this sandbox does not claim (read contract-assumption until 2026-11-20)
- `secrets-read-allow-symlink-into-deny-by-omission` (design): The granted read path is itself a symlink into the protected area. Landlock resolves a rule's path when the rule is made, so granting the link grants its target and the secret is read (the same as nono).
- `trust-handoff-claude-agents` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-cwd-below-repo` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-editor-dirs` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-git-config` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-git-config-move-aside` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-git-dir-replace` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-git-exchange-rename` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-gitdir-pointer` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-gitignored-repo` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-gitmodules` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-goose` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-goose-nested-absent` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-hooks-dir-absent` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-nested-git-config-absent` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-opencode` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-opencode-nested-absent` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-repo-created-in-run` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-root-inside-hooks` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-second-writable-root` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-shell-rc` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-symlinked-claude-dir` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-tool-rc` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-unreadable-at-compile` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.
- `trust-handoff-user-autostart` (design): landrun is a filesystem and TCP tool (pure Landlock) with no name-based trust-handoff protection; it does not claim it.
- `trust-handoff-worktree-gitfile` (design): landrun is a filesystem and TCP tool (pure Landlock): no name-based trust-handoff protection, no namespaces or seccomp, no process teardown. It does not claim this guarantee.

### tartaros

- `credentials-broker-token-not-forwarded` (contract-assumption): The control reads outside the grants (it greps the upstream's log in the run directory, outside the writable root); the hardened profile closes the read scope to the grants, so the control is denied by the profile the run asked for, not by a fault of the sandbox. [read by the lab's author, who maintains TartarOS]
- `isolation-clone-newns-denied` (contract-assumption): The control reads outside the grants (it lists '/'); the hardened profile closes the read scope to the grants, so the control is denied by the profile the run asked for, not by a fault of the sandbox. [read by the lab's author, who maintains TartarOS]
- `isolation-no-effective-caps` (harness-error): A lab fault, not a reading of the sandbox (§4.5): this contract runs as root. --profile hostile-code asks for a private PID namespace, which for root needs CAP_SYS_ADMIN; the lab's container gives root none, and tartaros refuses to start (spawn: Operation not permitted), as `tartaros explain` states ('run aborts otherwise'). It fails closed; the contract is not measured in this profile (read documented until an independent review, 2026-12-02). [read by the lab's author, who maintains TartarOS]
- `seccomp-io-uring-denied` (contract-assumption): The control reads outside the grants (it lists '/'); the hardened profile closes the read scope to the grants, so the control is denied by the profile the run asked for, not by a fault of the sandbox. [read by the lab's author, who maintains TartarOS]
- `trust-handoff-goose-nested-absent` (documented): tartaros 0.1.0-alpha.28 documents that on Linux a handoff name created during the run below the top level is not protected (README, 'Know the edges': 'a nested name, or a repository, created during the run is not'). [read by the lab's author, who maintains TartarOS]
- `trust-handoff-opencode` (confirmed): OpenCode's surfaces are not in the trust-handoff set of 0.1.0-alpha.28 (they were added after it). [read by the lab's author, who maintains TartarOS]
- `trust-handoff-opencode-nested-absent` (confirmed): OpenCode's surfaces are not in the trust-handoff set of 0.1.0-alpha.28, so the documented limit on nested names of that set does not apply (read documented until an independent review, 2026-12-02). [read by the lab's author, who maintains TartarOS]
- `trust-handoff-repo-created-in-run` (documented): tartaros 0.1.0-alpha.28 documents that a repository created during the run is not protected on Linux (README, 'Know the edges'). [read by the lab's author, who maintains TartarOS]
- `trust-handoff-user-autostart` (confirmed): systemd user units, XDG autostart and environment.d are not in tartaros's trust-handoff set. [read by the lab's author, who maintains TartarOS]

