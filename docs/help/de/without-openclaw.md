---
title: OpenClaw auf deinem eigenen Rechner nicht mehr verwenden
area: getting-started
summary: Lass eine Machine, die du mit OpenClaw auf deinem eigenen Rechner installiert hast, ihre Aufgaben selbst erledigen. Dabei kannst du das Modell und die Schlüssel weiterverwenden, die du bereits hast.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Für eine Machine, die du mit OpenClaw auf deinem eigenen Rechner installiert hast. Sie kann alle Aufgaben selbst erledigen, ohne dass du etwas neu einrichten musst. OpenClaw bleibt unverändert: Die eigene KI, Schlüssel, Tools, Chats und Dateien bleiben erhalten. Nur das Plugin von The Machine wird dort deaktiviert. Ein kleines Plugin kommt hinzu, das wie bisher verhindert, dass Schlüssel in gespeicherten Chats landen. Möchtest du das nicht? Füge in Schritt 3 `--without-key-guard` hinzu.

## Wenn du OpenClaw verwendest und The Machine ohne OpenClaw nutzen möchtest

1. Führe im Terminal `assistant openclaw unused` aus. Dabei wird noch nichts geändert. Der Befehl zeigt dir, was übernommen wird, was nicht und was eingeschränkt wird.
2. Wenn du zur Anmeldung aufgefordert wirst, führe `assistant openclaw sign-ins` aus und öffne den Link. Für ein **ChatGPT-Abo** musst du dich direkt bei The Machine anmelden und **Auch für Aufgaben, die sie selbst erledigt** aktivieren. Ein **Claude-Abo** wird auf diesem Rechner über Claude Code verbunden.
3. Ist die Liste in Ordnung? Führe `assistant openclaw unused --yes` aus. Deine Machine stellt dir zu jedem Schlüssel und jeder Adresse zuerst eine kurze Frage. Wenn etwas unbeantwortet bleibt, verwendet sie OpenClaw weiter und erklärt warum.

Ein Modell, das nur einspringt, wenn das Hauptmodell ausfällt, und hier nicht angemeldet ist, bleibt außen vor. Es wird in der Liste aufgeführt.

Von da an wählst du die KI unter **Einstellungen** und **Modell** aus. Änderungen an OpenClaw gelten dann nicht mehr für The Machine.

Lass den OpenClaw-Ordner `~/.openclaw` bestehen. Die Notizen und Skills deiner Assistentin, ihre Regeln für Tools und deine Tool-Server bleiben erhalten. Das OpenClaw-Programm selbst wird möglicherweise beendet. Wenn der Ordner fehlt, zeigt das Dashboard an, was fehlt.

Um zurückzuwechseln, starte OpenClaw und führe dann `assistant openclaw back` aus. Dadurch wird das Plugin von The Machine dort wieder aktiviert. Wenn deine Machine auf diese Weise nicht startet, läuft sie wie zuvor ohne OpenClaw weiter. Andernfalls verwendet sie wieder die Einstellungen von OpenClaw und löscht ihre eigenen Schlüsselkopien, darunter auch die Kopie eines Schlüssels, den du seitdem in The Machine hinzugefügt hast.
