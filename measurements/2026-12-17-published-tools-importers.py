import json, re, subprocess, collections
from pathlib import Path
R = Path("/home/akien/dev/src/cairn")
tools = sorted(str(p.parent.relative_to(R)) for p in R.glob("cairn/devices/*/tools/*/intention+why.json")
               if json.loads(p.read_text()).get("published_by_device") is True)
files = subprocess.run(["git", "ls-files", "*.py", "bin/*", "skills/*"], cwd=R, capture_output=True, text=True).stdout.split()


def where(f):
    p = f.split("/")
    if f.startswith("cairn/devices/"):
        return "device:" + p[2]
    if f.startswith("cairn/machines/"):
        return "machine:" + p[2]
    if f.startswith("cairn/tools/"):
        return "tool:" + p[2]
    return p[0] if len(p) > 1 else f


rows = []
for t in tools:
    mod = t.replace("/", ".")
    par, leaf = mod.rsplit(".", 1)
    pat = re.compile(r"(?:from|import)\s+" + re.escape(mod) + r"\b|from\s+" + re.escape(par) + r"\s+import\s+\(?[^)\n]*\b" + leaf + r"\b")
    own = t.split("/")[2]
    users, proofs = collections.Counter(), collections.Counter()
    for f in files:
        if f.startswith(t + "/"):
            continue
        try:
            s = (R / f).read_text(errors="ignore")
        except Exception:
            continue
        if not pat.search(s):
            continue
        (proofs if "/proofs/" in f else users)[where(f)] += 1
    other = sorted({w[7:] for w in list(users) + list(proofs) if w.startswith("device:") and w != "device:" + own})
    other_np = sorted({w[7:] for w in users if w.startswith("device:") and w != "device:" + own})
    rows.append({"tool": t, "in_device": own,
                 "other_devices_importing_non_proof": other_np,
                 "other_devices_importing_any": other,
                 "importer_files_by_place_non_proof": dict(sorted(users.items())),
                 "importer_files_by_place_proofs": dict(sorted(proofs.items()))})
json.dump(rows, open("/tmp/claude-1000/s/566862833287/scratchpad/pubtools.json", "w"), indent=2)
for r in rows:
    np = r["importer_files_by_place_non_proof"]
    print(f"{r['tool']}\n   other devices (non-proof) {len(r['other_devices_importing_non_proof'])}: {r['other_devices_importing_non_proof']}"
          f"\n   other devices (incl proofs) {len(r['other_devices_importing_any'])}; non-device places: "
          f"{ {k: v for k, v in np.items() if not k.startswith('device:')} }; own-device files {np.get('device:' + r['in_device'], 0)}")
print(len(rows), "published tools")
