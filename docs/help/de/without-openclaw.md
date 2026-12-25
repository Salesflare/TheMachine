---
title: OpenClaw auf deinem eigenen Computer nicht mehr verwenden
area: getting-started
summary: Lass deine mit OpenClaw installierte Machine ihre Arbeit selbst erledigen, mit dem Modell und den Schlüsseln, die du schon hast.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
Für eine Machine auf deinem eigenen Computer, die du mit OpenClaw installiert hast. Sie kann alle Aufgaben selbst erledigen, ohne dass du etwas neu einrichten musst. OpenClaw bleibt ganz bei dir: Die eigene KI, Schlüssel, Tools, Chats und Dateien bleiben unverändert. Nur das Plugin von The Machine wird dort deaktiviert.

## Wenn du OpenClaw nutzt und The Machine ohne OpenClaw arbeiten soll

1. Führe in einem Terminal `assistant openclaw unused` aus. Dabei ändert sich noch nichts: Es wird aufgelistet, was übernommen wird, was nicht und was nur eingeschränkt funktioniert.
2. Wenn du dich anmelden sollst, führe `assistant openclaw sign-ins` aus und öffne den Link. Für ein **ChatGPT-Abo** musst du dich bei The Machine selbst anmelden und **Auch für Aufgaben, die sie selbst erledigt** aktivieren. Ein **Claude-Abo** wird auf diesem Computer über Claude Code eingerichtet.
3. Ist die Liste für dich in Ordnung? Führe `assistant openclaw unused --yes` aus. Deine Machine stellt dir zunächst zu jedem Schlüssel und jeder Adresse eine kurze Frage. Wenn du auf eine davon nicht antwortest, verwendet sie weiter OpenClaw und erklärt warum.

Ein Modell, das nur einspringt, wenn das Hauptmodell ausfällt, und hier nicht angemeldet ist, bleibt außen vor. Die Liste führt es auf.

Ab dann wählst du die KI unter **Einstellungen**, **Modell**. Was du in OpenClaw änderst, gilt nicht mehr für The Machine.

Lass den OpenClaw-Ordner `~/.openclaw` bestehen. Die Notizen und Skills deiner Assistentin, ihre Regeln für Tools und deine Tool-Server bleiben dort. Das OpenClaw-Programm selbst funktioniert möglicherweise nicht mehr. Wenn der Ordner fehlt, zeigt das Dashboard an, was fehlt.

Um zurückzuwechseln, starte OpenClaw und führe dann `assistant openclaw back` aus. Dadurch wird das Plugin von The Machine dort wieder aktiviert. Wenn deine Machine so nicht startet, läuft sie wie bisher ohne OpenClaw weiter. Andernfalls verwendet sie wieder die Einstellungen von OpenClaw und löscht ihre eigene Kopie der Schlüssel, also auch Schlüssel, die du seitdem in The Machine hinzugefügt hast.
