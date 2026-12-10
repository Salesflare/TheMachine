---
title: Auf einen anderen Computer übertragen
area: getting-started
summary: Exportiere alles, was deine Machine weiß, in eine verschlüsselte Datei und importiere sie auf einer anderen Machine, gehostet oder auf deinem eigenen Computer.
covers: moving
code: moving.py, cli.py, machine/app/export.py
site: Export everything, Delete it now, Download
order: 5
translated: a9df0f9bde9829fa
---
Alles, was deine Machine lernt, gehört dir: Nachrichten, Aufgaben, Entwürfe, der Graph, Erinnerungen und Skills. Übertrage alles auf eine andere Machine oder bewahre eine Kopie auf.

## Exportieren

Auf deinem eigenen Computer:

1. Drücke unter **Einstellungen** › **Allgemein** › **Exportieren** neben **Alles** auf **Exportieren**.
2. Du kannst optional eine Passphrase festlegen. Ohne Passphrase erhältst du einen Exportcode in neun Vierergruppen. Notiere ihn dir, du brauchst ihn beim Import.
3. Aktiviere optional **Schlüssel und Tokens einschließen** (dafür ist eine Passphrase erforderlich), damit du deine Quellen nicht noch einmal verbinden musst.
4. Drücke auf **Export starten** und dann auf **Herunterladen**. Die Datei wird nach 24 Stunden gelöscht oder sofort, wenn du auf **Löschen** drückst.

Auf einer gehosteten Machine öffnet **Exportieren** neben **Alles** deine Kontoseite. Drücke auf **Alles exportieren** und dann auf **Herunterladen**. Deine Machine löscht die Datei nach 24 Stunden oder sofort, wenn du auf **Jetzt löschen** drückst.

Die Datei ist immer verschlüsselt. Unter „Einstellungen“ siehst du anschließend, was darin enthalten ist und was nicht. Bei Google- und Microsoft-Konten, die über unsere gehostete Anmeldung verbunden sind, musst du dich auf der anderen Seite erneut anmelden.

## Importieren

1. Drücke unter **Einstellungen** › **Allgemein** › **Exportieren** neben **Importieren** auf **Datei wählen** und wähle den Export aus.
2. Gib die Passphrase oder den Exportcode ein und drücke auf **Öffnen**. Die Machine prüft zuerst die gesamte Datei.
3. Auf einer gehosteten Machine: Drücke auf **Jetzt importieren**. Auf deinem eigenen Computer: Drücke auf **Durch diesen Export ersetzen** und dann auf **Ersetzen**. Die Machine startet in wenigen Minuten damit neu. Unter „Einstellungen“ steht dann **Importiert**.

Ältere Exporte lassen sich weiterhin mit ihrem ursprünglichen Code oder ihrer Passphrase öffnen. Beim Import wird der aktuelle Inhalt dieser Machine ersetzt, nachdem eine Kopie gesichert wurde. Nichts wird automatisch gesendet: Nachrichten in der Warteschlange warten auf dich.

Wenn „Einstellungen“ die Machine auf deinem Computer nicht neu starten kann, zeigt sie dir stattdessen die auszuführenden Befehle.

Richte auf einem neuen Computer zuerst [The Machine ein](self-hosted-setup.md). Kündige anschließend deinen gehosteten Tarif, wenn du ihn nicht mehr brauchst: siehe [Kündigen oder löschen](cancel-and-delete.md).
