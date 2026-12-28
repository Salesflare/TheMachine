---
title: Auf einen anderen Computer umziehen
area: getting-started
summary: Exportiere alles, was deine Machine weiß, in eine verschlüsselte Datei und importiere es auf einer anderen gehosteten oder deiner eigenen Machine.
covers: moving
code: machine/export/moving.py, cli.py, machine/app/export.py
site: Export everything, Download
order: 5
translated: 9881819b47fd63c2
---
Alles, was deine Machine lernt, gehört dir: Nachrichten, Aufgaben, Entwürfe, der Graph, Erinnerungen und Skills. Nimm alles auf eine andere Machine mit oder bewahre eine Kopie auf.

## Export

Auf deinem eigenen Computer:

1. Klicke unter **Einstellungen** › **Allgemein** › **Exportieren** neben „Alles“ auf **Exportieren**.
2. Wähle optional eine Passphrase. Ohne Passphrase erhältst du einen Exportcode in neun Vierergruppen. Schreib ihn auf, du brauchst ihn für den Import.
3. Aktiviere optional **Schlüssel und Tokens einschließen** (dafür ist eine Passphrase erforderlich), damit du deine Quellen nicht erneut verbinden musst.
4. Klicke auf **Export starten** und dann auf **Herunterladen**. Die Datei wird nach 24 Stunden gelöscht oder sofort, wenn du auf **Löschen** klickst.

Auf einer gehosteten Machine sind die Schritte dieselben. Wenn sie pausiert oder beendet ist, nutze stattdessen auf deiner Kontoseite **Alles exportieren** und klicke dann auf **Herunterladen**.

Die Datei ist immer verschlüsselt. Unter „Einstellungen“ wird anschließend aufgelistet, was enthalten ist und was nicht. Bei Google- und Microsoft-Konten, die über unsere gehostete Anmeldung verbunden wurden, musst du dich auf der anderen Seite erneut anmelden.

## Import

1. Klicke unter **Einstellungen** › **Allgemein** › **Exportieren** neben „Importieren“ auf **Datei wählen** und wähle den Export aus.
2. Gib die Passphrase oder den Exportcode ein und klicke auf **Öffnen**. The Machine prüft zuerst die gesamte Datei.
3. Bei einer gehosteten Machine: Klicke auf **Jetzt importieren**. Auf deinem eigenen Computer: Klicke auf **Durch diesen Export ersetzen** und dann auf **Ersetzen**. The Machine startet damit in wenigen Minuten neu. Unter „Einstellungen“ steht dann **Importiert**.

Wenn Schlüssel und Tokens nicht enthalten sind, musst du dich wieder bei deiner KI anmelden. Beim Import siehst du, welches Modell du verwendet hast und welche Tool-Server eingerichtet waren. Auf einer Machine ohne OpenClaw beginnt die Anmeldung mit demselben Modell, sofern dein Abo oder Schlüssel es unterstützt.

Ältere Exporte lassen sich weiterhin mit ihrem ursprünglichen Code oder ihrer Passphrase öffnen. Beim Import wird der aktuelle Inhalt dieser Machine ersetzt, nachdem eine Kopie gesichert wurde. Es wird nichts automatisch versendet: Nachrichten in der Warteschlange warten auf dich. Automatische Nachfassnachrichten und LinkedIn-Sequenzen bleiben pausiert, bis du sie fortsetzt.

Wenn die Einstellungen The Machine auf deinem Computer nicht neu starten können, werden stattdessen die auszuführenden Befehle angezeigt.

Installiere auf einem neuen Computer zuerst [The Machine installieren](self-hosted-setup.md). Kündige anschließend deinen gehosteten Tarif, wenn du ihn nicht mehr brauchst: siehe [Kündigen oder löschen](cancel-and-delete.md).
