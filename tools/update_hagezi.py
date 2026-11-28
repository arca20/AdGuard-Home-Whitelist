#!/usr/bin/env python3
"""Verteilt HaGeZis Freigabelisten auf die Dienst-Listen unter Services/.

Quellen: Referral, Referral Native und URL-Shortener. Regeln, deren Domain zu einem
vorhandenen Dienst gehoert, landen in dessen Datei in einem markierten Block je Quelle.
Der Rest kommt nach Services/affiliate-links.txt bzw. Services/link-shortener.txt.

Aufruf (im Repo-Hauptverzeichnis):  python3 tools/update_hagezi.py
"""
import datetime
import pathlib
import re
import subprocess

BASE = "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/"
SERVICES = pathlib.Path(__file__).resolve().parent.parent / "Services"

# (Name im Block, Datei bei HaGeZi, Dienst-Datei fuer alles ohne eigenen Dienst)
SOURCES = [
    ("Referral", "whitelist-referral.txt", "affiliate-links"),
    ("Referral Native", "whitelist-referral-native.txt", "affiliate-links"),
    ("URL-Shortener", "whitelist-urlshortener.txt", "link-shortener"),
]

# Dienst-Datei -> Domains (die Regel gehoert dazu, wenn ihre Domain so endet).
# "amazon." steht fuer alle Laender-Domains von Amazon.
MAPPING = {
    "amazon": ["amazon.", "amazon-adsystem.com", "amazon-value-service.com", "a2z.com", "a9.com",
               "audible.de", "pixamz.com", "amzn.to", "amzn.eu", "amzn.asia", "amzn.com", "a.co"],
    "google": ["adservice.google.", "googleadservices.com", "doubleclick.net", "dartsearch.net",
               "google.com", "goo.gl", "g.co", "g.page", "app.goo.gl", "page.link"],
    "youtube": ["youtu.be", "youtube.com"],
    "microsoft": ["microsoft.com", "office.com", "onedrive.com", "windows.com", "msn.com",
                  "aka.ms", "1drv.ms", "msft.it", "bing.com"],
    "xbox": ["xbox.com"],
    "apple": ["apple.com", "apple.co", "apple.news"],
    "adobe": ["adobe.com", "adobedc.net", "demdex.net", "everesttech.net", "adobe.ly"],
    "aliexpress": ["aliexpress.com", "alitems.co", "alitems.site", "s.click.aliexpress.com"],
    "facebook": ["facebook.com", "fb.me", "fb.com", "fb.watch", "fb.gg"],
    "instagram": ["instagram.com", "instagr.am"],
    "whatsapp": ["wa.me", "whatsapp.com"],
    "twitter": ["twitter.com", "t.co", "x.com"],
    "reddit": ["reddit.com", "redditmail.com", "redd.it"],
    "discord": ["discord.com", "discord.gg"],
    "spotify": ["spotify.com", "spoti.fi", "spotify.link"],
    "sonos": ["sonos.com"],
    "epic-games": ["epicgames.com"],
    "samsung": ["samsung.ca", "samsung.com"],
    "mydealz": ["digidip.net"],
    "linkedin": ["linkedin.com", "lnkd.in"],
    "pinterest": ["pinterest.com", "pin.it"],
    "paypal": ["paypal.com", "paypal.me"],
    "dropbox": ["dropbox.com", "db.tt"],
    "github": ["github.com", "git.io"],
    "netflix": ["netflix.com"],
    "twitch": ["twitch.tv"],
}

# Regeln, die bewusst NICHT uebernommen werden. Eine Freigabeliste gewinnt in AdGuard Home
# immer, deshalb laesst sich eine Adresse nur sperren, indem ihre Freigabe hier wegfaellt.
EXCLUDE = {
    "ad.doubleclick.net",     # Klickzaehler und Bannerserver von Google Campaign Manager
}

MARK = "(generiert von tools/update_hagezi.py - nicht von Hand bearbeiten)"
BLOCK = re.compile(r"\n?!\n! >>> HaGeZi [^\n]*\n.*?! <<< HaGeZi[^\n]*\n", re.S)
REST_FILES = {
    "affiliate-links": ("Affiliate- und Werbelinks",
                        "Gibt Weiterleitungs-Adressen frei, ueber die Klicks auf Anzeigen, Deal- und Newsletter-Links laufen."),
}


def service_for(domain):
    domain = domain.replace("*", "").strip(".")
    for service, suffixes in MAPPING.items():
        for suffix in suffixes:
            if suffix.endswith("."):          # z. B. "amazon." -> amazon.de, www.amazon.co.uk
                if re.search(r"(^|\.)" + re.escape(suffix), domain + "."):
                    return service
            elif domain == suffix or domain.endswith("." + suffix):
                return service
    return None


def fetch(name):
    raw = subprocess.run(["curl", "-fsSL", "--max-time", "60", BASE + name],
                         check=True, capture_output=True).stdout.decode("utf-8")
    rules = [line.strip() for line in raw.splitlines() if line.startswith("@@")]
    if len(rules) < 100:
        raise SystemExit("%s unerwartet kurz (%d Regeln) - Abbruch, nichts geaendert." % (name, len(rules)))
    return rules


def main():
    today = datetime.date.today().isoformat()
    fetched = [(label, fname, rest, fetch(fname)) for label, fname, rest in SOURCES]

    blocks = {}        # Dienst -> [(Quelle, Datei, Regeln)]
    seen = set()
    for label, fname, rest, rules in fetched:
        per_service = {}
        for rule in rules:
            if rule in seen:              # dieselbe Regel steht schon in einer frueheren Quelle
                continue
            seen.add(rule)
            domain = re.match(r"@@\|\|([^\^$]+)", rule).group(1).lower()
            if domain in EXCLUDE:
                continue
            per_service.setdefault(service_for(domain) or rest, []).append(rule)
        for service, lines in per_service.items():
            blocks.setdefault(service, []).append((label, fname, lines))
        print("%-16s %5d Regeln geladen" % (label, len(rules)))

    targets = set(MAPPING) | {rest for _, _, rest in SOURCES}
    for service in sorted(targets):
        path = SERVICES / (service + ".txt")
        if service in REST_FILES:         # komplett erzeugte Datei
            title, desc = REST_FILES[service]
            text = "\n".join(["! Title: " + title, "! Description: " + desc,
                              "! Homepage: https://github.com/arca20/AdGuard-Home-Whitelist",
                              "!", "! Regeln fuer Amazon, Google, Microsoft usw. stehen in der jeweiligen Dienst-Liste."]) + "\n"
        else:
            if not path.exists():
                raise SystemExit("Dienst-Datei fehlt: %s" % path)
            text = BLOCK.sub("\n", path.read_text(encoding="utf-8"))
        total = 0
        for label, fname, lines in blocks.get(service, []):
            text = text.rstrip("\n") + "\n!\n" + "\n".join(
                ["! >>> HaGeZi %s %s" % (label, MARK),
                 "! Source: https://github.com/hagezi/dns-blocklists (GPL-3.0), %s, Stand %s" % (fname, today)]
                + lines + ["! <<< HaGeZi " + label]) + "\n"
            total += len(lines)
        path.write_text(text, encoding="utf-8")
        if total:
            print("  %-16s %5d" % (service, total))
    print("gesamt %d Regeln ohne Doppelte" % len(seen))


if __name__ == "__main__":
    main()
