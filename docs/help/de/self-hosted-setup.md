---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Sie ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Deine Konten zu verbinden ist ganz einfach.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, der Open-Source-Agent, auf dem The Machine läuft. Das Installationsprogramm bietet an, OpenClaw zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, damit du von deinem Handy auf dein Dashboard zugreifen kannst.
- Ein normales Benutzerkonto, kein Root-Konto.

## Installation

Unter Linux oder macOS (macOS ist in der Beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft sie in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Der Befehl richtet WSL2 mit Ubuntu und allem ein, was die App braucht, und führt dann `./install.sh` aus.

Das Installationsprogramm findet deine Konten, verbindet sie nacheinander und zeigt eine Vorschau der letzten Woche, bevor irgendetwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mails: Klicke oben in **Aufgaben** auf **Gmail** (oder **Outlook**) und dann auf **Diese Machine koppeln**, um sie mit deinem Konto zu verbinden. Direkt darunter findest du **Eigene App nutzen**, wenn du kein Konto hast.
- Klicke anschließend auf **Mit Google anmelden** (oder bei Outlook auf **Mit Microsoft anmelden**). E-Mails und Kalender werden gemeinsam verbunden.
- Weitere Quellen: **Verbindungen**, dann die gewünschte Quellenart. Für deinen eigenen Google-Client oder deine eigene Entra-App: Führe `assistant connect` in einem Terminal aus.
- Prüfe alles mit `assistant doctor`. Der Befehl gibt für jedes Problem eine Lösung aus.
- Das Installationsprogramm installiert die neueste signierte Version und aktualisiert sie jede Nacht, wenn nichts läuft. Es verwendet nur signierte Versionen. Unter Linux und Windows geschieht das über einen System-Timer, auf dem Mac über einen Hintergrundprozess. Wenn der Mac die ganze Nacht im Ruhezustand war, wird die Aktualisierung beim Aufwachen ausgeführt. Schlägt eine Aktualisierung fehl oder ist deine Machine seit einer Woche nicht mehr aktuell, weist dich eine Aufgabe darauf hin. Um stattdessen manuell zu aktualisieren, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple sie mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Das Installationsprogramm bietet dir die Kopplung am Ende an. Später kannst du `assistant pair` ausführen. Beim Entkoppeln wird diese Verknüpfung entfernt.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
