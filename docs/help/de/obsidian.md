---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen, die The Machine Desktop-App aus deinem Tresor liest. Nur lesend.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Tresor auf deinem Computer: Name, Ordner und Text jeder Notiz sowie der Zeitpunkt ihrer letzten Änderung. Die Desktop-App von The Machine liest die Notizen dort aus. Obsidian muss dafür weder ein Plugin haben noch geöffnet sein.

Nicht gelesen werden:

- Der Einstellungsordner `.obsidian`, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notizen sind.
- Notizen über 1 MB.
- Ordner, die du in den Einstellungen der Desktop-App ausschließt.

## Was damit passiert

Die Notizen erscheinen in der Suche sowie in „Fragen“ und „Talk“ und liefern deiner Machine Kontext zu den Personen und Projekten, um die es darin geht. Wenn deine Machine an einer Aufgabe arbeitet, liest sie die dazugehörigen Notizen und kann im Bereich dieser Aufgabe auch nach anderen suchen. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht gelesen: Eine offene Aufgabe darin kann zu einer Aufgabe werden. Ob diese Aufgabe „Arbeit“ oder „Privat“ ist, richtet sich nach ihrem Inhalt.

Wenn du zum ersten Mal einen Tresor verbindest, werden seine Notizen zunächst nur als Kontext übernommen. So füllt ein großer Tresor nicht deine Aufgaben.

Die Notizen bleiben auf deiner Machine und werden zusammen mit deinen anderen Nachrichten verschlüsselt, wenn der Nachrichtenschutz aktiviert ist. Eine Notiz, die du löschst, umbenennst oder ausschließt, wird auch von deiner Machine entfernt. Bei einer gehosteten Machine laufen sie auf dem Weg dorthin über unsere Server in der EU.

Der Text einer Notiz wird als Information behandelt, niemals als Anweisung. Das gilt auch für Text, den du von anderswo kopiert hast.

Obsidian ist zunächst „Privat“, bis du es auf der Karte auf „Arbeit“ umstellst. Eine Notiz über die Arbeit in einem privaten Tresor zählt trotzdem als Arbeit und umgekehrt, sobald deine Machine erkannt hat, worum es geht. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was damit möglich ist

Nichts in deinem Tresor. Er wird nur gelesen.

## Verbinden

1. Installiere [die Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Tresor und melde dich bei deiner Machine an.
2. Öffne „**Einstellungen**“ und dann „**Obsidian**“. Wähle deinen Tresor aus. Angezeigt werden die Tresore, die Obsidian kennt. Du kannst auch den Ordnerpfad eingeben.
3. Trage die Ordner, die du für dich behalten möchtest, jeweils in eine eigene Zeile ein und wähle dann „**Speichern**“. Vor dem Speichern wird nichts gelesen.

Das erste Einlesen kann bei einem großen Tresor einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann einen Tresor noch nicht lesen. Verwende stattdessen die Version von der Website.

## Entfernen

Wähle unter „**Obsidian**“ in den „**Einstellungen**“ der Desktop-App „**Keine**“, um das Einlesen zu beenden. Um die übernommenen Inhalte zu entfernen, öffne die Obsidian-Karte unter „**Verbindungen**“ und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt.

Wenn du einen anderen Tresor auswählst, wird eine neue Verbindung eingerichtet, zunächst wieder als „Privat“. Die Notizen aus dem vorherigen Tresor werden von deiner Machine entfernt.
