---
title: Auf deinem eigenen Computer ausführen
area: getting-started
summary: Installiere die Open-Source-App unter Linux, macOS oder Windows. Kostenlos, mit deinem eigenen Modell und deinen eigenen Daten.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Führe The Machine kostenlos auf deinem eigenen Computer aus. Sie ist Open Source (AGPL), und deine Daten bleiben bei dir. Für die Installation brauchst du ein Terminal. Deine Konten verbindest du ohne Terminal.

## Voraussetzungen

- Eine KI: dein ChatGPT- oder Claude-Abo oder ein API-Schlüssel.
- Python 3.12 oder neuer und Node.js 24 (24.16 oder neuer) oder 26.1 oder neuer, nicht 25.
- Tailscale, um dein Dashboard auf deinem Handy aufzurufen.
- Ein normales Benutzerkonto, nicht root.

## Installation

Unter Linux oder macOS (macOS ist in der Beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Unter Windows (Beta) läuft die App in WSL2. Führe in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` aus. Damit wird WSL2 mit Ubuntu und allem eingerichtet, was die App braucht. Anschließend wird `./install.sh` ausgeführt.

Bist du dort bereits mit einem kostenpflichtigen Claude-Abo bei Claude Code angemeldet? Dann fragt dich der Installer, ob deine Machine es verwenden darf. So musst du dich nicht noch einmal bei einem Modell anmelden. Andernfalls wählst du deine KI im Dashboard aus: [KI auswählen](choose-your-ai.md).

Verwendest du auf diesem Computer bereits OpenClaw? Dann arbeitet deine Machine damit und übernimmt Modell und Anmeldung von dort.

Der Installer findet deine Konten, verbindet sie nacheinander und zeigt eine Vorschau der letzten Woche, bevor etwas aktiviert wird.

## Nach der Installation

- Verbinde deine E-Mail: Wähle oben in **Aufgaben** **Gmail** (oder **Outlook**) und dann **Diese Machine koppeln**, um sie mit deinem Konto zu verbinden. Ohne Konto findest du direkt darunter **Eigene App nutzen**.
- Wähle dann **Mit Google anmelden** (oder bei Outlook **Mit Microsoft anmelden**). E-Mail und Kalender werden zusammen verbunden.
- Wenn du die Vorschau übersprungen hast, beginnt deine Machine mit der ersten Durchsicht, sobald deine KI einen kurzen Test bestanden hat und die erste E-Mail eingetroffen ist. Unter **Aufgaben** siehst du den Fortschritt und anschließend, was sie gelesen hat.
- Weitere Quellen: **Verbindungen** und dann die gewünschte Quellenart. Für deine eigene Google-Client- oder Entra-App: `assistant connect` in einem Terminal.
- Auf dem Computer, auf dem deine Machine läuft, öffnet `assistant open` dein Dashboard ohne Tailscale. Bei der ersten Installation wird es am Ende automatisch geöffnet. Der Browser bleibt nach deiner letzten Nutzung 30 Tage lang angemeldet. Mit `assistant open --sign-out` meldest du dich ab. Auf einem Mac oder unter Windows wurde das noch nicht getestet.
- Prüfe alles mit `assistant doctor`. Der Befehl gibt für jedes Problem eine Lösung aus.
- Installiert wird die neueste signierte Version. Die App aktualisiert sich jede Nacht automatisch und ausschließlich mit signierten Versionen, wenn gerade nichts läuft. Unter Linux und Windows übernimmt das ein System-Timer, auf dem Mac ein Hintergrundprozess. War ein Mac die ganze Nacht im Ruhezustand, wird er beim Aufwachen aktualisiert. Schlägt ein Update fehl oder ist deine Machine seit einer Woche nicht mehr aktuell, erscheint eine Aufgabe. Wenn du stattdessen manuell aktualisieren möchtest, setze `"auto_update": false` in config.json und führe `./install.sh` erneut aus.
- Kopple deine Machine mit deinem Konto. Nach der Anmeldung öffnet die Handy-App sie. Der Installer bietet dir das am Ende an. Später kannst du `assistant pair` ausführen. Mit `assistant unpair` machst du es rückgängig.

Die vollständige Anleitung findest du im Repository: [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
