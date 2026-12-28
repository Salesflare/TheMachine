---
title: OpenClaw nicht mehr auf deinem eigenen Computer verwenden
area: getting-started
summary: Lass deine mit OpenClaw installierte Machine ihre Aufgaben selbst erledigen, mit dem Modell und den Schlüsseln, die du schon hast.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Für eine Machine auf deinem eigenen Computer, die mit OpenClaw installiert wurde. Sie erledigt alle Aufgaben selbst, und du musst nichts neu einrichten. OpenClaw bleibt ganz deins: Die eigene KI, Schlüssel, Tools, Chats und Dateien bleiben unverändert. Nur das Plugin von The Machine wird dort deaktiviert und ein kleines Plugin installiert, das wie bisher verhindert, dass Schlüssel in gespeicherten Chats landen. Willst du das nicht? Füge in Schritt 3 `--without-key-guard` hinzu.

## Wenn du OpenClaw verwendest und The Machine ohne OpenClaw nutzen möchtest

1. Führe in einem Terminal `assistant openclaw unused` aus. Dabei wird noch nichts geändert: Es wird aufgelistet, was übernommen wird, was nicht und was eingeschränkt wird.
2. Wenn du zur Anmeldung aufgefordert wirst, führe `assistant openclaw sign-ins` aus und öffne den Link. Für ein **ChatGPT-Abo** musst du dich direkt bei The Machine anmelden und **Auch für Aufgaben, die sie selbst erledigt** aktivieren. Ein **Claude-Abo** wird über Claude Code auf diesem Computer eingerichtet.
3. Passt die Liste? Führe `assistant openclaw unused --yes` aus. Deine Machine stellt dir vorher zu jedem Schlüssel und jeder Adresse eine kurze Frage. Wenn du eine Frage nicht beantwortest, nutzt sie weiter OpenClaw und erklärt warum.

Ein Modell, das nur einspringt, wenn das Hauptmodell ausfällt, und hier nicht angemeldet ist, bleibt außen vor. Es wird in der Liste aufgeführt.

Ab jetzt wählst du die KI unter **Einstellungen** bei **Modell** aus. Änderungen in OpenClaw gelten dann nicht mehr für The Machine.

Behalte den OpenClaw-Ordner `~/.openclaw`. Die Notizen und Skills deiner Assistentin, ihre Tool-Regeln und deine Tool-Server bleiben erhalten. Das OpenClaw-Programm selbst kann beendet werden. Wenn der Ordner fehlt, zeigt das Dashboard an, was nicht gefunden wurde.

## The Machine in deinem OpenClaw verwenden

In deinen OpenClaw-Chats stehen die Plugin-Tools von The Machine nicht mehr zur Verfügung. Um The Machine dort wieder zu verwenden, verbinde sie als KI: Sieh dir „Aus OpenClaw“ unter [KI-Verbindungen](ai-connections.md) an.

- Funktioniert wieder: deine Aufgaben, was The Machine gelernt hat, Erinnerungen, Routinen und Entwürfe ändern.
- Nur im Dashboard: etwas vergessen, eine Webseite beobachten und einen Fehler melden.

## Zurückwechseln

Um zurückzuwechseln, starte OpenClaw und führe dann `assistant openclaw back` aus. Dadurch wird das Plugin von The Machine dort wieder aktiviert. Wenn deine Machine so nicht startet, läuft sie wie bisher ohne OpenClaw weiter. Andernfalls verwendet sie wieder die OpenClaw-Einstellungen und löscht ihre eigene Kopie der Schlüssel, also auch Schlüssel, die du seitdem in The Machine hinzugefügt hast.
