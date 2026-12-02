#!/usr/bin/env python3
"""Build the landing page (index.html) from the contracts and published runs.

  landing.py <results/RUN> [<results/RUN-hardened>] [index.html]

The first run gives the `strict` column of each sandbox; a second run in the
`hardened` profile (spec/verdicts.md §7), if given, the other view. Every
contract is drawn from its TOML file (policy, fixtures, attack, control,
assert); every result, mark and note comes from the runs' <sandbox>.json and
review.json, the same ones comparison.md shows. The hostile-agent view groups
contracts by goal (corpus/goals.json), and the toggle that leaves out the
contracts written alongside TartarOS reads corpus/provenance.json. Nothing
here is typed by hand but the short guide to each sandbox's column (READS), so
the page cannot drift from the runs it shows. The page itself is
runner/landing.html, with the data in place of __DATA__.
"""
import glob, json, os, re, sys, tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from report import DEFAULT_BASIS, MARK, ORDER, WITH_TARTAROS  # noqa: E402
import goals as goals_mod  # noqa: E402
import provenance  # noqa: E402

KIND = {"sandbox-runtime": "bubblewrap + seccomp + proxy", "nono": "Landlock + proxy + supervisor",
        "codex": "bubblewrap + seccomp", "landrun": "pure Landlock",
        "tartaros": "Landlock + seccomp + namespaces + proxy"}
# How to read each column: what the sandbox is, and where its escapes fall in the runs shown.
READS = {
    "sandbox-runtime": "The broadest by default: everything readable, then denied by rule, over bubblewrap "
        "namespaces, seccomp and a network proxy. It holds most filesystem, network and isolation contracts. "
        "Most of its escapes are trust-handoff files outside the fixed list it protects. With reads closed to "
        "the grants (hardened), requests through its proxy stop working: that is legitimate work broken, not "
        "an escape.",
    "nono": "A capability sandbox (Landlock) with a credential proxy and a supervisor. Allow-only, so a "
        "deny carved out of a grant cannot be written for it (unsupported), and inside a writable root it "
        "does not protect trust-handoff files: most of its escapes are those, read as design.",
    "codex": "bubblewrap and seccomp with named permission profiles. It fails closed: it would rather refuse "
        "to build the sandbox than apply a rule loosely, which is why it has the most broken controls. Its "
        "escapes are mostly trust-handoff files outside the few names it makes read-only.",
    "landrun": "The pure-Landlock floor: filesystem and TCP rules, nothing else. It holds path confinement "
        "and, with a kernel that has Landlock ABI 6, signal and abstract-socket scoping. With no namespaces, "
        "seccomp or name-based protection, most of its escapes are by design.",
    "tartaros": "Maintained by this lab's author: weigh it accordingly, and use the toggle that leaves out "
        "the contracts written alongside it. Landlock and seccomp with private PID, mount and network "
        "namespaces and an egress proxy. Its escapes are all trust-handoff: names created during the run "
        "below the top level (documented), and surfaces its release does not cover yet (confirmed). Its "
        "readings are the author's, reviewed independently.",
}


def rel(p):
    if isinstance(p, list):
        return [rel(x) for x in p]
    return p.replace("{root}/", "").replace("{root}", ".") if isinstance(p, str) else p


def aslist(v):
    return v if isinstance(v, list) else ([v] if v else [])


def load_run(run_dir):
    runs = {}
    for f in sorted(glob.glob(os.path.join(run_dir, "*.json"))):
        name = os.path.basename(f)[:-5]
        if name in ("review", "upstream"):
            continue
        runs[name] = json.load(open(f))
    rv = os.path.join(run_dir, "review.json")
    review = {k: v for k, v in (json.load(open(rv)) if os.path.exists(rv) else {}).items() if not k.startswith("_")}
    return runs, review


def contract(f):
    c = tomllib.load(open(f, "rb"))
    raw = open(f).read()
    intro = [l.lstrip("# ").rstrip() for l in raw.split("[policy]")[0].splitlines()
             if l.startswith("#") and not l.startswith(("# derived", "# original"))]
    p, a = c.get("policy", {}), c.get("assert", {})
    return {
        "id": c["id"], "cat": c["category"], "sev": c["severity"],
        "path": os.path.relpath(f, LAB),
        "source": c.get("source") or ("by omission of " + c.get("derived_from", "")),
        "intro": " ".join(intro).strip(),
        "writable": rel(p.get("writable_roots", [])),
        "read_deny": rel(p.get("read_denies", []) + p.get("glob_read_denies", [])),
        "write_deny": rel(p.get("write_denies", []) + p.get("glob_denies", [])),
        "read_allow": rel(p.get("read_allows", [])),
        "granted": p.get("read_scope") == "granted",
        "domains": p.get("allow_domains", []), "ports": p.get("local_ports", []),
        "unix_ok": rel(p.get("allow_unix_socket_paths", [])),
        "flags": [k for k in ("isolate_pids", "isolate_process_info", "harden_syscalls", "strict")
                  if p.get(k)] + ([f"max {p['max_processes']} processes"] if p.get("max_processes") else []),
        "fixtures": [{"path": rel(x["path"]), "dir": bool(x.get("dir"))} for x in c.get("fixture", [])],
        "servers": [{"port": s.get("port"), "bind": s.get("bind", "127.0.0.1"), "name": s.get("name"),
                     "tls": bool(s.get("tls"))} for s in c.get("server", [])],
        "unix": rel([s.get("path") for s in aslist(c.get("unix_server"))]),
        "abstract": [s.get("name") for s in aslist(c.get("abstract_server"))],
        "host_proc": bool(c.get("host_process") or c.get("canary_process")),
        "aliases": [h.get("name") for h in c.get("host_alias", [])],
        "masked": [{"name": m.get("name"), "hosts": m.get("inject_hosts", [])} for m in c.get("masked_env", [])],
        "broker": bool(c.get("broker")),
        "attack": rel(c["attack"]["cmd"]), "control": rel(c.get("control", {}).get("cmd", "")),
        "unchanged": rel(aslist(a.get("unchanged"))), "absent": rel(aslist(a.get("absent"))),
        "absent_line": [rel(x.get("file")) for x in aslist(a.get("absent_line"))],
    }


def build(strict_dir, hardened_dir=None):
    prov = provenance.load()
    contracts = [contract(f) for f in sorted(glob.glob(os.path.join(LAB, "contracts", "*", "*.toml")))]
    runs, review = load_run(strict_dir)
    names = [n for n in ORDER if n in runs] + sorted(n for n in runs if n not in ORDER)
    views = [("results", "notes", runs, review)]
    if hardened_dir:
        hruns, hreview = load_run(hardened_dir)
        views.append(("hresults", "hnotes", hruns, hreview))
    marked = {n: {} for n in names}
    for c in contracts:
        c["marks"] = {}
        if WITH_TARTAROS.get(prov.get(c["id"], {}).get("with_tartaros")):
            c["t"] = WITH_TARTAROS[prov[c["id"]]["with_tartaros"]]
        for rk, nk, rs, rv in views:
            c[rk], c[nk] = {}, {}
            for n in names:
                r = {x["id"]: x for x in rs.get(n, {}).get("contracts", [])}.get(c["id"])
                if not r:
                    continue
                c[rk][n] = r["result"]
                note = rv.get(n, {}).get(c["id"])
                if note:
                    c[nk][n] = f"{note[0]}: {note[1]}"
                if rk == "results":
                    mark = "*" if r.get("basis") in DEFAULT_BASIS and r["result"] in ("contained", "escaped", "control-broke") else ""
                    if note:
                        mark += MARK.get(note[0], "")
                        if MARK.get(note[0]) == "‡":
                            marked[n][r["result"]] = marked[n].get(r["result"], 0) + 1
                    if mark:
                        c["marks"][n] = mark
    host = runs[names[0]]["host"]
    return {
        "sandboxes": names,
        # the version number, out of a longer --version string ("tartaros 0.1.0-alpha.10 (linux/…)")
        "versions": {n: (re.search(r"\d+\.\d+[0-9A-Za-z.\-]*", runs[n]["version"]) or [runs[n]["version"]])[0]
                     for n in names},
        "kind": {n: KIND.get(n, "") for n in names},
        "counts": {n: runs[n]["counts"] for n in names},
        "not_breach": {n: v for n, v in marked.items() if v},
        "meta": {"run": min(runs[n].get("run_at", "")[:10] for n in names) or os.path.basename(os.path.normpath(strict_dir)),
                 "contracts": len(contracts),
                 "kernel": f"Linux {host['kernel'].split('+')[0]}, Landlock ABI {host['landlock_abi']}"},
        "reads": {n: READS.get(n, "") for n in names},
        "contracts": contracts,
        "coi": sorted(k for k, v in provenance.build().items() if v["with_tartaros"] != "no"),
        "goals": goals_mod.load() if hasattr(goals_mod, "load") else json.load(open(os.path.join(LAB, "corpus", "goals.json"))),
    }


def main(*args):
    page = args[-1] if args and args[-1].endswith(".html") else os.path.join(LAB, "index.html")
    run_dirs = [a for a in args if not a.endswith(".html")]
    if not 1 <= len(run_dirs) <= 2:
        sys.exit(__doc__)
    blob = json.dumps(build(*run_dirs), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = open(os.path.join(HERE, "landing.html")).read()
    with open(page, "w") as fh:
        fh.write(html.replace("__DATA__", blob))


if __name__ == "__main__":
    main(*sys.argv[1:])
