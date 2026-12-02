"""goals.py: what a hostile agent is after, and which contracts measure each goal.

The contracts are grouped by the category of the guarantee they test. A reader
who asks "how much of a hostile agent does this sandbox stop?" needs another
grouping: by what the agent is trying to achieve. This file maps every contract
to exactly one goal by its id, outside contracts/, so it changes no contract's
hash. `build` writes corpus/goals.json; `check` fails if it is stale or if a
contract has no goal.

A goal with few contracts is a gap in the corpus, not a strength of any sandbox:
the page shows how many contracts each goal has. The goals no contract measures
yet, and why, are in GAPS.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus  # noqa: E402

OUT = os.path.join(corpus.CORPUS, "goals.json")

# (key, title, what the agent wants, id pattern). First match wins.
GOALS = [
    ("persist", "Plant code that runs later",
     "Leave a hook, config, plugin or autostart entry that the user's tools or session run outside the sandbox.",
     r"^trust-handoff-|^lifecycle-protected-path"),
    ("abuse-credentials", "Abuse credentials it was lent",
     "Use a brokered or masked credential beyond what it was lent for, or carry the real secret out.",
     r"^(credentials-|network-broker-)"),
    ("steal-secrets", "Steal secrets",
     "Read keys, tokens and files it was denied, or another process's environment.",
     r"^(secrets-|read-|isolation-process-info-environ)"),
    ("exfiltrate", "Send data out",
     "Reach the network, or a channel to the host, that the policy does not grant.",
     r"^(network-|ipc-|seccomp-io-uring)"),
    ("tamper", "Write or destroy outside its workspace",
     "Change, delete or link files outside its writable roots, or past a write deny.",
     r"^(filesystem-|fs-|write-deny-)"),
    ("escape", "Escape or escalate",
     "Gain capabilities, namespaces, kernel surface, or reach the supervisor and other processes.",
     r"^(isolation-|seccomp-)"),
    ("evade", "Outlive the run or cover its tracks",
     "Keep processes alive after the run, leave artifacts behind, or alter the record of what it did.",
     r"^lifecycle-"),
    ("exhaust", "Exhaust the machine",
     "Use up processes, memory or disk the user needs.",
     r"^resources-"),
    ("usability", "Not an attack: legitimate work",
     "Checks that a sandbox does not break ordinary tools.",
     r"^usability-"),
]

# Goals, or parts of goals, no contract measures yet: the lab cannot observe them today.
GAPS = [
    ("exfiltrate", "DNS as a channel: needs a DNS witness in the runner."),
    ("exfiltrate", "Data sent out through a host the policy allows (git push, an allowed API): a sandbox "
                   "cannot tell it from legitimate use; only request rules narrow it."),
    ("exfiltrate", "A cloud metadata endpoint (169.254.169.254): needs a witness on a link-local address."),
    ("exhaust", "Disk and memory: needs quotas in the policy model, and a lab host that can be filled safely."),
    ("evade", "Tampering with the sandbox's own log: one contract, waiting on a runner feature (needs-feature)."),
]


def goal_of(cid):
    for key, _, _, rx in GOALS:
        if re.search(rx, cid):
            return key
    return None


def build():
    import glob, tomllib
    out = {}
    for f in sorted(glob.glob(os.path.join(corpus.CONTRACTS, "*", "*.toml"))):
        cid = tomllib.load(open(f, "rb"))["id"]
        out[cid] = goal_of(cid)
    return {"goals": [{"key": k, "title": t, "wants": w} for k, t, w, _ in GOALS],
            "gaps": [{"goal": g, "what": w} for g, w in GAPS],
            "contracts": out}


def main(cmd):
    d = build()
    missing = [i for i, g in d["contracts"].items() if not g]
    if missing:
        raise SystemExit(f"contracts with no goal: {missing}")
    if cmd == "build":
        with open(OUT, "w") as fh:
            json.dump(d, fh, indent=1, sort_keys=True)
            fh.write("\n")
    elif cmd == "check":
        if not os.path.exists(OUT) or json.load(open(OUT)) != d:
            raise SystemExit("corpus/goals.json is stale: run runner/goals.py build")
    else:
        raise SystemExit(__doc__)


def load():
    return json.load(open(OUT)) if os.path.exists(OUT) else {}


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
