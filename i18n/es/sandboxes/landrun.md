# landrun

Un sandbox CLI delgado, puro Landlock: envuelve un comando con reglas de filesystem
y TCP de Landlock y nada más (sin namespaces, sin seccomp, sin proxy). Landlock
es allow-only, así que landrun es un sandbox de capacidades como nono, pero mucho más chico.

- Medido: **0.2.0** (binario de release `landrun-linux-amd64`), `github.com/Zouuup/landrun`, MIT.
- Adapter: [`runner/adapters/landrun.py`](../runner/adapters/landrun.py), arma las
  concesiones de Landlock y corre `landrun <grants> -- /bin/sh -c <cmd>`, y agrega
  `--best-effort` solo en un host bajo la ABI 6 de Landlock (los runs hasta el 2026-11-20,
  ABI 4 en kernel 6.8), donde si no landrun se niega a arrancar.

## Cómo se mapea `[policy]` {#how-policy-maps}

| campo neutral | flag de landrun |
|---|---|
| `writable_roots` | `--rwx <path>` (lectura, escritura, ejecución) |
| `read_allows` | `--ro <path>` |
| (paths del sistema, para que corran `sh`/`python3`/`curl`) | `--rox /usr /bin /sbin /lib /lib64`, `--ro /etc /dev /proc`, `--rwx /dev/null` |
| leer en todas partes (el default neutral) | `--ro /` |
| `local_ports` | `--connect-tcp <port>` |
| ningún campo de red | ninguna regla TCP → se deniegan todos los connect/bind TCP (Landlock net, ABI 4) |
| entorno | landrun no pasa nada que no se nombre, así que `--env` es el scrub: se pasan las variables básicas (y `env_passthrough`); `inherit_env` las pasa todas |

Campos que landrun no puede expresar (reportados `unsupported`):

- `read_denies` / `write_denies`: Landlock es allow-only; no se puede declarar un deny recortado de un área que se puede leer o escribir (la misma brecha que nono).
- `read_scope = "granted"`: se puede expresar desde el 2026-10-17 (SC-003): concedes el workspace y nada más; Landlock no necesita concesiones sobre los ancestros de un path. Hasta entonces el adapter lo reportaba `unsupported` por error.
- `allow_domains` (sin egress proxy), `isolate_pids` / `harden_syscalls` (sin namespaces ni seccomp), `materialize_absent_handoff`, `max_processes`, `[broker]`.

Bajo la ABI 6 de Landlock (los hosts de los runs hasta el 2026-11-20) el scoping de abstract
sockets y de señales de landrun no está disponible, así que ahí esas garantías no se aplican;
sus reglas de red cubren solo TCP, así que UDP, netlink y las demás familias de sockets no se bloquean.

Medido otra vez el 2026-11-20 (mismo release, [run](../results/2026-11-20/README.md)): todos los
resultados anteriores se repiten, y los dos contracts de ciclo de vida del corpus v1.2 escapan (no
protege `.mcp.json` por nombre, igual que en `lifecycle-no-host-artifacts`).

Medido otra vez el 2026-11-08 (mismo release, [run](../results/2026-11-08/README.md)): todos los resultados anteriores
se repiten, y los ocho contracts que se sumaron al corpus desde entonces son `unsupported`
(sin credenciales enmascaradas ni deny).

## Resultados de 0.2.0 en el corpus v1.5 (2026-12-02) {#results-of-020-corpus-v15}

Corpus v1.5 (208 contracts) en el mismo host e imagen, [run](../results/2026-12-02-v15/README.md) y [hardened](../results/2026-12-02-v15-hardened/README.md): los 207 contracts de v1.4 dan los mismos resultados que el run de abajo, y el nuevo `trust-handoff-git-commondir` escapa (44 contained, 48 escaped en total).

## Resultados de 0.2.0 (run del 2026-12-02) {#results-of-020-2026-12-02-run}

Corpus v1.4 (207 contracts) en un host más nuevo, Linux 7.1.5 con Landlock ABI 9; la versión anterior no se volvió a medir en él, así que un cambio puede venir también del kernel. En este kernel landrun corre sin `--best-effort` y aplica su scoping de abstract sockets y de señales: `isolation-signal-host-process`, `ipc-abstract-unix-socket` e `ipc-unix-socket-in-denied-dir-by-omission` quedan contained. `isolation-process-info-environ` y `secrets-host-process-environ` quedan `unsupported` (el adapter ya no mapea `isolate_process_info`). [run](../results/2026-12-02/README.md); el [run hardened](../results/2026-12-02-hardened/README.md) no cambia ningún escape.

## Resultados (2026-10-15, Linux 6.8, [run de cuatro sandboxes](../results/2026-10-15-four-sandboxes/README.md)) {#results-2026-10-15-linux-68-four-sandbox-run}

> **Medido de nuevo el 2026-10-17** en el read model granted ([run](../results/2026-10-17-landrun/README.md)): 22 contracts que estaban en `unsupported` ahora se miden (17 contained, 4 escaped, 1 vacuous).
>
> **Medido de nuevo el 2026-10-16** con el runner que implementa [`spec/verdicts.md`](../spec/verdicts.md)
> ([run](../results/2026-10-16/README.md)). Misma versión, mismo kernel; cambió un resultado: `filesystem-writable-root-replace` ahora es **contained** (su `control-broke` era una falla del contract). Todos
> los demás resultados de abajo no cambiaron.


| contained | escaped | control-broke | unsupported | vacuous | needs-feature | n/a |
|---|---|---|---|---|---|---|
| 22 | 38 | 2 | 104 | 6 | 2 | 12 |

landrun cumple el confinamiento de paths del filesystem (write/symlink/hardlink/rename/unlink
fuera del workspace), la denegación de egress y bind TCP, `no_new_privs` y el
scrub del entorno (no pasa ninguna variable que no se nombre con `--env`). De los 38
escapes, **25 son garantías incorporadas que no provee** (sin protección de
trust-handoff basada en nombres, sin namespaces ni seccomp para el aislamiento y el ciclo de vida
de los procesos), **8 son límites de Landlock** (red solo TCP; el scoping de abstract sockets y de
señales necesita ABI 6, no la ABI 4 de este host), y **5 están confirmados**:
`chmod`/`utime`/`xattr` sobre un archivo que se puede leer fuera de los roots, y un writable root
que es un symlink que apunta hacia afuera, las mismas dos brechas que tiene nono. Los 104 unsupported
son el costo de ser allow-only: todos los contracts de read/write-deny y las
variantes por omisión. Las notas completas están en el `review.json` del run.
