#!/usr/bin/env python3
"""Erzeugt Services/m365.txt neu aus Microsofts offiziellem Endpunkt-Feed.

Aufruf (im Repo-Hauptverzeichnis):  python3 tools/update_m365.py
"""
import datetime
import json
import pathlib
import subprocess
import uuid

FEED = "https://endpoints.office.com/endpoints/worldwide?clientrequestid=" + str(uuid.uuid4())
OUT = pathlib.Path(__file__).resolve().parent.parent / "Services" / "m365.txt"

# Zertifikatsstellen und fremde CDNs aus dem Feed: stehen auf keiner Sperrliste, gehoeren nicht zu Microsoft.
THIRD_PARTY = ("digicert", "globalsign", "verisign", "letsencrypt", "entrust", "symcb", "symcd",
               "omniroot", "public-trust", "geotrust", "identrust", "linkedin", "akamaihd")
AREAS = ["Microsoft 365 Common and Office Online", "Microsoft Teams",
         "SharePoint Online and OneDrive for Business", "Exchange Online"]


def to_domain(url):
    url = url.strip().lower()
    if url.startswith("autodiscover.*."):
        url = url[len("autodiscover.*."):]
    return url.lstrip("*").lstrip(".")


def main():
    # curl statt urllib: nutzt die Zertifikate des Systems, auch wenn Python keine eigenen hat.
    raw = subprocess.run(["curl", "-fsS", "--max-time", "30", FEED],
                         check=True, capture_output=True).stdout
    feed = json.loads(raw)
    lines = [
        "! Title: M365 (Teams, SharePoint, OneDrive, Outlook, Office)",
        "! Description: Pflicht-Endpunkte von Microsoft 365, erzeugt aus Microsofts offiziellem Endpunkt-Feed.",
        "! Homepage: https://github.com/arca20/AdGuard-Home-Whitelist",
        "! Source: https://endpoints.office.com/endpoints/worldwide (nur als erforderlich markierte Eintraege, nur Microsoft-Domains)",
        "! Generated: %s by tools/update_m365.py - nicht von Hand bearbeiten" % datetime.date.today().isoformat(),
        "!",
        "! Hinweis: Microsoft fuehrt *.events.data.microsoft.com und *.aria.microsoft.com (Telemetrie) als ERFORDERLICH.",
        "! Bewusst nicht enthalten: das optionale pauschale *.microsoft.com, c.bing.com, clarity.ms, bat.bing.com, Werbe-SDKs.",
    ]
    seen = set()
    for area in AREAS:
        doms = set()
        for entry in feed:
            if entry["serviceAreaDisplayName"] != area or not entry.get("required"):
                continue
            for url in entry.get("urls", []):
                if not any(t in url for t in THIRD_PARTY):
                    doms.add(to_domain(url))
        known = seen | doms
        keep = sorted(d for d in doms
                      if d not in seen and not any(d.endswith("." + p) for p in known if p != d))
        lines += ["!", "! --- " + area] + ["@@||%s^" % d for d in keep]
        seen |= set(keep)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("%s: %d Regeln" % (OUT.name, len(seen)))


if __name__ == "__main__":
    main()
