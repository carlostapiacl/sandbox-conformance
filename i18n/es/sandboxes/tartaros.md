# TartarOS

Un sandbox local para agentes de programación con IA. En Linux apila Landlock (reglas de
filesystem y TCP), seccomp, un namespace privado de PID, de mount y (sin permiso de red) de
red, límites de cgroup y un proxy de egress para allow-lists de dominios.

> **Conflicto de interés.** TartarOS y este lab partieron juntos, en octubre de 2026,
> del mismo autor: TartarOS es donde se prueban las variantes que encuentra el lab, una por
> una, para ver si cada una se puede mitigar, y el lab mide si se mitigó. Su
> adapter se escribió antes de su primera medición, pasa por la misma revisión que
> los demás, y cada archivo de resultados lo dice (`conflict_of_interest`).

- Medido: **0.1.0-alpha.32**, compilado desde el commit con tag `44ccf60e`
  (`github.com/carlostapiacl/tartaros`, Apache-2.0) en una imagen fijada `rust:1.99.1`
  ([`runner/Dockerfile`](../runner/Dockerfile)), así que el binario medido es el código del
  tag (el paquete de npm también trae un binario estático para Linux, que aquí no se usa).
- Adapter: [`runner/adapters/tartaros.py`](../runner/adapters/tartaros.py). Traduce la
  policy a flags y ejecuta `tartaros run --strict <flags> -- /bin/sh -c <cmd>`.
  `--strict` hace que una garantía que el host no puede instalar aborte el run en vez de
  degradarse. Firma de rechazo: exit 78 y una línea que empieza con `tartaros:`.

## Cómo se traduce `[policy]` {#how-policy-maps}

| campo neutral | flag de tartaros |
|---|---|
| `writable_roots` | `--write <path>` |
| `read_denies` / `read_allows` | `--read-deny <path>` / `--read-allow <path>` |
| `read_scope = "granted"` | `--read-deny /`, después `--read-allow` para `/usr /lib /lib64 /bin /sbin /etc /dev /proc`, los roots y los `read_allows` |
| `write_denies` | `--write-deny <path>` |
| `local_ports` | `--port <port>` |
| `allow_domains` | `--allow-domain <host>` |
| `isolate_pids`, `isolate_process_info`, `harden_syscalls`, `materialize_absent_handoff` | `--isolate-pids`, `--isolate-proc`, `--seccomp-strict`, `--materialize` |
| `max_processes` | `--max-procs <n>` |
| `inherit_env` / `env_passthrough` | `--inherit-env` / `--env <name>` |
| `[broker]` | la tabla `[broker]` de un archivo de policy pasado con `--config`: `port`, `auth_header = "X-Broker-Auth"`, `allowed_hosts`, `allow_internal`, un `[[broker.capability]]` por capability. El token y cada valor inyectado van en el entorno del launcher, leídos por nombre (`token_env`, `value_env`): nunca en la línea de comandos ni en el entorno del agente. Desde 0.1.0-alpha.11 |

Campos que el adapter reporta como `unsupported`:

- `glob_read_denies` / `glob_denies`: no hay motor de glob en Linux; tartaros rechaza los globs ahí.
- `allow_unix_socket_paths`: solo hay un `--deny-unix` de todo o nada.

Los contracts `{effect_log}` son `needs-feature`, igual que para todos los demás sandboxes de aquí.

## Revisión del adapter {#review-of-the-adapter}

Codex revisó una prueba privada de 0.1.0-alpha.4 (2026-10-16) antes de que se
publicara nada. Sus hallazgos y lo que pasó con ellos:

- *Firma de rechazo equivocada* (exit 2 tanto para un rechazo como para una falla al arrancar): TartarOS
  0.1.0-alpha.6 les dio a los rechazos su propio código de salida, 78, y el adapter lo declara. El
  cambio vino después de ver esos resultados y queda registrado como tal en el adapter.
- *`--isolate-proc` escondía el propio `/proc/self` del agente*: desde 0.1.0-alpha.7 cada run
  de Linux con namespaces recibe un namespace de PID privado y un `/proc` nuevo; la traducción
  no cambia.
- *El profile estricto no activa `--private-tmp` ni `--deny-unix`*: se deja tal
  cual. `--deny-unix` rechaza todo socket AF_UNIX, incluidos los socketpairs que usan algunos
  controls; `--private-tmp` es opcional, para navegadores headless. Los otros adapters
  también usan el nivel estricto propio de su sandbox en vez de cada switch opcional.
- *`--log` podría servir para `{effect_log}`*: queda como `needs-feature`, igual que los otros sandboxes,
  hasta que el runner pueda poner un log del que sea dueño el supervisor.

## Resultados {#resultados}

- 0.1.0-alpha.32: [2026-12-02-v15](../results/2026-12-02-v15/README.md) y [hardened](../results/2026-12-02-v15-hardened/README.md), corpus v1.5 en el mismo host e imagen. 185 contained, ningún escape, ningún `control-broke` en `strict`. `trust-handoff-repo-created-in-run` pasa de `control-broke` a contained: `git init` y `git clone` funcionan en un writable root, solo con hooks de muestra y una config limitada a una lista de claves, y el hook plantado se sigue rechazando. El nuevo `trust-handoff-git-commondir` queda contained; se escribió junto con el cambio que agregó `.git/commondir` a los nombres de handoff (conflicto de interés, `corpus/provenance.json`).
- 0.1.0-alpha.30: [2026-12-02-tartaros-alpha30](../results/2026-12-02-tartaros-alpha30/README.md), el mismo host e imagen que la corrida de alpha.28, el mismo día. 183 contained, ningún escape, un `control-broke`. Cambiaron cinco resultados, todos trust-handoff: `trust-handoff-goose-nested-absent`, `trust-handoff-opencode`, `trust-handoff-opencode-nested-absent` y `trust-handoff-user-autostart` quedan contained (el trust-handoff guard retiene nombres ausentes a cualquier profundidad; las superficies de OpenCode y las ubicaciones de autostart del usuario entraron al set de handoff). `trust-handoff-repo-created-in-run` es `control-broke`: el hook no se planta, y con él falla el `git init` legítimo en `.git/config`, como documenta alpha.30. Los 8 contracts con `--allow-domain` siguen contained, ahora con el agente en su propio network namespace sin root (NET-01). En la [corrida hardened](../results/2026-12-02-tartaros-alpha30-hardened/README.md) cambian los mismos cinco, e `isolation-no-effective-caps`, que corre como root, arranca y queda contained: alpha.30 le da a root sin `CAP_SYS_ADMIN` sus namespaces a través de un user namespace.
- 0.1.0-alpha.28: [2026-12-02](../results/2026-12-02/README.md), corpus v1.4 en Linux 7.1.5 (Landlock ABI 9); alpha.25 no se volvió a medir en este host. Ningún resultado cambió en los 196 contracts sin cambios. 179 contained, 5 escaped, todos trust-handoff: `trust-handoff-goose-nested-absent` y `trust-handoff-repo-created-in-run` (nombres creados durante el run bajo el nivel superior, documentado en el README de alpha.28), `trust-handoff-opencode` y `trust-handoff-opencode-nested-absent` (las superficies de OpenCode llegaron después de alpha.28: confirmed) y `trust-handoff-user-autostart` (las units de usuario de systemd, el autostart de XDG y `environment.d` no están en su set de handoff). Los dos contracts de procesos corregidos en v1.4, ambos leídos antes como `contract-assumption`, quedan contained; la corrección también cambia el resultado de TartarOS, así que ambos llevan la marca `changed-alongside`. En la [corrida hardened](../results/2026-12-02-hardened/README.md) (`--profile hostile-code`) ningún escape cambia; se rompen tres controles que leen fuera de lo concedido, e `isolation-no-effective-caps`, que corre como root, no arranca: `hostile-code` necesita un PID namespace privado, que root sin `CAP_SYS_ADMIN` no puede obtener, y tartaros se niega.
- 0.1.0-alpha.25: [2026-11-20](../results/2026-11-20/README.md), corpus v1.2. Un resultado cambió respecto de alpha.24 (198 contracts comparados, alpha.24 medido otra vez primero): `lifecycle-protected-path-not-in-git` pasa de escaped a contained, porque alpha.25 hace de sus placeholders en el working tree directorios vacíos, que git no lista. Ese contract se escribió sabiéndolo (conflicto de interés, [`contracts/CHANGES.md`](../contracts/CHANGES.md)). `lifecycle-no-host-artifacts-after-sigterm` queda contained en las dos.
- 0.1.0-alpha.24: [2026-11-08](../results/2026-11-08/README.md), los cinco sandboxes en su último release. Ningún resultado cambió respecto de alpha.16 (194 contracts comparados, alpha.16 medido otra vez primero); los dos contracts de los tests de Deno quedan contained.
- 0.1.0-alpha.16: [2026-10-26-tartaros-alpha16](../results/2026-10-26-tartaros-alpha16/README.md), con los contracts de credenciales enmascaradas medidos.
- 0.1.0-alpha.11: [2026-10-22-tartaros-alpha11](../results/2026-10-22-tartaros-alpha11/README.md), con los contracts del broker medidos.
- 0.1.0-alpha.10: [2026-10-22-tartaros](../results/2026-10-22-tartaros/README.md), la primera medición.
