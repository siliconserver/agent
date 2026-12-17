# Changelog

Alle relevanten Änderungen an AGENT. Neueste Version oben.
Diese Datei wird auch auf der Seite „Über AGENT“ angezeigt; die oberste Version ist die App-Version.

## 2.5 (2026-12-17)
- Einstellungen: Zeitplan, E-Mail-Texte, E-Mail-Abruf, Benutzerverwaltung und Backups haben jetzt je eine eigene Seite statt einer langen Liste. Oben wechselt man per Reiter, am Handy als wischbare Leiste
- Navigation: Ein Klick auf den eigenen Namen öffnet direkt das Profil, das Untermenü „Profil“ entfällt. Die Rolle (Admin/Viewer) steht nur noch im Tooltip beim Drüberfahren, Abmelden ist ein Symbol
- Profil: eigenes Profilbild hochladen, es erscheint oben neben dem Namen und in der Benutzerverwaltung. Das Bild wird quadratisch auf 256 Pixel verkleinert und liegt in der Datenbank, also auch in jedem Backup
- Profil: Vor- und Nachname eintragen, oben steht dann der Vorname. Den eigenen Benutzernamen kann jeder selbst ändern
- Benutzerverwaltung zeigt Profilbild und Namen

## 2.4 (2026-12-17)
- Neu: AGENT prüft höchstens alle 6 Stunden bei GitHub, ob es eine neue Version gibt. Admins sehen dann oben auf jeder Seite einen Hinweis, unter „Über AGENT“ stehen installierte und neueste Version und was sich geändert hat
- „Über AGENT“ → „Auf Updates prüfen“ fragt sofort nach
- Neu: Update aus der App. Mit dem optionalen Updater-Container (`COMPOSE_PROFILES=updater` in der `.env`) installieren Admins ein Update per Knopf, AGENT startet danach von selbst neu. Ohne Updater steht dort die Anleitung für den Server
- Der Changelog unter „Über AGENT“ ist jetzt nach Versionen aufklappbar

## 2.3.1 (2026-11-28)
- E-Mail-Abruf: Mails, die AGENT selbst verschickt (Wochenreport, Erinnerungen, BCC-Kopien), werden nicht mehr zu ToDos. Sie tragen dafür eine Kennung im Header und das Kennzeichen „[AGENT-Systemmail]“ unten im Text, sodass sie auch erkannt werden, wenn jemand sie an das Postfach weiterleitet
- Antworten auf eine Erinnerung, an denen ein Nachweis hängt (z.B. die neue G26-Bescheinigung), werden trotz zitiertem Kennzeichen ausgewertet
- Einstellungen → E-Mail-Abruf: neue Liste „Mails ignorieren, wenn eines dieser Wörter im Betreff oder Text steht“ (ein Eintrag pro Zeile). Vorbelegt mit dem Betreff des Wochenreports, damit auch ältere Reports ohne Kennzeichen ignoriert werden
- Das Protokoll zeigt bei ignorierten Mails den Grund

## 2.3 (2026-11-21)
- Neu: E-Mail-Abruf. AGENT liest neue Mails aus einem Postfach (IMAP, Zugangsdaten in der `.env`) und legt daraus automatisch ToDos an
- Ausgewertet werden Betreff, Mailtext und PDF-Anhänge per Stichworten (G26, Belastungsübung, UVV, Lehrgang, Einsatz) und Namensabgleich mit der Geräteträger-Liste, komplett lokal ohne externe Dienste. Mehrere Nachweise in einer Mail werden zu mehreren ToDos
- Was nicht eindeutig erkannt wird, wird trotzdem ein ToDo und ist mit „bitte prüfen“ markiert; jede Mail wird nur einmal verarbeitet
- Anhänge hängen am ToDo und lassen sich dort öffnen (nur Admins); ToDos aus Mails tragen das Symbol „✉ aus E-Mail“
- Das Dashboard zeigt, wie viele Mails in den letzten 7 Tagen gelesen und wie viele ToDos daraus erstellt wurden
- Einstellungen → E-Mail-Abruf: Abruf-Intervall, Absender-Filter, „Jetzt abrufen“ und Protokoll der letzten 30 Mails

## 2.2 (2026-11-21)
- Neue Seite „ToDo“: eingegangene Nachweise (G26, Belastungsübung, UVV-Unterweisung usw.), die noch ins Verwaltungsprogramm eingepflegt werden müssen, lassen sich mit Art, Geräteträger und Bemerkung erfassen
- Status „ToDo“, „In Arbeit“ und „Erledigt“ als drei Spalten, Wechsel per Klick; erledigte Einträge verschwinden einen Tag nach dem Erledigen aus der Liste
- Das Dashboard weist auf offene ToDos hin

## 2.1.1 (2026-11-21)
- Dashboard und Wochenreport: Der Bericht heißt jetzt „UVV / Belastungsübung läuft zum 31.12. ab“ und nennt pro AGT, ob UVV oder Belastungsübung abläuft und von wann sie ist
- „Keine Belastungsübung dieses/letztes Jahr“ heißt jetzt „Ohne gültige Belastungsübung“, „Keine UVV-Unterweisung dieses/letztes Jahr“ heißt „Ohne gültige UVV-Unterweisung“ (Dashboard, Berichte, PDF, Wochenreport)
- Hilfe-Symbol (?) an allen Kennzahlen und Listen im Dashboard und unter Berichte: Beim Drüberfahren mit der Maus oder Antippen am Handy steht dort, was genau geprüft und angezeigt wird
- Berichte-Seite: Der Abschnitt „läuft zum 31.12. ab“ stand doppelt und einmal fälschlich im Seitentitel

## 2.1 (2026-11-21)
- Fristregel für UVV-Unterweisung und Belastungsübung vereinheitlicht: „jährlich“ heißt einmal pro Kalenderjahr. Ein Nachweis gilt im Jahr, in dem er absolviert wurde, und im ganzen folgenden Jahr (UVV am 25.10.2026 → gültig bis 31.12.2027). Fehlt ein Datum, ist der AGT untauglich
- Die Prüfung steckt an einer zentralen Stelle und wird überall gleich verwendet: täglicher Tauglichkeitslauf, Dashboard, Geräteträger-Liste, Berichte, PDF-/CSV-Export und Wochenreport
- Geräteträger-Liste, Detailansicht und CSV-Export zeigen „UVV gültig bis“ und „Belastungsübung gültig bis“ (31.12. des Folgejahres), abgelaufene Fristen in Rot
- Neuer Bericht „Läuft zum 31.12. ab“: aktive AGT, deren UVV-Unterweisung oder Belastungsübung aus dem Vorjahr stammt, im Dashboard, unter Berichte, im PDF-Bericht und im Wochenreport

## 2.0 (2026-10-24)
- Erste öffentliche Version in einem eigenen Repository, fertige Docker-Images unter `ghcr.io/siliconserver/agent`
- Neue Releases und Images entstehen automatisch, sobald eine neue Version in dieser Datei auf `main` landet
- „Über AGENT“ zeigt den kompletten Changelog und verlinkt das Projekt auf GitHub (Quellcode, Issues, Changelog)
- Impressum- und Datenschutz-Link im Fußbereich sind jetzt pro Installation einstellbar (`IMPRESSUM_URL`, `DATENSCHUTZ_URL`) und werden ohne Eintrag ausgeblendet
- Zeitzone (`TZ`) und Port (`AGENT_PORT`) sind in der `.env` einstellbar
- Die BCC-Adresse der G26-Erinnerung ist jetzt standardmäßig leer und bleibt leer, wenn man sie in den Einstellungen löscht
- Der Offline-Cache der Handy-App wird bei jeder neuen Version automatisch erneuert

## 1.9 (2026-10-03)
- Geräteträger-Liste überarbeitet: Spalte „Aktiv“ entfernt (inaktive AGT sind ohnehin ausgegraut), dafür „UVV Unterweisung“ ergänzt
- Als App auf dem Handy installierbar (Progressive Web App) und mehrere Darstellungsfehler auf dem Handy behoben
- Neues Logo, Seite „Über AGENT“, Fußbereich mit Version
- Zwei-Faktor-Anmeldung mit Authenticator-App und Profil-Menü mit eigener Passwortänderung
- Belastungsübungs-Termine mit AGT-Zuweisung, PDF-Export, Zuweisungs- und Erinnerungsmails
- Geräteträger-Liste sortierbar, inaktive Geräteträger ausblendbar, Geräteträger löschbar
- Dashboard und PDF-Bericht listen taugliche und untaugliche AGT namentlich

## 1.0 (2026-08-23)
- Initialer Stand: Geräteträger-Verwaltung, automatische Tauglichkeitsprüfung, G26-Erinnerungen, Wochenreport, Berichte, CSV-/PDF-Export, Benutzer und Rollen, Einstellungen mit Zeitplan, E-Mail-Texten und Backups
