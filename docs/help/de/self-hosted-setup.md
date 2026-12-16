---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Nutze The Machine kostenlos auf deinem eigenen Computer. Sie ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Deine Konten verbindest du ohne Terminal.

## Voraussetzungen

- OpenClaw 2026.11.10 oder neuer, der Open-Source-Agent, auf dem The Machine läuft. Der Installer bietet an, ihn zu installieren.
- Python 3.12 oder neuer und Node.js 24 (24.22.1 oder neuer) oder 26.12.1 oder neuer, nicht 25.
- Tailscale, damit du dein Dashboard von deinem Handy aus aufrufen kannst.
- Ein normales Benutzerkonto, kein Root-Konto.

## Installation

Unter Linux oder macOS (macOS ist in der Beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Dadurch werden WSL2 mit Ubuntu und alle benötigten Komponenten eingerichtet. Anschließend wird `./install.sh` ausgeführt.

Bist du dort bereits bei Claude Code angemeldet und hast einen kostenpflichtigen Claude-Tarif? Der Installer fragt, ob deine Machine ihn nutzen darf. So musst du dich nicht noch einmal bei einem Modell anmelden.

Der Installer findet deine Konten, verbindet sie nacheinander und zeigt dir eine Vorschau der letzten Woche, bevor etwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mail: Klicke oben in **Aufgaben** auf **Gmail** (oder **Outlook**) und dann auf **Diese Machine koppeln**, um sie mit deinem Konto zu koppeln. Ohne Konto findest du direkt darunter **Eigene App nutzen**.
- Klicke anschließend auf **Mit Google anmelden** (oder bei Outlook auf **Mit Microsoft anmelden**). E-Mail und Kalender werden gemeinsam verbunden.
- Wenn du die Vorschau übersprungen hast, beginnt deine Machine mit ihrem ersten Durchlauf, sobald deine KI einen kurzen Test bestanden hat und die erste E-Mail eingegangen ist. **Aufgaben** zeigt den Fortschritt und anschließend, was sie gelesen hat.
- Weitere Quellen: **Verbindungen**, dann den Quellentyp. Für deinen eigenen Google-Client oder deine eigene Entra-App: `assistant connect` in einem Terminal.
- Auf dem Computer, auf dem deine Machine läuft, öffnet `assistant open` dein Dashboard ohne Tailscale. Bei der ersten Installation wird es am Ende für dich geöffnet. Du bleibst in diesem Browser bis zu 30 Tage nach der letzten Nutzung angemeldet. Mit `assistant open --sign-out` meldest du dich ab. Auf dem Mac und unter Windows noch nicht getestet.
- Prüfe alles mit `assistant doctor`. Für jedes Problem wird eine Lösung angezeigt.
- Installiert wird die neueste signierte Version. Deine Machine aktualisiert sich jede Nacht ausschließlich mit signierten Versionen, wenn gerade nichts läuft. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundjob. Wenn ein Mac die Nacht über im Ruhezustand war, wird die Aktualisierung beim Aufwachen ausgeführt. Schlägt eine Aktualisierung fehl oder war deine Machine eine Woche lang nicht aktuell, erscheint eine Aufgabe. Um stattdessen manuell zu aktualisieren, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Koppel deine Machine mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Der Installer bietet das am Ende an. Später kannst du `assistant pair` ausführen. Mit `assistant unpair` machst du es rückgängig.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
