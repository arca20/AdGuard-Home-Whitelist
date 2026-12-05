# AdGuard-Home-Whitelist

Freigabe- und Sperrlisten für AdGuard Home. Jede Liste gehört zu genau einem Dienst und enthält nur Regeln, die wirklich etwas bewirken: Entweder heben sie eine Sperre aus einer aktiven Sperrliste auf, oder sie sichern einen Dienst gegen künftige Sperrlisten-Änderungen ab.

Stand der Überprüfung: 2026-11-28.

## Inhalt

- [Auf einen Blick](#auf-einen-blick)
- [Schnellstart](#schnellstart)
- [Listen zum Abonnieren](#listen-zum-abonnieren)
- [Was die Hauptlisten freigeben und was gesperrt bleibt](#was-die-hauptlisten-freigeben-und-was-gesperrt-bleibt)
- [Listen pflegen](#listen-pflegen)
- [Fehlersuche](#fehlersuche)
- [Empfohlene Einstellungen in AdGuard Home](#empfohlene-einstellungen-in-adguard-home)
- [Wie die Listen entstanden sind](#wie-die-listen-entstanden-sind)
- [Ordner](#ordner)
- [Änderungsverlauf](#änderungsverlauf)
- [Herkunft und Lizenz](#herkunft-und-lizenz)

## Auf einen Blick

| | |
| --- | --- |
| Freigabelisten im Repo | 119 Dienste in `Services/` |
| Eigene Sperrliste | 1 (`Blocklists/tracking.txt`) |
| Automatisch erzeugt | `Services/m365.txt` aus Microsofts Endpunkt-Feed; `Services/affiliate-links.txt` und die HaGeZi-Blöcke in den Dienst-Listen aus HaGeZis drei Freigabelisten |

Das Prinzip: Die Sperrlisten kommen von außen und werden nicht angefasst. Alles, was trotzdem funktionieren muss, steht hier als Freigabe, getrennt nach Dienst. So lässt sich ein Dienst einzeln ein- und ausschalten, ohne eine große Sammelliste durchsuchen zu müssen.

## Schnellstart

1. In AdGuard Home **Filter → DNS-Freigabelisten → Freigabeliste hinzufügen → Benutzerdefinierte Liste** öffnen.
2. Namen des Dienstes und den Abo-Link aus den Tabellen unten eintragen.
3. Für jeden genutzten Dienst wiederholen. `Blocklists/tracking.txt` gehört unter **DNS-Sperrlisten**, nicht unter die Freigabelisten.

Eine Liste, die nicht abonniert ist, hat keine Wirkung. Eine abonnierte Liste lässt sich in AdGuard Home jederzeit per Haken abschalten, ohne sie zu löschen.

## Listen zum Abonnieren

### Freigabelisten

In AdGuard Home unter **Filter → DNS-Freigabelisten → Freigabeliste hinzufügen → Benutzerdefinierte Liste** eintragen.

| Dienst | Aktive Regeln | Zweck | Abo-Link |
| --- | --- | --- | --- |
| M365 | 92 | Teams, SharePoint, OneDrive, Outlook, Office. Aus Microsofts offiziellem Endpunkt-Feed erzeugt. | [Services/m365.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/m365.txt) |
| Amazon | 113 | Alexa, Echo, Fire TV, Prime Video. Amazon-Werbung bleibt gesperrt. | [Services/amazon.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/amazon.txt) |
| Netflix | 13 | Titel laden, Wiedergabeposition merken. | [Services/netflix.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/netflix.txt) |
| Google | 90 | Android, Play Store, Google-Konto, Verbindungsprüfung. | [Services/google.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/google.txt) |
| Samsung | 3 | Samsung-Cloud-Adressen; Galaxy Store und Watch/Buds als auskommentierte Optionen. | [Services/samsung.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/samsung.txt) |
| Affiliate- und Werbelinks | 1390 | Klicks auf Anzeigen, Deal- und Newsletter-Links. Aus HaGeZis Referral-Listen erzeugt. | [Services/affiliate-links.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/affiliate-links.txt) |
| Cookie-Banner und Seiten-Bausteine | 13 | Cookie-Banner-Dienste und eine Programmbibliothek, die manche Sperrlisten sperren. | [Services/consent-banner.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/consent-banner.txt) |

### Weitere Dienste

Die [dontobi-Whitelist](https://github.com/dontobi/AdGuardHome-Lists) ist hier in eine Datei pro Dienst zerlegt, die Regeln sind unverändert. Die Abschnitte Amazon, Google, Netflix und Samsung stecken in den gleichnamigen Listen oben.

Dazu kommen die Regeln aus HaGeZis drei Freigabelisten ([Referral, Referral Native und URL-Shortener](https://github.com/hagezi/dns-blocklists)), soweit sie zu einem Dienst gehören, zum Beispiel Amazon, Google, Microsoft, Apple, Adobe, Facebook, Reddit oder Spotify. Sie stehen in der jeweiligen Datei in markierten, automatisch erzeugten Blöcken, einer je Quelle. Kurzlink-Dienste ohne eigenen Dienst stehen in `link-shortener.txt`, alles Übrige in `affiliate-links.txt`.

Die Spalte „Hebt aktuell Sperren auf" zeigt, wie viele Regeln der Datei am 2026-11-28 eine Domain freigaben, die auf einer der geprüften Sperrlisten stand. Dateien ohne Wirkung sind nur eine Absicherung für den Fall, dass eine Sperrliste die Adresse später aufnimmt.

| Dienst | Regeln | Hebt aktuell Sperren auf | Abo-Link |
| --- | --- | --- | --- |
| Adobe | 15 | 8 | [Services/adobe.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/adobe.txt) |
| Akamai Technologies | 22 | 1 | [Services/akamai.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/akamai.txt) |
| Aliexpress | 8 | 2 | [Services/aliexpress.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/aliexpress.txt) |
| Amazfit / Huami / Zepp | 12 | 1 | [Services/amazfit-zepp.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/amazfit-zepp.txt) |
| Apple | 17 | – | [Services/apple.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/apple.txt) |
| Avantgate | 1 | – | [Services/avantgate.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/avantgate.txt) |
| AVM | 1 | – | [Services/avm.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/avm.txt) |
| Bauhaus | 1 | – | [Services/bauhaus.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/bauhaus.txt) |
| Bitwarden | 7 | – | [Services/bitwarden.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/bitwarden.txt) |
| Brightcove | 3 | – | [Services/brightcove.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/brightcove.txt) |
| CBS | 1 | 1 | [Services/cbs.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/cbs.txt) |
| China-Gadgets | 1 | – | [Services/china-gadgets.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/china-gadgets.txt) |
| Cloudflare | 2 | – | [Services/cloudflare.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/cloudflare.txt) |
| cloudinary | 1 | – | [Services/cloudinary.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/cloudinary.txt) |
| Coinbase | 1 | – | [Services/coinbase.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/coinbase.txt) |
| Congstar | 1 | – | [Services/congstar.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/congstar.txt) |
| Corona Warn App | 1 | – | [Services/corona-warn-app.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/corona-warn-app.txt) |
| Dataplicity | 1 | – | [Services/dataplicity.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/dataplicity.txt) |
| DAZN | 22 | – | [Services/dazn.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/dazn.txt) |
| Debian | 1 | – | [Services/debian.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/debian.txt) |
| Deezer | 1 | – | [Services/deezer.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/deezer.txt) |
| Deskline | 1 | – | [Services/deskline.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/deskline.txt) |
| Discord | 7 | – | [Services/discord.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/discord.txt) |
| Disney+ | 16 | 9 | [Services/disney-plus.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/disney-plus.txt) |
| DPD | 1 | – | [Services/dpd.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/dpd.txt) |
| Dresden Elektronik / Phoscon | 2 | – | [Services/phoscon.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/phoscon.txt) |
| Drift | 2 | 1 | [Services/drift.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/drift.txt) |
| Dropbox | 10 | – | [Services/dropbox.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/dropbox.txt) |
| E.ON | 1 | – | [Services/e-on.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/e-on.txt) |
| Embedly | 1 | – | [Services/embedly.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/embedly.txt) |
| Epic Games | 4 | – | [Services/epic-games.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/epic-games.txt) |
| Facebook | 22 | – | [Services/facebook.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/facebook.txt) |
| Gardena | 1 | – | [Services/gardena.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/gardena.txt) |
| Giphy | 1 | – | [Services/giphy.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/giphy.txt) |
| Github | 6 | – | [Services/github.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/github.txt) |
| Gleam.io | 1 | – | [Services/gleam-io.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/gleam-io.txt) |
| Gravatar | 1 | – | [Services/gravatar.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/gravatar.txt) |
| Home Assistant | 1 | – | [Services/home-assistant.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/home-assistant.txt) |
| Home Connect (Bosch / Siemens) | 3 | 1 | [Services/home-connect.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/home-connect.txt) |
| Hosteurope | 1 | – | [Services/hosteurope.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/hosteurope.txt) |
| Huawei Health | 7 | – | [Services/huawei-health.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/huawei-health.txt) |
| Hulu | 1 | – | [Services/hulu.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/hulu.txt) |
| Idealo | 1 | – | [Services/idealo.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/idealo.txt) |
| iHeartRadio | 11 | – | [Services/iheartradio.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/iheartradio.txt) |
| Imigx | 1 | – | [Services/imigx.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/imigx.txt) |
| Instagram | 4 | – | [Services/instagram.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/instagram.txt) |
| Intercom | 1 | – | [Services/intercom.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/intercom.txt) |
| ipify | 1 | – | [Services/ipify.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/ipify.txt) |
| jQuery | 1 | – | [Services/jquery.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/jquery.txt) |
| jsDelivr | 1 | – | [Services/jsdelivr.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/jsdelivr.txt) |
| KODi | 3 | – | [Services/kodi.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/kodi.txt) |
| Last.fm | 4 | 1 | [Services/last-fm.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/last-fm.txt) |
| Lastpass | 9 | – | [Services/lastpass.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/lastpass.txt) |
| Lets Encrypt | 1 | – | [Services/lets-encrypt.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/lets-encrypt.txt) |
| Link Shortener | 9578 | 112 | [Services/link-shortener.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/link-shortener.txt) |
| LinkedIn | 3 | – | [Services/linkedin.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/linkedin.txt) |
| Luftfahrtbundesamt | 1 | – | [Services/luftfahrtbundesamt.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/luftfahrtbundesamt.txt) |
| Marketwatch | 1 | – | [Services/marketwatch.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/marketwatch.txt) |
| Microsoft | 73 | 3 | [Services/microsoft.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/microsoft.txt) |
| Minecraft | 4 | – | [Services/minecraft.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/minecraft.txt) |
| Mozilla | 1 | – | [Services/mozilla.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/mozilla.txt) |
| MyDealz | 3 | – | [Services/mydealz.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/mydealz.txt) |
| myhome.zone | 2 | – | [Services/myhome-zone.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/myhome-zone.txt) |
| Napster | 1 | – | [Services/napster.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/napster.txt) |
| Nintendo | 2 | – | [Services/nintendo.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/nintendo.txt) |
| nmp.js | 1 | – | [Services/npmjs.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/npmjs.txt) |
| No-IP | 2 | – | [Services/no-ip.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/no-ip.txt) |
| NTP-Server | 4 | – | [Services/ntp-server.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/ntp-server.txt) |
| Nvidia | 3 | 1 | [Services/nvidia.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/nvidia.txt) |
| Optimizely | 3 | 3 | [Services/optimizely.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/optimizely.txt) |
| Otto | 3 | 2 | [Services/otto.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/otto.txt) |
| Pandora | 4 | – | [Services/pandora.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/pandora.txt) |
| PayPal | 7 | – | [Services/paypal.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/paypal.txt) |
| Pinterest | 2 | – | [Services/pinterest.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/pinterest.txt) |
| Placehold.it | 2 | – | [Services/placehold-it.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/placehold-it.txt) |
| PlayStation | 3 | – | [Services/playstation.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/playstation.txt) |
| Plex | 31 | – | [Services/plex.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/plex.txt) |
| Podcast Hosting | 3 | – | [Services/podcast-hosting.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/podcast-hosting.txt) |
| Portainer (Docker) | 1 | – | [Services/portainer.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/portainer.txt) |
| Raspberry Pi | 1 | – | [Services/raspberry-pi.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/raspberry-pi.txt) |
| Reddit | 3 | 1 | [Services/reddit.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/reddit.txt) |
| Saturn | 1 | – | [Services/saturn.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/saturn.txt) |
| Shoop | 1 | – | [Services/shoop.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/shoop.txt) |
| Shopify | 1 | – | [Services/shopify.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/shopify.txt) |
| Sky Ticket (WOW) | 15 | 1 | [Services/sky-wow.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/sky-wow.txt) |
| Sonarr | 5 | – | [Services/sonarr.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/sonarr.txt) |
| Sonos | 2 | 1 | [Services/sonos.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/sonos.txt) |
| Soundcloud | 3 | – | [Services/soundcloud.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/soundcloud.txt) |
| Spiegel.de | 3 | – | [Services/spiegel-de.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/spiegel-de.txt) |
| Spotify | 23 | 1 | [Services/spotify.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/spotify.txt) |
| Steam | 3 | – | [Services/steam.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/steam.txt) |
| Tasker | 1 | – | [Services/tasker.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/tasker.txt) |
| TED | 3 | – | [Services/ted.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/ted.txt) |
| TheMovieDB | 1 | – | [Services/themoviedb.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/themoviedb.txt) |
| TheTVDB | 1 | – | [Services/thetvdb.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/thetvdb.txt) |
| Threema | 4 | – | [Services/threema.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/threema.txt) |
| Tidal | 1 | – | [Services/tidal.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/tidal.txt) |
| Toniebox | 1 | – | [Services/toniebox.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/toniebox.txt) |
| Twitch | 10 | – | [Services/twitch.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/twitch.txt) |
| Twitter | 8 | 1 | [Services/twitter.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/twitter.txt) |
| Ubisoft Connect | 3 | – | [Services/ubisoft-connect.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/ubisoft-connect.txt) |
| Vidible | 4 | – | [Services/vidible.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/vidible.txt) |
| Vinted | 1 | – | [Services/vinted.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/vinted.txt) |
| Vodafone | 1 | – | [Services/vodafone.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/vodafone.txt) |
| WhatsApp | 10 | – | [Services/whatsapp.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/whatsapp.txt) |
| Wikipedia | 1 | – | [Services/wikipedia.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/wikipedia.txt) |
| Wordpress | 2 | – | [Services/wordpress.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/wordpress.txt) |
| XBOX | 64 | – | [Services/xbox.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/xbox.txt) |
| Xiaomi | 22 | 12 | [Services/xiaomi.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/xiaomi.txt) |
| Yahoo | 1 | – | [Services/yahoo.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/yahoo.txt) |
| Youtube | 12 | 1 | [Services/youtube.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/youtube.txt) |
| ZooPlus | 2 | – | [Services/zooplus.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Services/zooplus.txt) |

### Sperrliste

In AdGuard Home unter **Filter → DNS-Sperrlisten → Sperrliste hinzufügen → Benutzerdefinierte Liste** eintragen.

| Liste | Zweck | Abo-Link |
| --- | --- | --- |
| Tracking und Telemetrie | 248 Regeln zu Tracking und Telemetrie großer Anbieter (Apple, Samsung, Xiaomi, Yahoo, Yandex, TikTok u. a.), nach Anbieter gegliedert. Übernommen aus der dontobi-Blacklist. | [Blocklists/tracking.txt](https://raw.githubusercontent.com/arca20/AdGuard-Home-Whitelist/main/Blocklists/tracking.txt) |

Die Liste „Affiliate- und Werbelinks" gibt absichtlich Werbe- und Affiliate-Links frei, damit Klicks auf Google-Shopping-Anzeigen, Deal- und Newsletter-Links funktionieren. Dieselbe Aufgabe haben die HaGeZi-Blöcke in `google.txt` (z. B. `www.googleadservices.com`) und `amazon.txt`. Wer das nicht braucht, schaltet die Liste ab und blockt dadurch mehr.

Nicht übernommen wird die Freigabe für `ad.doubleclick.net`: Die Adresse bleibt gesperrt, Links, die über sie weiterleiten, führen auf eine Fehlerseite. Solche Ausnahmen stehen in `EXCLUDE` in `tools/update_hagezi.py`.

## Was die Hauptlisten freigeben und was gesperrt bleibt

Die fünf Hauptlisten sind einzeln geprüft. Jede Datei ist in Abschnitte gegliedert: aktive Regeln mit Begründung, auskommentierte Optionen und am Ende die unverändert übernommenen dontobi-Regeln.

| Liste | Freigegeben | Bleibt gesperrt |
| --- | --- | --- |
| M365 | Anmeldung, Teams, SharePoint, OneDrive, Exchange, Office Online sowie die von Microsoft als erforderlich geführte Telemetrie (`events.data.microsoft.com`, `aria.microsoft.com`) | Bing-Werbetracking (`bat.bing.com`), Clarity (`clarity.ms`), `ads.microsoft.com`, Werbe-SDKs |
| Amazon | `unagi-eu`/`unagi-na.amazon.com` (Prime Video), Alexa-API, Fire-TV-Verbindungsprüfung, Prime-Video- und Bild-Server | `advertising.amazon.dev`, `amazon-adsystem.com`, `mads-eu.amazon.com`, Alexa-Werbemodul |
| Netflix | `logs.netflix.com` (Titel laden), `ichnaea.netflix.com` (Wiedergabeposition), Video- und Bild-Server | `customerevents.netflix.com`, `ads.netflix.com`, `beacon.netflix.com` |
| Google | `beacons.gcp.gvt2.com` (Verbindungsprüfung), Play Store, Google-Konto, Schriften, Backup | `doubleclick.net`, `googlesyndication.com`, `beacons.gvt2.com`, `firebaselogging-pa.googleapis.com` |
| Samsung | Samsung-Cloud-Adressen | Diagnose (`dls.di.atlas.samsung.com`, `dc.dqa.samsung.com`), Galaxy-Store-Tracking (`ureca.samsungapps.com`) |

Die übernommenen dontobi-Abschnitte geben zusätzlich einzelne Mess- und Tracking-Adressen frei, zum Beispiel `device-metrics-us.amazon.com`, `analytics.google.com` oder in den weiteren Diensten `cdn.optimizely.com` und `dpm.demdex.net`. Wer das nicht möchte, schaltet die jeweilige Regel mit einem vorangestellten `! ` ab.

## Listen pflegen

Einzelne eigene Freigaben oder Sperren ohne Dienstbezug gehören nicht in dieses Repo, sondern in AdGuard Home unter **Filter → Benutzerdefinierte Filterregeln**.

1. Datei im passenden Ordner bearbeiten, committen und pushen.
2. AdGuard Home holt die Änderung beim nächsten Listen-Update (alle 24 Stunden) oder sofort über **Filter → DNS-Freigabelisten → Auf Aktualisierungen prüfen**.

### Regeln schreiben

| Regel | Wirkung |
| --- | --- |
| `@@\|\|beispiel.de^` | Gibt `beispiel.de` und alle Unterdomains frei. |
| `@@\|\|beispiel.de^$important` | In einer Freigabeliste gleichbedeutend mit der einfachen Form. Der Zusatz steht nur in übernommenen Regeln. |
| `\|\|beispiel.de^` | Sperrt `beispiel.de` und alle Unterdomains. Gehört in eine Sperrliste, nicht in eine Freigabeliste. |
| `! Text` | Kommentar. Eine Regel mit vorangestelltem `! ` ist abgeschaltet. |

Regeln so eng wie möglich fassen. Pauschale Freigaben wie `@@||amazon.*^` oder `@@||microsoft.com^` geben auch die Werbe- und Tracking-Adressen des Anbieters frei.

In den Dienst-Listen stehen auskommentierte Regeln als Option. Sie werden erst aktiviert, wenn ein Gerät tatsächlich Probleme macht.

### Neuen Dienst anlegen

1. Im Anfragenprotokoll von AdGuard Home nach gesperrten Anfragen des betroffenen Geräts suchen.
2. Neue Datei `Services/<dienst>.txt` mit Kopfzeilen (`! Title:`, `! Description:`) und den nötigen Regeln anlegen.
3. Zeile in der Tabelle oben ergänzen, pushen und den Abo-Link in AdGuard Home eintragen.

### M365 aktualisieren

`Services/m365.txt` wird nicht von Hand gepflegt, sondern aus dem [offiziellen Endpunkt-Feed von Microsoft](https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-ip-web-service) erzeugt. Microsoft ändert die Liste monatlich.

```sh
python3 tools/update_m365.py
git commit -am "M365-Endpunkte aktualisiert" && git push
```

Das Skript übernimmt nur Einträge, die Microsoft als erforderlich markiert, und lässt Zertifikatsstellen und fremde CDNs weg.

### HaGeZi-Listen aktualisieren

HaGeZi pflegt seine Freigabelisten laufend. Das Skript holt den aktuellen Stand von Referral, Referral Native und URL-Shortener, verteilt die Regeln auf die Dienst-Listen und schreibt den Rest nach `Services/affiliate-links.txt` bzw. `Services/link-shortener.txt`. Es ersetzt nur die markierten Blöcke, alles andere in den Dateien bleibt unberührt. Regeln, die in mehreren Quellen stehen, werden nur einmal übernommen.

```sh
python3 tools/update_hagezi.py
git commit -am "HaGeZi-Listen aktualisiert" && git push
```

Welche Domain zu welchem Dienst gehört, steht oben im Skript unter `MAPPING`. Etwa einmal im Monat ausführen, sonst fehlen neue Weiterleitungs-Adressen.

## Fehlersuche

### Ein Gerät oder eine App funktioniert nicht

1. In AdGuard Home das **Anfragenprotokoll** öffnen und nach dem Gerät filtern.
2. Die App erneut starten und auf rot markierte (gesperrte) Anfragen achten. Ein Klick auf den Eintrag zeigt die Sperrliste und die Regel.
3. Die Domain testweise im Protokoll über **Entsperren** freigeben. Hilft das, die Regel in die passende Datei unter `Services/` eintragen und die Testregel in AdGuard Home wieder löschen.

### Prüfen, ob eine Domain gesperrt ist

```sh
nslookup beispiel.de <IP-des-AdGuard>
```

Die Antwort `0.0.0.0` bedeutet gesperrt. Eine normale IP-Adresse bedeutet frei.

### Es wird weniger geblockt als erwartet

| Mögliche Ursache | Prüfen |
| --- | --- |
| Eine Freigabeliste gibt die Domain frei | Im Anfragenprotokoll steht bei der Anfrage „Freigegeben" mit Liste und Regel. Regel dort auskommentieren oder Liste abschalten. |
| Das Gerät fragt den AdGuard gar nicht | Taucht das Gerät im Anfragenprotokoll auf? Wenn nicht, bekommt es einen anderen DNS-Server, häufig über IPv6 direkt vom Router. |
| Der Browser nutzt eigenes DNS | „Sicheres DNS" (DNS über HTTPS) in Chrome, Edge oder Firefox abschalten. |
| iCloud Privat-Relay | Auf Apple-Geräten in den iCloud-Einstellungen abschalten, sonst läuft Safari am AdGuard vorbei. |
| Werbung kommt von derselben Domain wie der Inhalt | Per DNS nicht trennbar, zum Beispiel bei YouTube. |

### YouTube zeigt keine Kommentare

Ursache ist die **Sichere Suche** von AdGuard Home (**Einstellungen → Allgemeine Einstellungen**). Ist sie für YouTube aktiv, leitet AdGuard `www.youtube.com` und `youtubei.googleapis.com` auf `restrictmoderate.youtube.com` um. YouTube läuft dann im eingeschränkten Modus, und der blendet Kommentare auf allen Geräten aus, auch in der TV-App. Im Anfragenprotokoll steht bei diesen Anfragen „Sichere Suche", nicht „Gesperrt".

`Services/youtube.txt` nimmt YouTube von der Sicheren Suche aus. Alternativ in AdGuard Home bei der Sicheren Suche den Haken bei YouTube entfernen. Wer den eingeschränkten Modus behalten will, kommentiert die fünf Regeln oben in der Datei aus.

### Seiten laden mal und mal nicht

Die Ratenbegrenzung von AdGuard Home steht ab Werk auf 20 Anfragen pro Sekunde und gilt für das ganze Heimnetz zusammen. Laden mehrere Geräte gleichzeitig, werden Anfragen kommentarlos verworfen. Abhilfe: Ratenbegrenzung auf `0` stellen, siehe nächster Abschnitt.

### Rangfolge der Regeln

1. **Freigabelisten gewinnen immer.** Steht eine Domain in einer abonnierten Freigabeliste, wird sie durchgelassen, egal was Sperrlisten oder eigene Regeln sagen. Auch eine Sperrregel mit `$important` kommt dagegen nicht an (am 2026-11-28 getestet).
2. Innerhalb der Sperrlisten und der eigenen Regeln gilt von stark nach schwach: Freigabe mit `$important`, Sperre mit `$important`, Freigabe, Sperre.

Wer eine freigegebene Domain doch sperren will, muss deshalb die Freigabe aus der Liste nehmen. Eine zusätzliche Sperrregel reicht nicht. In einer Freigabeliste hat `$important` keine zusätzliche Wirkung.

## Empfohlene Einstellungen in AdGuard Home

Unter **Einstellungen → DNS-Einstellungen**:

| Einstellung | Wert | Grund |
| --- | --- | --- |
| Ratenbegrenzung | `0` | Verhindert verworfene Anfragen im Heimnetz. |
| Upstream-Modus | Parallele Anfragen | Der schnellste Upstream antwortet, ein Ausfall fällt nicht auf. |
| Upstream-DNS-Server | Zwei bis drei verschlüsselte Server verschiedener Anbieter | Kein doppelter Eintrag, kein einzelner Ausfallpunkt. |
| Cache-Größe | `67108864` (64 MB) | Der Standard von 4 MB ist knapp. |
| Optimistisches Caching | an | Sofortige Antwort, Aktualisierung im Hintergrund. |

Unter **Einstellungen → Allgemeine Einstellungen**: Aktualisierungsintervall der Filter auf 24 Stunden.

Am Router: Der AdGuard wird als lokaler DNS-Server per DHCP verteilt. Der Router selbst behält einen öffentlichen DNS-Server, damit keine Schleife entsteht. Für IPv6 entweder ebenfalls den AdGuard als DNS-Server bekanntgeben oder die Bekanntgabe abschalten.

## Wie die Listen entstanden sind

Grundlage waren die aktiven Sperrlisten: Jede Regel wurde dagegen geprüft, ob sie überhaupt eine Sperre aufhebt.

- Von den 4.277 Regeln des ursprünglichen Forks hoben nur 137 überhaupt eine Sperre auf. Fast alle davon gaben Telemetrie oder Tracking frei.
- Die übrigen Regeln bewirkten nichts, weil die betroffenen Domains auf keiner Sperrliste stehen. Sie waren für den Betrieb „alles sperren, nur die Whitelist erlauben" gedacht.
- Für jeden Dienst wurde recherchiert, welche gesperrten Adressen er wirklich braucht.

| Dienst | Grundlage |
| --- | --- |
| M365 | [Microsoft 365 URLs and IP address ranges](https://learn.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges) (offiziell) |
| Amazon | Erfahrungsberichte: [NextDNS – Prime Video auf Android TV](https://help.nextdns.io/t/83hpfva/amazon-prime-issues-on-android-tv), [hagezi #134](https://github.com/hagezi/dns-blocklists/issues/134), [anudeepND/whitelist #115](https://github.com/anudeepND/whitelist/issues/115) |
| Netflix | Erfahrungsberichte: [AdGuardHome #8549](https://github.com/AdguardTeam/AdGuardHome/issues/8549), [1Hosts #86](https://github.com/badmojr/1Hosts/issues/86) |
| Google | Erfahrungsbericht: [AdguardFilters #170092](https://github.com/AdguardTeam/AdguardFilters/issues/170092) |
| Samsung | Erfahrungsberichte: [hagezi #7741](https://github.com/hagezi/dns-blocklists/issues/7741), [hagezi #7104](https://github.com/hagezi/dns-blocklists/issues/7104) |

Außer bei M365 sind das Berichte anderer Nutzer und keine Herstellerangaben.

## Ordner

| Ordner | Inhalt |
| --- | --- |
| `Services/` | Eine Freigabeliste pro Dienst. |
| `LICENSES/` | Lizenztexte übernommener Fremdlisten. |
| `Blocklists/` | Übernommene Sperrlisten. |
| `tools/` | Skripte zum Erzeugen der M365-Liste und zum Verteilen der HaGeZi-Freigabelisten. |
| `Legacy/` | Der ursprüngliche Inhalt des Forks, unverändert und nicht mehr gepflegt. Nicht abonnieren. |

## Änderungsverlauf

| Datum | Änderung |
| --- | --- |
| 2026-12-05 | `Services/youtube.txt`: YouTube wieder von der Sicheren Suche ausgenommen. Die Regeln fehlten seit dem Umbau, dadurch waren Kommentare ausgeblendet. |
| 2026-11-28 | Ordner `Custom/` entfernt; einzelne eigene Regeln werden direkt in AdGuard Home gepflegt. |
| 2026-11-28 | Neue Liste `Services/consent-banner.txt`. |
| 2026-11-28 | dontobi-Blacklist als `Blocklists/tracking.txt` übernommen, weil das Quell-Repo archiviert ist. |
| 2026-11-28 | Auch HaGeZis Referral-Native- und URL-Shortener-Liste auf die Dienst-Listen verteilt. |
| 2026-11-28 | HaGeZis Referral-Liste auf die Dienst-Listen verteilt, Rest als `Services/affiliate-links.txt`. |
| 2026-11-28 | dontobi-Whitelist in 112 Dienst-Listen zerlegt, vier Abschnitte in die Hauptlisten übernommen. |
| 2026-11-28 | Repo neu aufgebaut: Hauptlisten für M365, Amazon, Netflix, Google und Samsung, Skript für M365. Alter Fork-Inhalt nach `Legacy/` verschoben. |

## Herkunft und Lizenz

Dieses Repo ist ein Fork von [hl2guide/AdGuard-Home-Whitelist](https://github.com/hl2guide/AdGuard-Home-Whitelist) (© hl2guide), dessen Pflege im Dezember 2024 eingestellt wurde. Der ursprüngliche Inhalt liegt unter `Legacy/`. Alles steht unter der [GNU AGPL v3](LICENSE).

Die aus der dontobi-Whitelist und der dontobi-Blacklist übernommenen Regeln stammen von Tobias 'dontobi' Schug und stehen unter der MIT-Lizenz. Das Quell-Repo ist seit Oktober 2024 archiviert und wird nicht mehr gepflegt, siehe [LICENSES/dontobi-MIT.txt](LICENSES/dontobi-MIT.txt).

Die aus HaGeZis Freigabelisten übernommenen Regeln stammen von [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) und stehen unter der GPL-3.0, siehe [LICENSES/hagezi-GPL-3.0.txt](LICENSES/hagezi-GPL-3.0.txt).
