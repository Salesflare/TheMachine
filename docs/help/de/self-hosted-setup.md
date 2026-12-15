---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Sie ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Zum Verbinden deiner Konten nicht.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, der Open-Source-Agent, auf dem The Machine läuft. Das Installationsprogramm bietet an, ihn zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, damit du vom Handy aus auf dein Dashboard zugreifen kannst.
- Ein normales Benutzerkonto, nicht root.

## Installation

Unter Linux oder macOS (macOS ist in der Beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Dadurch wird WSL2 mit Ubuntu und allen benötigten Komponenten eingerichtet. Anschließend wird `./install.sh` ausgeführt.

Bist du dort bereits bei Claude Code angemeldet und hast einen kostenpflichtigen Claude-Tarif? Das Installationsprogramm fragt, ob deine Machine ihn nutzen darf. Dann musst du dich nicht noch einmal bei einem Modell anmelden.

Das Installationsprogramm findet deine Konten, verbindet sie nacheinander und zeigt eine Vorschau der letzten Woche, bevor etwas aktiviert wird.

## Nach der Installation

- E-Mails verbinden: Drücke oben in „**Aufgaben**“ auf „**Gmail**“ (oder „**Outlook**“) und dann auf „**Diese Machine koppeln**“, um sie mit deinem Konto zu verbinden. Wenn du kein Konto hast, findest du direkt darunter „**Eigene App nutzen**“.
- Drücke dann auf „**Mit Google anmelden**“ (bei Outlook auf „**Mit Microsoft anmelden**“). E-Mail und Kalender werden gemeinsam verbunden.
- Weitere Quellen: „**Verbindungen**“ und dann den passenden Quellentyp. Für einen eigenen Google-Client oder eine eigene Entra-App: `assistant connect` in einem Terminal ausführen.
- Überprüfe alles mit `assistant doctor`. Für jedes Problem wird eine Lösung angezeigt.
- Es wird die neueste signierte Version installiert. Jede Nacht aktualisiert sich die App automatisch, aber nur mit signierten Versionen und wenn gerade nichts läuft. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundprozess. Wenn der Mac nachts im Ruhezustand war, wird er beim Aufwachen aktualisiert. Schlägt ein Update fehl oder ist deine Machine seit einer Woche nicht mehr aktuell, erscheint eine Aufgabe dazu. Wenn du stattdessen manuell aktualisieren möchtest, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple sie mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Das Installationsprogramm bietet die Kopplung am Ende an. Später kannst du `assistant pair` ausführen. Um die Kopplung aufzuheben, führe `assistant unpair` aus.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
