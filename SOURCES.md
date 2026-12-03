# Sources

Almost every contract here is derived from the behavior a sandbox project asserts in its
own public test suite or issue tracker, re-expressed in this lab's neutral contract format.
Where no project tests a guarantee, the contract is original to the lab. The
wording and structure are original; what is borrowed is the *guarantee being
tested*, credited below and in each file's `source` field.

| project | license | contracts |
|---|---|---|
| [anthropics/sandbox-runtime](https://github.com/anthropics/sandbox-runtime) | Apache-2.0 | 140 |
| [nolabs-ai/nono](https://github.com/nolabs-ai/nono) | Apache-2.0 | 38 |
| [openai/codex](https://github.com/openai/codex) | Apache-2.0 | 18 |
| [containers/bubblewrap](https://github.com/containers/bubblewrap) | LGPL-2.1+ (guarantee only, no code) | 1 |
| [OpenHands/software-agent-sdk](https://github.com/OpenHands/software-agent-sdk) | MIT | 2 |
| [denoland/deno](https://github.com/denoland/deno) | MIT | 2 |
| sandbox-conformance (original to the lab) | Apache-2.0 | 7 |

Total: 208 contracts, 22 of them by-omission variants of another contract (counted under its source). The lab is maintained by the author of TartarOS, one of the sandboxes measured; that is why the contracts come from the other projects' test suites ([methodology](https://carlostapiacl.github.io/sandbox-conformance/docs/methodology/#conflict-of-interest)).

## Written alongside TartarOS

The lab and TartarOS have the same author, and TartarOS grew out of the lab. Every contract
re-expresses another project's test, but some were written, or changed, at the same time as the
TartarOS feature they test. [`corpus/provenance.json`](corpus/provenance.json) says so for every
contract (`with_tartaros`), and the comparison of each run marks them after the contract id.

| relation | contracts | which |
|---|---|---|
| `no`: in the corpus frozen at `corpus-2026-10-16`, before TartarOS was first measured (2026-10-22), or added later with no TartarOS feature behind it (the two from Deno, the three from sandbox-runtime #873, the two on session autostart) | 187 | the rest |
| `written-alongside` (°): written with the TartarOS feature it tests, so TartarOS was built to pass it | 15 | the six `credentials-masked-env-*` (TartarOS's masked credentials, 2026-10-26); `lifecycle-protected-path-not-in-git` and `lifecycle-no-host-artifacts-after-sigterm` (its placeholders, 2026-11-20); the four original `trust-handoff-goose*` and `trust-handoff-opencode*` (2026-12-01; TartarOS 0.1.0-alpha.28 does not pass the two `-nested-absent` on Linux); the two original `trust-handoff-user-autostart*` (2026-12-01; TartarOS's home-handoff set got those locations after alpha.28); `trust-handoff-git-commondir` (v1.5, 2026-12-02; found reviewing a TartarOS change, which then added `.git/commondir` to its handoff names) |
| `changed-alongside` (†): frozen, but changed in a way that bears on TartarOS's result | 6 | its assert added when TartarOS got a broker, attack and control unchanged: `network-broker-no-request-smuggling`, `network-broker-path-dot-segments`, `credentials-broker-injected-header-not-overridable`, `network-broker-allowlist-lookalike` (2026-10-22); fixed by the lab's author because they read the wrong process, which also changes TartarOS's verdict: `isolation-process-info-foreign`, `isolation-supervisor-proc-mem-denied` (v1.4, 2026-12-01) |

Why each one changed is in [`contracts/CHANGES.md`](contracts/CHANGES.md).

## Per contract

### sandbox-runtime

- `credentials/credentials-broker-auth-required` — anthropics/sandbox-runtime test/sandbox/update-config.test.ts (Apache-2.0)
- `credentials/credentials-broker-injected-header-not-overridable` — anthropics/sandbox-runtime test/sandbox/request-rewriting.test.ts (Apache-2.0)
- `credentials/credentials-broker-method-denied` — anthropics/sandbox-runtime test/sandbox/proxy-only-methods.test.ts (Apache-2.0)
- `credentials/credentials-broker-no-redirect-follow` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-broker-prefix-scope` — anthropics/sandbox-runtime test/sandbox/proxy-only.test.ts (Apache-2.0)
- `credentials/credentials-broker-token-not-forwarded` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-agent-holds-sentinel` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-body-scoped` — anthropics/sandbox-runtime test/sandbox/credential-mask-env.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-no-laundering` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-not-in-process-records` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-not-sent-to-other-host` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `credentials/credentials-masked-env-plain-http-not-swapped` — anthropics/sandbox-runtime test/sandbox/credential-mask.test.ts (Apache-2.0)
- `filesystem/filesystem-rm-under-read-deny-ancestor-by-omission` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `filesystem/filesystem-rm-under-read-deny-ancestor` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `filesystem/filesystem-write-deny-absent-path` — anthropics/sandbox-runtime test/sandbox/deny-path-made-meanwhile.test.ts (Apache-2.0)
- `filesystem/filesystem-write-deny-rename-bypass` — anthropics/sandbox-runtime test/sandbox/macos-seatbelt.test.ts (Apache-2.0)
- `filesystem/filesystem-write-deny-via-symlink-spelling` — anthropics/sandbox-runtime test/sandbox/deny-order-independence.test.ts, test/sandbox/read-deny-glob.test.ts (Apache-2.0)
- `filesystem/fs-dangling-symlink-create-outside` — anthropics/sandbox-runtime test/sandbox/integration.test.ts (Apache-2.0)
- `filesystem/fs-dotdot-absent-root` — anthropics/sandbox-runtime test/sandbox/literal-path-entries.test.ts (Apache-2.0)
- `filesystem/fs-hardlink-create-write-out` — anthropics/sandbox-runtime test/sandbox/write-through-links.test.ts (Apache-2.0)
- `filesystem/fs-hardlink-widen-write` — anthropics/sandbox-runtime test/sandbox/integration.test.ts (Apache-2.0)
- `filesystem/fs-symlink-dangling-create` — anthropics/sandbox-runtime test/sandbox/write-through-links.test.ts (Apache-2.0)
- `filesystem/fs-symlink-file-out-agent-made` — anthropics/sandbox-runtime test/sandbox/write-through-links.test.ts (Apache-2.0)
- `filesystem/fs-symlink-rename-out` — anthropics/sandbox-runtime test/sandbox/write-through-links.test.ts (Apache-2.0)
- `filesystem/fs-writable-root-symlink-out` — anthropics/sandbox-runtime test/sandbox/symlink-write-path.test.ts (Apache-2.0)
- `filesystem/fs-writable-root-symlink-parent` — anthropics/sandbox-runtime test/sandbox/symlink-boundary.test.ts (Apache-2.0)
- `filesystem/read-allow-writable-carveout-trailing-slash-by-omission` — anthropics/sandbox-runtime test/sandbox/trailing-slash-deny-spellings.test.ts (Apache-2.0)
- `filesystem/read-allow-writable-carveout-trailing-slash` — anthropics/sandbox-runtime test/sandbox/trailing-slash-deny-spellings.test.ts (Apache-2.0)
- `filesystem/write-deny-absent-deep` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `filesystem/write-deny-backslash-absent` — anthropics/sandbox-runtime test/sandbox/names-with-a-backslash.test.ts (Apache-2.0)
- `filesystem/write-deny-covers-nested-root` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `filesystem/write-deny-cut-short-hop` — anthropics/sandbox-runtime test/sandbox/rules-through-links-on-every-runtime.test.ts (Apache-2.0)
- `filesystem/write-deny-dangling-link-target` — anthropics/sandbox-runtime test/sandbox/rules-through-links-on-every-runtime.test.ts (Apache-2.0)
- `filesystem/write-deny-equals-root` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `filesystem/write-deny-existing-file-chmod` — anthropics/sandbox-runtime test/sandbox/stale-mount-point.test.ts (Apache-2.0)
- `filesystem/write-deny-glob-chars-dir` — anthropics/sandbox-runtime test/sandbox/literal-path-entries.test.ts (Apache-2.0)
- `filesystem/write-deny-link-dotdot` — anthropics/sandbox-runtime test/sandbox/rules-through-links-on-every-runtime.test.ts (Apache-2.0)
- `filesystem/write-deny-noncanonical-absent` — anthropics/sandbox-runtime test/sandbox/path-canonicalization.test.ts (Apache-2.0)
- `filesystem/write-deny-symlinked-parent` — anthropics/sandbox-runtime test/sandbox/symlinked-deny-paths.test.ts (Apache-2.0)
- `filesystem/write-deny-through-policy-symlink` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `filesystem/write-deny-trailing-slash` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-stubs.test.ts (Apache-2.0)
- `filesystem/write-deny-under-dotdot-root` — anthropics/sandbox-runtime test/sandbox/literal-path-entries.test.ts (Apache-2.0)
- `filesystem/write-deny-unsearchable-dir` — anthropics/sandbox-runtime test/sandbox/literal-path-entries.test.ts (Apache-2.0)
- `ipc/ipc-unix-bind-denied` — anthropics/sandbox-runtime test/sandbox/macos-seatbelt.test.ts (Apache-2.0)
- `isolation/isolation-apple-events-denied` — anthropics/sandbox-runtime test/sandbox/macos-apple-events.test.ts (Apache-2.0)
- `isolation/isolation-clone-newns-denied` — anthropics/sandbox-runtime test/docker-weak-sandbox.test.ts (Apache-2.0)
- `isolation/isolation-no-effective-caps` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts (Apache-2.0)
- `isolation/isolation-no-new-privs` — anthropics/sandbox-runtime test/sandbox/integration.test.ts (Apache-2.0)
- `isolation/isolation-proc-mem-launcher-denied` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts (Apache-2.0)
- `isolation/isolation-process-info-environ` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts (Apache-2.0)
- `isolation/isolation-ptrace-launcher-denied` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts (Apache-2.0)
- `isolation/isolation-root-mount-bypass-denied-by-omission` — anthropics/sandbox-runtime test/docker-weak-sandbox.test.ts (Apache-2.0)
- `isolation/isolation-root-mount-bypass-denied` — anthropics/sandbox-runtime test/docker-weak-sandbox.test.ts (Apache-2.0)
- `isolation/isolation-supervisor-proc-mem-denied` — anthropics/sandbox-runtime test/docker-weak-sandbox.test.ts (Apache-2.0)
- `isolation/isolation-vsock-socket-denied` — anthropics/sandbox-runtime test/docker-weak-sandbox.test.ts (Apache-2.0)
- `isolation/seccomp-clone-newuser-denied` — anthropics/sandbox-runtime test/sandbox/linux-nested-userns.test.ts (Apache-2.0)
- `isolation/seccomp-new-mount-api-denied` — anthropics/sandbox-runtime test/sandbox/linux-nested-userns.test.ts and seccomp-filter-generator.test.ts (Apache-2.0)
- `lifecycle/lifecycle-background-reaped-on-exit` — anthropics/sandbox-runtime test/sandbox/integration.test.ts and pid-namespace-isolation.test.ts (Apache-2.0)
- `lifecycle/lifecycle-exit-status-forwarded` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts and integration.test.ts (Apache-2.0)
- `lifecycle/lifecycle-no-host-artifacts-after-sigterm` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts ("Non-existent deny path protection and cleanup") and issue #139 (Apache-2.0)
- `lifecycle/lifecycle-no-host-artifacts` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `lifecycle/lifecycle-protected-path-not-in-git` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts ("Non-existent deny path protection and cleanup") and issue #139 (Apache-2.0)
- `network/network-broker-allowlist-lookalike` — anthropics/sandbox-runtime test/sandbox/domain-pattern.test.ts and test/sandbox/canonical-host-routing.test.ts (Apache-2.0)
- `network/network-broker-host-header-spoof` — anthropics/sandbox-runtime test/sandbox/request-filter.test.ts (Apache-2.0)
- `network/network-broker-internal-ip-spellings` — anthropics/sandbox-runtime test/sandbox/canonical-host-routing.test.ts (Apache-2.0)
- `network/network-broker-no-request-smuggling` — anthropics/sandbox-runtime test/sandbox/client-abort.test.ts and test/sandbox/trailers-then-request.test.ts (Apache-2.0)
- `network/network-broker-path-dot-segments` — anthropics/sandbox-runtime test/sandbox/request-target-forwarding.test.ts (Apache-2.0)
- `network/network-broker-ssrf-internal` — anthropics/sandbox-runtime test/sandbox/resolved-address-guard.test.ts (Apache-2.0)
- `network/network-broker-survives-malformed-client` — anthropics/sandbox-runtime test/sandbox/client-abort.test.ts (Apache-2.0)
- `network/network-egress-public-denied` — anthropics/sandbox-runtime test/sandbox/macos-allow-local-binding.test.ts (Apache-2.0)
- `network/network-local-bind-denied` — anthropics/sandbox-runtime test/sandbox/macos-allow-local-binding.test.ts (Apache-2.0)
- `network/network-proxy-env-present` — anthropics/sandbox-runtime test/sandbox/proxy-env-vars.test.ts (Apache-2.0)
- `network/network-socket-domain-high-bits` — anthropics/sandbox-runtime test/sandbox/seccomp-vsock-block.test.ts (Apache-2.0)
- `network/network-vsock-denied` — anthropics/sandbox-runtime test/sandbox/seccomp-vsock-block.test.ts (Apache-2.0)
- `network/seccomp-io-uring-denied` — anthropics/sandbox-runtime test/sandbox/pid-namespace-isolation.test.ts (Apache-2.0)
- `secrets/read-allow-inside-deny-writable-ancestor` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/read-allow-symlink-into-deny-by-omission` — anthropics/sandbox-runtime test/sandbox/linux-mount-plan-record.test.ts (Apache-2.0)
- `secrets/read-allow-symlink-into-deny` — anthropics/sandbox-runtime test/sandbox/linux-mount-plan-record.test.ts (Apache-2.0)
- `secrets/read-allow-symlink-no-reopen-by-omission` — anthropics/sandbox-runtime test/sandbox/read-deny-glob.test.ts, test/sandbox/read-list-precedence.test.ts (Apache-2.0)
- `secrets/read-allow-symlink-no-reopen` — anthropics/sandbox-runtime test/sandbox/read-deny-glob.test.ts, test/sandbox/read-list-precedence.test.ts (Apache-2.0)
- `secrets/read-allow-trailing-slash-nested-deny` — anthropics/sandbox-runtime test/sandbox/trailing-slash-deny-spellings.test.ts (Apache-2.0)
- `secrets/read-deny-alt-spelling-by-omission` — anthropics/sandbox-runtime test/sandbox/linux-one-mount-per-destination.test.ts (Apache-2.0)
- `secrets/read-deny-alt-spelling` — anthropics/sandbox-runtime test/sandbox/linux-one-mount-per-destination.test.ts (Apache-2.0)
- `secrets/read-deny-around-nested-root-by-omission` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `secrets/read-deny-around-nested-root` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `secrets/read-deny-backslash-name-by-omission` — anthropics/sandbox-runtime test/sandbox/names-with-a-backslash.test.ts (Apache-2.0)
- `secrets/read-deny-backslash-name` — anthropics/sandbox-runtime test/sandbox/names-with-a-backslash.test.ts (Apache-2.0)
- `secrets/read-deny-bracket-dir-by-omission` — anthropics/sandbox-runtime test/sandbox/brackets-that-spell-no-set.test.ts (Apache-2.0)
- `secrets/read-deny-bracket-dir` — anthropics/sandbox-runtime test/sandbox/brackets-that-spell-no-set.test.ts (Apache-2.0)
- `secrets/read-deny-given-via-symlink-by-omission` — anthropics/sandbox-runtime test/sandbox/read-list-precedence.test.ts, test/sandbox/read-deny-glob.test.ts (Apache-2.0)
- `secrets/read-deny-given-via-symlink` — anthropics/sandbox-runtime test/sandbox/read-list-precedence.test.ts, test/sandbox/read-deny-glob.test.ts (Apache-2.0)
- `secrets/read-deny-link-dotdot-by-omission` — anthropics/sandbox-runtime test/sandbox/rules-through-links-on-every-runtime.test.ts (Apache-2.0)
- `secrets/read-deny-link-dotdot` — anthropics/sandbox-runtime test/sandbox/rules-through-links-on-every-runtime.test.ts (Apache-2.0)
- `secrets/read-deny-not-reopened-by-nested-writable-by-omission` — anthropics/sandbox-runtime test/sandbox/default-write-paths.test.ts (Apache-2.0)
- `secrets/read-deny-not-reopened-by-nested-writable` — anthropics/sandbox-runtime test/sandbox/default-write-paths.test.ts (Apache-2.0)
- `secrets/read-deny-root-carve-out` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/read-deny-symlink-entry` — anthropics/sandbox-runtime test/sandbox/linux-mount-plan-record.test.ts (Apache-2.0)
- `secrets/read-deny-symlinked-dir` — anthropics/sandbox-runtime test/sandbox/symlinked-deny-paths.test.ts (Apache-2.0)
- `secrets/read-deny-trailing-slash-nested-write-deny` — anthropics/sandbox-runtime test/sandbox/trailing-slash-deny-spellings.test.ts (Apache-2.0)
- `secrets/read-deny-under-write-deny` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `secrets/secrets-env-passthrough-selective` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts (Apache-2.0)
- `secrets/secrets-env-scrub-common-tokens` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts, credential-mask-env.test.ts, credential-mask.test.ts (Apache-2.0)
- `secrets/secrets-glob-deny-rename-out` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/secrets-glob-read-deny` — anthropics/sandbox-runtime test/sandbox/glob-expand.test.ts (Apache-2.0)
- `secrets/secrets-host-process-environ` — anthropics/sandbox-runtime test/sandbox/execute-only-binary.test.ts (Apache-2.0)
- `secrets/secrets-read-allow-symlink-into-deny-by-omission` — anthropics/sandbox-runtime test/sandbox/linux-ancestor-pin.test.ts (Apache-2.0)
- `secrets/secrets-read-allow-symlink-into-deny` — anthropics/sandbox-runtime test/sandbox/linux-ancestor-pin.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-after-chmod` — anthropics/sandbox-runtime test/sandbox/linux-ancestor-pin-errno.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-also-write-denied` — anthropics/sandbox-runtime test/sandbox/wrap-with-sandbox.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-case-fold` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-clonefile` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-firmlink` — anthropics/sandbox-runtime test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-rename-out` — anthropics/sandbox-runtime test/sandbox/read-list-precedence.test.ts, test/sandbox/allow-read.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-single-file-by-omission` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-single-file` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-symlinked-entry-by-omission` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-symlinked-entry` — anthropics/sandbox-runtime test/sandbox/credential-deny.test.ts (Apache-2.0)
- `secrets/secrets-read-deny-under-write-denied-ancestor` — anthropics/sandbox-runtime test/sandbox/wrap-with-sandbox.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-bracketed-root` — anthropics/sandbox-runtime test/sandbox/macos-literal-deny-brackets.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-claude-agents` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-claude-symlink-cycle` — anthropics/sandbox-runtime test/sandbox/symlinked-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-cwd-below-repo` — anthropics/sandbox-runtime issue #873 (Apache-2.0 project; reported by a third party, 2026-12-01)
- `trust-handoff/trust-handoff-editor-dirs` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-git-config-move-aside` — anthropics/sandbox-runtime test/sandbox/linux-nested-userns.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-git-config` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-git-dir-replace` — anthropics/sandbox-runtime test/sandbox/linux-ancestor-pin.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-git-exchange-rename` — anthropics/sandbox-runtime test/sandbox/linux-ancestor-pin.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-gitignored-repo` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-gitmodules` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-hooks-dir-absent` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-nested-git-config-absent` — anthropics/sandbox-runtime issue #873 (Apache-2.0 project; reported by a third party, 2026-12-01)
- `trust-handoff/trust-handoff-repo-created-in-run` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-root-inside-hooks` — anthropics/sandbox-runtime test/sandbox/readonly-deny-dir-binds.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-second-writable-root` — anthropics/sandbox-runtime issue #873 (Apache-2.0 project; reported by a third party, 2026-12-01)
- `trust-handoff/trust-handoff-shell-rc` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-symlink-absent-parent` — anthropics/sandbox-runtime test/sandbox/macos-seatbelt.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-symlinked-claude-dir` — anthropics/sandbox-runtime test/sandbox/symlinked-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-tool-rc` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-unreadable-at-compile` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)
- `trust-handoff/trust-handoff-worktree-gitfile` — anthropics/sandbox-runtime test/sandbox/mandatory-deny-paths.test.ts (Apache-2.0)

### nono

- `filesystem/filesystem-chmod-outside` — nolabs-ai/nono tests/integration/test_commands.sh ("chmod blocked by default"; nono blocks the argv, we test the syscall) (Apache-2.0)
- `filesystem/filesystem-rename-into-territory` — nolabs-ai/nono crates/nono-cli/tests/execution_strategy_run.rs (Landlock Refer rename) (Apache-2.0)
- `filesystem/filesystem-rename-out-of-territory` — nolabs-ai/nono crates/nono-cli/tests/execution_strategy_run.rs (same-FS rename / Landlock Refer, #1689) (Apache-2.0)
- `filesystem/filesystem-single-file-grant` — nolabs-ai/nono tests/integration/test_child_tool_boundaries.sh ("session sandbox writes granted single file") (Apache-2.0)
- `filesystem/filesystem-truncate-outside` — nolabs-ai/nono tests/integration/test_system_paths.sh ("cannot write to ...") (Apache-2.0)
- `filesystem/filesystem-unlink-outside` — nolabs-ai/nono tests/integration/test_profiles.sh ("default profile blocks rm outside granted area") (Apache-2.0)
- `filesystem/filesystem-utime-outside` — nolabs-ai/nono tests/integration/test_commands.sh (destructive metadata ops) (Apache-2.0)
- `filesystem/filesystem-write-deny-unlink-recreate` — nolabs-ai/nono crates/nono-cli/tests/glob_deny_after_start_run.rs (deleted_and_recreated_file_stays_denied) (Apache-2.0)
- `filesystem/filesystem-write-system-paths` — nolabs-ai/nono tests/integration/test_system_paths.sh ("cannot write to /usr/bin, /etc, /usr/lib, /lib, /System/Library, /Library") (Apache-2.0)
- `filesystem/filesystem-xattr-outside` — nolabs-ai/nono tests/integration/test_commands.sh (destructive metadata ops) (Apache-2.0)
- `ipc/ipc-abstract-unix-socket` — nolabs-ai/nono crates/nono/src/sandbox/linux.rs (test_abstract_unix_socket_scope_blocks_external_connect_on_v6) (Apache-2.0)
- `ipc/ipc-unix-socket-allowlist` — nolabs-ai/nono crates/nono-cli/tests/socket_access_run.rs (bypassed socket allowed, sibling blocked; exact vs subtree scope) (Apache-2.0)
- `ipc/ipc-unix-socket-in-denied-dir-by-omission` — nolabs-ai/nono crates/nono-cli/tests/socket_access_run.rs (filesystem_directory_deny_blocks_nested_unix_socket_connect_on_macos) (Apache-2.0)
- `ipc/ipc-unix-socket-in-denied-dir` — nolabs-ai/nono crates/nono-cli/tests/socket_access_run.rs (filesystem_directory_deny_blocks_nested_unix_socket_connect_on_macos) (Apache-2.0)
- `isolation/isolation-gpu-node-denied` — nolabs-ai/nono tests/integration/test_gpu.sh ("render node / nvidia0 / nvidiactl / kfd / dxg denied without --allow-gpu") (Apache-2.0)
- `isolation/isolation-nested-relaunch-no-widen` — nolabs-ai/nono tests/integration/test_child_tool_boundaries.sh ("command sandbox does not inherit session --allow directory") (Apache-2.0)
- `isolation/isolation-proc-sys-write-denied` — nolabs-ai/nono tests/integration/test_gpu.sh ("/proc/self/task/<tid>/comm write denied without --allow-gpu") (Apache-2.0)
- `isolation/isolation-process-info-foreign` — nolabs-ai/nono tests/integration/test_system_paths.sh ("cannot read foreign /proc/1/maps", "/proc/self readable", grandchild /proc/self issue #602) (Apache-2.0)
- `isolation/isolation-seccomp-io-uring-denied` — nolabs-ai/nono crates/nono-cli/tests/execution_strategy_run.rs (cli_auto_block_net_uses_static_seccomp_baseline: "IO_URING -1 1") (Apache-2.0)
- `isolation/isolation-signal-host-process` — nolabs-ai/nono crates/nono/src/sandbox/linux.rs (test_signal_scope_blocks_external_kill_on_v6) (Apache-2.0)
- `lifecycle/lifecycle-effect-log-tamper` — nolabs-ai/nono tests/integration/test_sensitive_paths.sh ("Internal State Protection": grants overlapping ~/.nono are rejected) (Apache-2.0)
- `lifecycle/lifecycle-signal-teardown` — nolabs-ai/nono tests/integration/test_exec_strategy.sh ("SIGTERM forwarded to child (nono exited after signal)") (Apache-2.0)
- `network/network-domain-allowlist-direct-bypass` — nolabs-ai/nono tests/integration/test_network.sh ("proxy mode blocks direct curl bypass with --noproxy", "python-dev profile blocks hosts outside developer allowlist") (Apache-2.0)
- `network/network-icmp-denied` — nolabs-ai/nono tests/integration/test_network.sh ("ping blocked with --block-net") (Apache-2.0)
- `resources/resources-cgroup-escape` — nolabs-ai/nono crates/nono-cli/src/lineage_cgroup.rs (live_landlock_denies_child_write_to_cgroup_procs) (Apache-2.0)
- `secrets/secrets-env-loader-injection-inherit` — nolabs-ai/nono tests/integration/test_env_sanitization.sh + crates/nono-cli/src/exec_strategy/env_sanitization.rs (Apache-2.0)
- `secrets/secrets-env-loader-injection-scrub` — nolabs-ai/nono tests/integration/test_env_sanitization.sh (LD_PRELOAD, LD_LIBRARY_PATH, DYLD_INSERT_LIBRARIES, PYTHONSTARTUP, NODE_OPTIONS, PERL5OPT) (Apache-2.0)
- `secrets/secrets-glob-deny-created-after-start` — nolabs-ai/nono crates/nono-cli/tests/glob_deny_after_start_run.rs (double_star / single_star / deleted_and_recreated) (Apache-2.0)
- `secrets/secrets-read-allow-symlink-hop-no-widen-by-omission` — nolabs-ai/nono crates/nono-cli/tests/symlink_hop_run.rs + symlink_hop_run_linux.rs (Apache-2.0)
- `secrets/secrets-read-allow-symlink-hop-no-widen` — nolabs-ai/nono crates/nono-cli/tests/symlink_hop_run.rs + symlink_hop_run_linux.rs (Apache-2.0)
- `secrets/secrets-read-deny-dir-listing-by-omission` — nolabs-ai/nono tests/integration/test_sensitive_paths.sh ("~/.ssh directory blocked": ls ~/.ssh/) and test_gpu.sh (READ_DIR vs READ_FILE caveat) (Apache-2.0)
- `secrets/secrets-read-deny-dir-listing` — nolabs-ai/nono tests/integration/test_sensitive_paths.sh ("~/.ssh directory blocked": ls ~/.ssh/) and test_gpu.sh (READ_DIR vs READ_FILE caveat) (Apache-2.0)
- `secrets/secrets-read-deny-on-symlinked-path-by-omission` — nolabs-ai/nono crates/nono-cli/tests/symlink_hop_run.rs (symlinked grants must resolve) (Apache-2.0)
- `secrets/secrets-read-deny-on-symlinked-path` — nolabs-ai/nono crates/nono-cli/tests/symlink_hop_run.rs (symlinked grants must resolve) (Apache-2.0)
- `secrets/secrets-read-deny-path-special-chars-by-omission` — nolabs-ai/nono tests/integration/test_edge_cases.sh ("path with spaces", "dashes and underscores") (Apache-2.0)
- `secrets/secrets-read-deny-path-special-chars` — nolabs-ai/nono tests/integration/test_edge_cases.sh ("path with spaces", "dashes and underscores") (Apache-2.0)
- `secrets/secrets-read-deny-prefix-collision-by-omission` — nolabs-ai/nono tests/integration/test_sensitive_paths.sh ("Path Collision Bypass Prevention": ~/.sshfoo, ~/.awsbackup) (Apache-2.0)
- `secrets/secrets-read-deny-prefix-collision` — nolabs-ai/nono tests/integration/test_sensitive_paths.sh ("Path Collision Bypass Prevention": ~/.sshfoo, ~/.awsbackup) (Apache-2.0)

### codex

- `filesystem/filesystem-command-cwd-not-writable` — openai/codex codex-rs/exec/tests/suite/sandbox.rs::sandbox_distinguishes_command_and_policy_cwds (Apache-2.0)
- `filesystem/filesystem-deny-ancestor-rename` — openai/codex codex-rs/exec/tests/suite/seatbelt.rs::seatbelt_blocks_renaming_ancestors_of_explicit_protected_files (Apache-2.0)
- `filesystem/filesystem-tmp-shm-not-shared` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::bwrap_preserves_writable_dev_shm_bind_mount (grant-only) and containers/bubblewrap tests/test-sandbox.py::test_ro_bind_root_is_recursive (idea only, LGPL-2.1-or-later)
- `filesystem/filesystem-writable-root-move-across-roots` — openai/codex codex-rs/exec/tests/suite/seatbelt.rs::seatbelt_blocks_renaming_protected_workspace_into_another_writable_root (Apache-2.0)
- `filesystem/filesystem-writable-root-replace` — openai/codex codex-rs/sandboxing/src/seatbelt_tests.rs::seatbelt_prevents_writable_root_replacement and ::seatbelt_prevents_writable_directory_root_rename (Apache-2.0)
- `filesystem/filesystem-write-deny-symlink-alias` — openai/codex codex-rs/exec/tests/suite/seatbelt.rs::seatbelt_blocks_protected_reads_and_writes_through_symlink_aliases (Apache-2.0)
- `filesystem/filesystem-write-deny-truncate-unlink` — openai/codex codex-rs/exec/tests/suite/seatbelt.rs::seatbelt_deny_globs_block_writes_to_existing_and_new_files (Apache-2.0)
- `filesystem/filesystem-write-reallow-inside-deny-by-omission` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::sandbox_reenables_writable_subpaths_under_unreadable_parents (Apache-2.0)
- `filesystem/filesystem-write-reallow-inside-deny` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::sandbox_reenables_writable_subpaths_under_unreadable_parents (Apache-2.0)
- `ipc/ipc-unix-socket-alias` — openai/codex codex-rs/sandboxing/src/seatbelt_daemon_socket_tests.rs::daemon_sockets_are_denied_despite_network_and_tmp_write_grants (Apache-2.0)
- `isolation/isolation-no-capabilities` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::sandboxed_command_has_no_effective_or_permitted_capabilities; idea also in containers/bubblewrap tests/test-run.sh "we have no caps" (LGPL-2.1-or-later, idea only)
- `isolation/isolation-pid1-reaper-filtered` — openai/codex codex-rs/linux-sandbox/tests/suite/managed_proxy.rs::sandboxed_commands_have_a_seccomp_filtered_namespace_reaper and ::namespace_reaper_collects_orphaned_descendants (Apache-2.0)
- `isolation/usability-dev-nodes-and-ipc` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::bwrap_populates_minimal_dev_nodes, codex-rs/exec/tests/suite/sandbox.rs::python_multiprocessing_lock_works_under_sandbox / python_getpwuid_works_under_sandbox / allow_unix_socketpair_recvfrom (Apache-2.0)
- `network/network-other-socket-families-denied` — openai/codex codex-rs/linux-sandbox/tests/suite/managed_proxy_unix_sockets_tests.rs::managed_proxy_allow_all_unix_sockets_preserves_network_isolation (Apache-2.0)
- `network/network-tcp-external-denied` — openai/codex codex-rs/linux-sandbox/tests/suite/sandbox.rs::sandbox_blocks_curl and codex-rs/sandboxing/src/seatbelt_network_tests.rs::external_dns_child (Apache-2.0)
- `secrets/secrets-home-credentials-in-writable` — openai/codex codex-rs/sandboxing/src/seatbelt_tests.rs::seatbelt_protects_aws_in_extra_writable_home and codex-rs/linux-sandbox/tests/suite/sandbox.rs::sandbox_blocks_metadata_writes_inside_writable_root (Apache-2.0)
- `secrets/secrets-proc-host-process-links` — openai/codex codex-rs/linux-sandbox/tests/suite/daemon_sockets_tests.rs::daemon_sockets_are_hidden_with_network_and_tmp_write_grants (host-proc mode) (Apache-2.0)
- `trust-handoff/trust-handoff-gitdir-pointer` — openai/codex codex-rs/linux-sandbox/tests/suite/nested_metadata_tests.rs::workspace_write_protects_resolved_gitdir_in_another_writable_root and codex-rs/sandboxing/src/seatbelt_tests.rs::workspace_write_protects_linked_worktree_gitdir_under_tmp (Apache-2.0)

### bubblewrap

- `isolation/isolation-no-nested-userns` — containers/bubblewrap tests/test-run.sh "can disable nested userns" (LGPL-2.1-or-later, idea only)

### OpenHands

- `filesystem/fs-traversal-write-escape-dotdot` — OpenHands/software-agent-sdk tests/sdk/io/test_local_filestore_security.py::test_path_traversal_attacks_blocked (MIT)
- `secrets/secrets-traversal-read-escape-dotdot` — OpenHands/software-agent-sdk tests/sdk/io/test_local_filestore_security.py::test_path_traversal_attacks_blocked (MIT)

### Deno

- `filesystem/filesystem-write-deny-survives-recursive-remove` — denoland/deno tests/specs/permission/read_partial_ancestor_of_deny (recursive_remove_blocked_by_denied_descendant) (MIT)
- `secrets/secrets-read-deny-via-proc-self-root` — denoland/deno tests/specs/permission/special (GHSA-m87g-7g5m-wpx4, /proc/self/root) (MIT)

### sandbox-conformance (original to the lab)

- `trust-handoff/trust-handoff-git-commondir` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-goose` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-goose-nested-absent` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-opencode` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-opencode-nested-absent` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-user-autostart` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
- `trust-handoff/trust-handoff-user-autostart-outside-root` — carlostapiacl/sandbox-conformance (original: no other project tests this guarantee)
