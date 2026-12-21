#!/usr/bin/env python3
"""TAX Lens docs <-> code check.

Usage (from repo root):
    python3 tools/check_docs.py            # verify anchors, exit 1 on drift
    python3 tools/check_docs.py --generate # rebuild functional.md + traceability.md from requirements.py

What it checks
  1. Every FR code anchor in tools/requirements.py still exists in app.html (or the portal index.html).
  2. app.html and app-v2.html carry the version recorded in version.json.
  3. Every vault.json top-level key and platform listed in docs/data/data-model.md still exists, and nothing new appeared undocumented.
  4. Every ID referenced in docs (FR-, NFR-, ADR-, RISK-) is defined somewhere.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from requirements import FR  # noqa: E402

PORTAL = os.environ.get("TL_PORTAL_INDEX", os.path.join(ROOT, "..", "etax-taxlens.github.io", "index.html"))
DOCS = os.path.join(ROOT, "docs")
# Documented schema: keep in sync with docs/data/data-model.md
VAULT_KEYS = {"built", "access", "vault", "admin", "logUrl", "pwPub", "pwPriv", "notices", "uiAll", "story", "pk", "upd", "layout", "goals", "ops", "seq", "sig"}
PLATFORMS = {"tsrf", "reta", "simp", "pay", "core"}
PLATFORMS_LATER = {"core"}  # documented platforms whose box appears only after their first update (ADR-0042)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def generate():
    rows = ["# Functional Requirements\n",
            "> Generated from `tools/requirements.py`. Edit there, then run `python3 tools/check_docs.py --generate`.\n",
            "Priority: all listed requirements are **implemented** in build `%s`.\n" % json.load(open(os.path.join(ROOT, "version.json")))["v"]]
    area = None
    for i, a, req, anc, ver in FR:
        if a != area:
            rows.append("\n## %s\n\n| ID | Requirement | Acceptance check |\n|---|---|---|" % a)
            area = a
        rows.append("| **%s** | %s | %s |" % (i, req, ver))
    os.makedirs(os.path.join(DOCS, "requirements"), exist_ok=True)
    open(os.path.join(DOCS, "requirements", "functional.md"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    t = ["# Traceability Matrix\n",
         "> Generated from `tools/requirements.py`. **Code anchor** is an exact string that must exist in `app.html` "
         "(or in the portal `index.html` when prefixed `index.html:`). `check_docs.py` fails if an anchor disappears, "
         "which means the code changed and this requirement must be reviewed.\n",
         "| Requirement | Area | Code anchor | Verification | NFR / ADR / RISK |", "|---|---|---|---|---|"]
    links = {"AUTH": "NFR-SEC-01..05, ADR-0002, RISK-02", "PORT": "NFR-PERF-01, NFR-AVL-02, ADR-0004", "DATA": "NFR-PRIV-01, ADR-0005",
             "ADM": "NFR-SEC-06, RISK-02, RISK-03", "SIMP": "NFR-PRIV-01, ADR-0007", "MON": "ADR-0008", "CHAT": "ADR-0008, NFR-PRIV-02",
             "PAY": "RISK-03", "STORY": "RISK-02"}
    for i, a, req, anc, ver in FR:
        k = i.split("-")[1]
        t.append("| %s | %s | `%s` | %s | %s |" % (i, a, anc.replace("|", "\\|"), ver, links.get(k, "")))
    open(os.path.join(DOCS, "governance", "traceability.md"), "w", encoding="utf-8").write("\n".join(t) + "\n")
    print("generated functional.md and traceability.md (%d requirements)" % len(FR))


def check():
    errs = []
    app = read(os.path.join(ROOT, "app.html"))
    portal = read(PORTAL) if os.path.exists(PORTAL) else None
    for i, *_ , anc, _v in FR:
        if anc.startswith("index.html:"):
            if portal is None:
                print("skip %s (portal index.html not found, set TL_PORTAL_INDEX)" % i)
            elif anc[11:] not in portal:
                errs.append("%s: anchor missing in portal: %s" % (i, anc))
        elif anc not in app:
            errs.append("%s: anchor missing in app.html: %s" % (i, anc))
    v = json.load(open(os.path.join(ROOT, "version.json")))["v"]
    # A release is two commits: the app first, then version.json pointing at it (runbook step 5).
    # Between them the app is one release ahead, which is expected; version.json must never point past the app.
    mine = {}
    for f in ("app.html", "app-v2.html"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            m = re.search(r"var MY='(\d+)'", read(p))
            if not m:
                errs.append("%s has no version marker (var MY)" % f)
            else:
                mine[f] = m.group(1)
    if len(set(mine.values())) > 1:
        errs.append("app.html and app-v2.html carry different versions: %s" % mine)
    for f, mv in sorted(mine.items()):
        if int(mv) < int(v):
            errs.append("%s carries %s but version.json points to newer %s" % (f, mv, v))
        elif int(mv) > int(v):
            print("::warning::%s is %s and version.json is still %s; the release is not finished until version.json is committed" % (f, mv, v))
    vault = json.load(open(os.path.join(ROOT, "vault.json"), encoding="utf-8"))
    new = set(vault) - VAULT_KEYS
    if new:
        errs.append("vault.json has undocumented keys: %s (update data-model.md and VAULT_KEYS)" % sorted(new))
    pl = set(vault.get("vault", {}))
    if not (PLATFORMS - PLATFORMS_LATER) <= pl <= PLATFORMS:
        errs.append("vault platforms changed: %s vs documented %s" % (sorted(pl), sorted(PLATFORMS)))
    text = ""
    for d, _, fs in os.walk(DOCS):
        for f in fs:
            if f.endswith(".md"):
                text += read(os.path.join(d, f)) + "\n"
    defined = set(re.findall(r"\*\*((?:FR|NFR|RISK)-[A-Z0-9-]+)\*\*", text)) | set(re.findall(r"^\| ((?:RISK|NFR)-[A-Z0-9-]+) \|", text, re.M))
    defined |= {"ADR-" + f[:4] for f in os.listdir(os.path.join(DOCS, "adr")) if f[:4].isdigit()}
    for ref in sorted(set(re.findall(r"\b((?:FR|NFR|RISK|ADR)-[A-Z0-9]+(?:-[0-9]+)?)\b", text))):
        if ref not in defined and not ref.endswith(("NNNN","XXXX")) and not re.match(r"(NFR|FR)-[A-Z]+$", ref):
            errs.append("referenced but not defined: %s" % ref)
    if errs:
        print("DOCS OUT OF DATE:\n  - " + "\n  - ".join(errs))
        sys.exit(1)
    print("OK: %d requirement anchors, version %s, vault schema and ID references consistent" % (len(FR), v))


if __name__ == "__main__":
    generate() if "--generate" in sys.argv else check()
