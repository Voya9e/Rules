"""Import only exact Apple Music API hosts; leave media to AppleCDN."""
import re
import time
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1] / "AppleMusicAPI"
URL = "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/apple-music"
# Missing regional labels are OK. Broad suffixes, third parties and media are not.
API = re.compile(r"(?:(?:amp-api(?:-[a-z]{2,5})?|play|api)\.)?music\.apple\.com|play\.itunes\.apple\.com")
MEDIA = re.compile(r"cdn|audio|video|stream|image|asset|media|mvod|aod")


def fetch():
    for attempt in range(3):
        try:
            with urlopen(URL, timeout=25) as response:
                return response.read(250_001).decode("utf-8-sig")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def parse(text):
    if len(text.encode()) > 250_000:
        raise ValueError("Oversized Apple Music feed")
    hosts = set()
    for line in text.splitlines():
        fields = line.partition("#")[0].split()
        if not fields or not fields[0].startswith("full:"):
            continue
        host = fields[0][5:].lower()
        if API.fullmatch(host) and not MEDIA.search(host):
            hosts.add(host)
    if not {"music.apple.com", "amp-api.music.apple.com"} <= hosts or len(hosts) > 30:
        raise ValueError("Unexpected Apple Music feed; keeping existing files")
    return hosts


def main():
    hosts = parse(fetch())
    # Keep this playback authorization host from the original configuration.
    hosts.add("play.itunes.apple.com")
    previous = (ROOT / "AppleMusicAPI.yaml").read_text(encoding="utf-8").splitlines()
    ordered = [line[11:] for line in previous if line.startswith("  - DOMAIN,")]
    ordered = list(dict.fromkeys(h for h in ordered if h in hosts)) + sorted(hosts - set(ordered))
    yaml = "payload:\n" + "".join(f"  - DOMAIN,{h}\n" for h in ordered)
    qx = "".join(f"HOST,{h},AppleMusic\n" for h in ordered)
    (ROOT / "AppleMusicAPI.yaml").write_bytes(yaml.encode())
    (ROOT / "AppleMusicAPI.list").write_bytes(qx.encode())
    print("AppleMusicAPI", len(ordered))


if __name__ == "__main__":
    main()
