---
title: The Machine auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Die App ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Deine Konten verbindest du ohne Terminal.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, der Open-Source-Agent, auf dem The Machine läuft. Der Installer bietet an, ihn zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, damit du über dein Handy auf dein Dashboard zugreifen kannst.
- Ein normales Benutzerkonto, kein Root-Konto.

## Installation

Unter Linux oder macOS (macOS ist in der Betaphase):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Dadurch wird WSL2 mit Ubuntu und allem eingerichtet, was die App braucht. Anschließend wird `./install.sh` ausgeführt.

Bist du dort bereits bei Claude Code angemeldet und hast einen kostenpflichtigen Claude-Tarif? Der Installer fragt, ob deine Machine ihn verwenden darf. So musst du dich nicht noch einmal bei einem Modell anmelden.

Der Installer findet deine Konten, verbindet sie nacheinander und zeigt dir eine Vorschau der letzten Woche, bevor etwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mails: Tippe oben in „**Aufgaben**“ auf „**Gmail**“ (oder „**Outlook**“) und dann auf „**Diese Machine koppeln**“, um sie mit deinem Konto zu verbinden. Ohne Konto findest du direkt darunter „**Eigene App nutzen**“.
- Tippe anschließend auf „**Mit Google anmelden**“ (oder bei Outlook auf „**Mit Microsoft anmelden**“). E-Mail und Kalender werden gemeinsam verbunden.
- Weitere Quellen: „**Verbindungen**“ und dann den jeweiligen Quellentyp. Für deine eigene Google-Client- oder Entra-App: Führe `assistant connect` in einem Terminal aus.
- Auf dem Computer, auf dem deine Machine läuft, öffnet `assistant open` dein Dashboard ohne Tailscale. Du bleibst in diesem Browser bis zu 30 Tage nach deiner letzten Nutzung angemeldet. Mit `assistant open --sign-out` meldest du dich ab. Auf einem Mac oder unter Windows wurde das noch nicht getestet.
- Überprüfe alles mit `assistant doctor`. Für jedes Problem wird eine Lösung angezeigt.
- Installiert wird die neueste signierte Version. Die App aktualisiert sich jede Nacht selbst, aber nur mit signierten Versionen und wenn gerade nichts läuft. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundprozess. War ein Mac über Nacht im Ruhezustand, wird die Aktualisierung beim Aufwachen durchgeführt. Schlägt eine Aktualisierung fehl oder ist deine Machine seit einer Woche nicht mehr aktuell, weist dich eine Aufgabe darauf hin. Für manuelle Aktualisierungen setze stattdessen `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple deine Machine mit deinem Konto. Nach der Anmeldung öffnet sie sich dann in der Handy-App. Der Installer bietet das am Ende an. Später kannst du `assistant pair` ausführen. Mit `assistant unpair` machst du es rückgängig.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
