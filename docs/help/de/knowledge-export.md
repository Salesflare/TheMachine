---
title: Wissen für eine andere KI
area: settings
summary: Übernimm, was deine Machine gelernt hat, in jede andere KI. Als einfache Dateien, die jede KI lesen kann.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Alles, was deine Machine lernt, gehört dir. Gib es an eine andere KI weiter, zum Beispiel ChatGPT oder Claude, oder behalte es für dich.

## Exportieren

1. Öffne **Einstellungen** › **Allgemein** › **Exportieren** und klicke neben **Wissen für eine andere KI** auf **Exportieren**.
2. **Nachrichtentext** ist standardmäßig deaktiviert. Exportiert werden nur die Herkunft und der Zeitpunkt jedes Eintrags. Aktiviere die Option, um auch den Nachrichtentext hinzuzufügen.
3. Aktiviere **Privat und Vorsichtig** nur, wenn du Projekte nur für dich, private Unterhaltungen und vorsichtige Fleets hinzufügen möchtest.
4. Optional kannst du eine **Passphrase** festlegen (mindestens 10 Zeichen), um die Datei zu verschlüsseln.
5. Klicke auf **Herunterladen**. Die Datei kann nur einmal heruntergeladen werden.

Das funktioniert bei einer gehosteten Machine genauso wie auf deinem eigenen Computer.

## Was enthalten ist

- Personen, Organisationen und Projekte: jeweils eine Markdown-Seite mit ihren Beziehungen zueinander.
- Fakten und Präferenzen: Was deine Machine über dich und andere weiß.
- Frühere Fakten: Was nicht mehr gilt, weil es beendet oder ersetzt wurde, und wodurch es ersetzt wurde. Fakten, die du entfernt hast, bleiben ausgeschlossen.
- Regeln, dein Schreibstil und Signaturen: Was deine Entwürfe berücksichtigen.
- Skills: deine Anleitungen, aktiviert und deaktiviert.
- Kontext: Team-Briefings, Zusammenfassungen, Versprechen und offene Aufgaben.
- Was passiert ist: erledigte Aufgaben, Vorschläge deiner Machine, was du geändert und entschieden hast, was gesendet wurde und was daraus wurde. Nachrichtentext ist nur enthalten, wenn du ihn aktivierst.
- Quellen: Woher jeder Eintrag stammt, mit ID und Datum, sowie wann sich eine Nachricht nach dem Lesen geändert hat. Wird eine Nachricht an ihrem Ursprungsort gelöscht, bleiben nur ihre ID und der Zeitpunkt, zu dem sie gesendet wurde. Ausgeschlossene Nachrichten und gelöschte Personen bleiben vollständig außen vor.
- Wie die Inhalte entstanden sind: Welches KI-Modell und welche Version deiner Machine die einzelnen Einträge erstellt haben und auf welchen Anweisungen sie basierten.

Kontakte und Aufgaben gibt es außerdem als Tabellen (CSV). Eine README-Datei ganz oben erklärt der KI, wie sie alles lesen soll. Lade die ZIP-Datei als Wissensdatei oder Projekt in die KI hoch.

## Was nicht enthalten ist

Passwörter, Schlüssel und Anmeldedaten sind nie enthalten. Auch die Daten, Einstellungen und Fotos deiner Teammitglieder bleiben außen vor. Wenn du deine gesamte Machine übertragen möchtest, lies den Artikel [Auf einen anderen Computer übertragen](moving.md).

Für Entwickler: [das Dateiformat](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
