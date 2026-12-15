"""Build BankHK in both client formats. No third-party Python packages."""
import re
import time
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1] / "BankHK"
BASE = "https://raw.githubusercontent.com/"
SOURCES = {
    "classical": "Accademia/Additional_Rule_For_Clash/main/Bank/BankHK.yaml",
    "domains": "Accademia/Additional_Rule_For_Clash/main/Bank/BankHK_Domain.yaml",
    "list": "HenryChiao/the_clash_ruleset/main/The_Location_rule-set/Bank_rule-set/bank-hk.list",
}
# The portable equivalents are supplied by the classical feed and local.txt.
WILDCARDS = {"+.vam-hk.*.vv1865.com", "+.standchartbank.*.*.*", "+.standchartbank.*.*"}
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"


def fetch(path):
    for attempt in range(3):
        try:
            with urlopen(BASE + path, timeout=25) as response:
                return response.read(1_000_001).decode("utf-8-sig")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def parse(text, source):
    if len(text.encode()) > 1_000_000:
        raise ValueError("Oversized source: " + source)
    lines = [s for line in text.splitlines() if (s := line.split("#", 1)[0].strip())]
    yaml = source in ("classical", "domains")
    if yaml and (not lines or lines.pop(0) != "payload:"):
        raise ValueError("Missing payload: " + source)
    rules = set()
    for item in lines:
        if yaml:
            if not item.startswith("- "):
                raise ValueError("Unsupported YAML in " + source)
            item = item[2:].strip()
        if item[:1] in ("'", '"') and item.endswith(item[0]):
            item = item[1:-1]
        if source == "domains":
            if item in WILDCARDS:
                continue
            kind = "DOMAIN-SUFFIX" if item.startswith(("+.", ".")) else "DOMAIN"
            host = item.removeprefix("+.")
        else:
            kind, host = (field.strip() for field in item.split(","))
        host = host.lower()
        if kind == "DOMAIN-SUFFIX":
            host = host.removeprefix(".")
        if kind == "DOMAIN-KEYWORD" and host == "standchartbank":
            rules.add((kind, host))
            continue
        if (kind not in ("DOMAIN", "DOMAIN-SUFFIX") or len(host) > 253
                or not re.fullmatch(rf"{LABEL}(?:\.{LABEL})+", host)
                or host in {"com.hk", "com.cn", "co.uk", "net.hk", "org.hk"}):
            raise ValueError("Unsupported bank rule in " + source)
        rules.add((kind, host))
    if len(rules) < (1 if source == "local" else 8):
        raise ValueError("Incomplete source: " + source)
    return rules


def reduce_rules(rules):
    suffixes = {h for k, h in rules if k == "DOMAIN-SUFFIX"}
    return {(k, h) for k, h in rules
            if not (k == "DOMAIN" and h in suffixes)
            and not any(h.endswith("." + s) for s in suffixes)}


def main():
    rules = parse((ROOT / "local.txt").read_text(encoding="utf-8"), "local")
    for name, path in SOURCES.items():
        batch = parse(fetch(path), name)
        print(name, len(batch))
        rules.update(batch)
    rules = reduce_rules(rules)
    old = (ROOT / "BankHK.yaml").read_text(encoding="utf-8").splitlines()
    previous = [tuple(line[4:].split(",")) for line in old if line.startswith("  - ")]
    if len(rules) < max(30, len(previous) * 0.8) or len(rules - set(previous)) > 40:
        raise ValueError("Unusual change in bank coverage; review upstream")
    # Existing order and comments are presentation only, never a source of rules.
    yaml, qx = ["payload:"], []
    pending = set(rules)

    def emit(key):
        kind, host = key
        yaml.append(f"  - {kind},{host}")
        qx.append(f"{kind.replace('DOMAIN', 'HOST')},{host},direct")
        pending.remove(key)

    for line in old:
        if line.startswith("  # "):
            yaml.append(line)
            qx.append(line.strip())
        elif line.startswith("  - "):
            key = tuple(line[4:].split(","))
            if key in pending:
                emit(key)
    if pending and "  # 上游新增" not in yaml:
        yaml.append("  # 上游新增")
        qx.append("# 上游新增")
    for key in sorted(pending):
        emit(key)
    for ext, lines in (("yaml", yaml), ("list", qx)):
        (ROOT / ("BankHK." + ext)).write_bytes(("\n".join(lines) + "\n").encode())
    print("BankHK", len(rules))


if __name__ == "__main__":
    main()
