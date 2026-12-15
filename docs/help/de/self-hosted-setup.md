---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Die App ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Zum Verbinden deiner Konten nicht.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, der Open-Source-Agent, auf dem The Machine läuft. Der Installer bietet an, ihn zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, um dein Dashboard vom Handy aus aufzurufen.
- Ein normales Benutzerkonto, nicht root.

## Installation

Unter Linux oder macOS (macOS ist in der Betaphase):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Damit werden WSL2 mit Ubuntu und alle benötigten Komponenten eingerichtet. Anschließend wird `./install.sh` ausgeführt.

Bist du dort bereits bei Claude Code angemeldet und hast einen kostenpflichtigen Claude-Tarif? Der Installer fragt, ob deine Machine ihn nutzen darf. So musst du dich nicht noch einmal bei einem Modell anmelden.

Der Installer findet deine Konten, verbindet sie nacheinander und zeigt eine Vorschau der letzten Woche, bevor etwas aktiviert wird.

## Nach der Installation

- E-Mail verbinden: Tippe oben in **Aufgaben** auf **Gmail** (oder **Outlook**) und dann auf **Diese Machine koppeln**, um sie mit deinem Konto zu verbinden. Wenn du kein Konto hast, findest du direkt darunter **Eigene App nutzen**.
- Tippe anschließend auf **Mit Google anmelden** (oder bei Outlook auf **Mit Microsoft anmelden**). E-Mail und Kalender werden gemeinsam verbunden.
- Weitere Quellen: **Verbindungen** und dann den Typ der Quelle. Für eine eigene Google-Client- oder Entra-App: Führe `assistant connect` in einem Terminal aus.
- Auf dem Computer, auf dem deine Machine läuft, öffnet `assistant open` dein Dashboard ohne Tailscale. Bei der Erstinstallation wird es am Ende automatisch geöffnet. Der Browser bleibt 30 Tage lang angemeldet, nachdem du ihn zuletzt verwendet hast. Mit `assistant open --sign-out` meldest du dich ab. Auf Mac und Windows noch nicht getestet.
- Überprüfe alles mit `assistant doctor`. Für jedes Problem wird eine Lösung ausgegeben.
- Die App installiert das neueste signierte Release und aktualisiert sich jede Nacht ausschließlich mit signierten Releases, wenn gerade nichts läuft. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundjob. Ein Mac, der über Nacht im Ruhezustand war, aktualisiert sich beim Aufwachen. Wenn ein Update fehlschlägt oder deine Machine eine Woche lang nicht aktuell war, erscheint eine Aufgabe dazu. Wenn du stattdessen manuell aktualisieren möchtest, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple sie mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Der Installer bietet das am Ende an. Später kannst du `assistant pair` ausführen. Zum Aufheben der Kopplung führe `assistant unpair` aus.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
