---
title: Wissen für eine andere KI
area: settings
summary: Nimm mit, was deine Machine gelernt hat, und nutze es in jeder anderen KI. Die Dateien sind für jede KI lesbar.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Alles, was deine Machine lernt, gehört dir. Gib es einer anderen KI wie ChatGPT oder Claude oder behalte es für dich.

## Exportieren

1. Klicke unter **Einstellungen** › **Allgemein** › **Exportieren** neben **Wissen für eine andere KI** auf **Exportieren**.
2. **Nachrichtentext** ist standardmäßig deaktiviert. Exportiert werden nur die Herkunft und der Zeitpunkt. Aktiviere die Option, um auch den Text hinzuzufügen.
3. Aktiviere **Privat und Vorsichtig** nur, wenn du Projekte, die nur für dich sichtbar sind, private Threads und vorsichtige Fleets hinzufügen möchtest.
4. Du kannst ein **Passphrase** festlegen, um die Datei zu verschlüsseln. Sie muss mindestens 10 Zeichen lang sein.
5. Klicke auf **Herunterladen**. Die Datei kann nur einmal heruntergeladen werden.

Das funktioniert sowohl mit einer gehosteten Machine als auch auf deinem eigenen Computer.

## Was enthalten ist

- Personen, Organisationen und Projekte: jeweils eine Markdown-Seite mit ihren Beziehungen zueinander.
- Fakten und Vorlieben: was deine Machine über dich und andere weiß.
- Frühere Fakten: was nicht mehr gilt, weil es beendet oder ersetzt wurde, und wodurch es ersetzt wurde. Fakten, die du entfernt hast, bleiben außen vor.
- Regeln, dein Schreibstil und Signaturen: woran sich deine Entwürfe orientieren.
- Skills: deine Anleitungen, aktiviert und deaktiviert.
- Kontext: Team-Briefings, Zusammenfassungszeilen, Versprechen und offene Aufgaben.
- Was passiert ist: erledigte Aufgaben, Vorschläge deiner Machine, deine Änderungen und Entscheidungen, versendete Nachrichten und was daraus wurde. Nachrichtentexte sind nur enthalten, wenn du sie aktivierst.
- Quellen: Herkunft jedes Eintrags, mit ID und Datum.

Kontakte und Aufgaben sind zusätzlich als Tabellen (CSV) enthalten. Eine README-Datei ganz oben erklärt der KI, wie sie alles lesen soll. Lade die ZIP-Datei als Wissensdatei oder Projekt in die KI hoch.

## Was nicht enthalten ist

Passwörter, Schlüssel und Anmeldedaten werden nie exportiert. Auch die Daten, Einstellungen und Fotos deiner Teammitglieder bleiben außen vor. Wie du deine ganze Machine umziehst, erfährst du unter [Auf einen anderen Computer umziehen](moving.md).

Für Entwickler: [das Dateiformat](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
