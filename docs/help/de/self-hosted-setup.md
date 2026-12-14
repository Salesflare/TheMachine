---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Sie ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Zum Verbinden deiner Konten nicht.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, die Open-Source-Software, auf der The Machine läuft. Das Installationsprogramm bietet an, sie zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, damit du dein Dashboard vom Handy aus erreichst.
- Ein normales Benutzerkonto, nicht root.

## Installation

Unter Linux oder macOS (macOS ist in der Betaphase):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Betaphase) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Damit wird WSL2 mit Ubuntu und allem eingerichtet, was die App braucht. Anschließend wird `./install.sh` ausgeführt.

Das Installationsprogramm findet deine Konten, verbindet sie nacheinander und zeigt dir eine Vorschau der vergangenen Woche, bevor etwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mail: Tippe oben in **Aufgaben** auf **Gmail** (oder **Outlook**) und dann auf **Diese Machine koppeln**, um sie mit deinem Konto zu verbinden. Wenn du kein Konto hast, findest du **Eigene App nutzen** direkt darunter.
- Tippe anschließend auf **Mit Google anmelden** (bei Outlook auf **Mit Microsoft anmelden**). E-Mail und Kalender werden gemeinsam verbunden.
- Weitere Quellen: **Verbindungen**, dann den Typ der Quelle. Für deinen eigenen Google-Client oder deine eigene Entra-App: Führe `assistant connect` in einem Terminal aus.
- Überprüfe alles mit `assistant doctor`. Der Befehl zeigt für jedes Problem eine Lösung an.
- Die neueste signierte Version wird installiert. Außerdem aktualisiert sich die App jede Nacht ausschließlich mit signierten Versionen, sofern gerade nichts ausgeführt wird. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundprozess. War dein Mac die ganze Nacht im Ruhezustand, wird die App aktualisiert, sobald er wieder aufwacht. Wenn ein Update fehlschlägt oder deine Machine seit einer Woche nicht mehr aktuell ist, erscheint eine Aufgabe. Wenn du stattdessen manuell aktualisieren möchtest, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple deine Machine mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Wenn du die Kopplung aufhebst, wird diese Verknüpfung entfernt.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
