---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Die App ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Zum Verbinden deiner Konten nicht.

## Was du brauchst

- OpenClaw 2026.11.10 oder neuer, den Open-Source-Agenten, auf dem The Machine läuft. Der Installer bietet an, OpenClaw zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, aber nicht 25.
- Tailscale, um von deinem Handy auf dein Dashboard zuzugreifen.
- Ein normales Benutzerkonto, nicht root.

## Installation

Unter Linux oder macOS (macOS ist noch in der Beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Damit werden WSL2 mit Ubuntu und alle benötigten Komponenten eingerichtet. Anschließend wird `./install.sh` ausgeführt.

Der Installer erkennt deine Konten, verbindet sie nacheinander und zeigt eine Vorschau der letzten Woche, bevor irgendetwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mail: Tippe oben in **Aufgaben** auf **Gmail** (oder **Outlook**) und dann auf **Diese Machine koppeln**, um sie mit deinem Konto zu verbinden. Ohne Konto findest du direkt darunter **Eigene App nutzen**.
- Tippe anschließend auf **Mit Google anmelden** (bei Outlook auf **Mit Microsoft anmelden**). E-Mail und Kalender werden gemeinsam verbunden.
- Weitere Quellen: Öffne **Verbindungen** und wähle dann den jeweiligen Quellentyp. Für deinen eigenen Google-Client oder deine Entra-App: Führe in einem Terminal `assistant connect` aus.
- Prüfe alles mit `assistant doctor`. Für jedes Problem wird eine Lösung angezeigt.
- Installiert wird die neueste signierte Version. Updates werden ebenfalls als signierte Versionen bereitgestellt.
- Kopple deine Machine mit deinem Konto, dann öffnet die Handy-App sie nach der Anmeldung. Durch Entkoppeln wird diese Verknüpfung entfernt.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
