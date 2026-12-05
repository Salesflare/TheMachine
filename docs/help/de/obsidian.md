---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen, gelesen aus deinem Tresor von der Desktop-App von The Machine, über Obsidian Sync oder aus einem Ordner auf dem Computer deiner Machine. Nur lesend.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Tresor: Name, Ordner und Text jeder Notiz sowie der Zeitpunkt ihrer letzten Änderung. Obsidian muss dafür weder geöffnet sein noch ein Plugin haben.

Nicht gelesen werden:

- Der Einstellungsordner `.obsidian`, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notizen sind.
- Notizen mit mehr als 1 MB.
- Ordner, die du ausschließt.

## Was damit geschieht

Die Notizen erscheinen in der Suche, in Ask und Talk und geben deiner Machine Kontext zu den darin erwähnten Personen und Projekten. Wenn deine Machine eine Aufgabe bearbeitet, liest sie die passenden Notizen und kann weitere Notizen durchsuchen, aber nur im Bereich der Aufgabe. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht gelesen: Eine darin offene Aufgabe kann zu einer Aufgabe werden. Ob diese Aufgabe Arbeit oder privat ist, richtet sich nach ihrem Inhalt.

Wenn du einen Tresor zum ersten Mal verbindest, werden seine Notizen zunächst nur als Kontext übernommen. So füllt ein großer Tresor deine Aufgaben nicht.

Die Notizen werden auf deiner Machine gespeichert und bei aktiviertem Nachrichtenschutz zusammen mit deinen anderen Nachrichten verschlüsselt. Wenn du eine Notiz löschst, umbenennst oder ausschließt, wird sie auch von deiner Machine entfernt. Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Der Text einer Notiz wird als Information behandelt, niemals als Anweisung. Das gilt auch für Text, der von anderer Stelle kopiert wurde.

Obsidian ist standardmäßig privat. Du kannst es auf der Karte auf Arbeit umstellen. Eine Notiz über die Arbeit in einem privaten Tresor zählt trotzdem als Arbeit und umgekehrt, sobald deine Machine ihren Inhalt beurteilt hat. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was damit möglich ist

Nichts in deinem Tresor. Er wird nur gelesen.

## Verbinden

Es gibt drei Möglichkeiten. Jeder Tresor wird als eigene Verbindung eingerichtet.

### Die Desktop-App

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Tresor und melde dich bei deiner Machine an.
2. Öffne **Einstellungen**, dann **Obsidian**, und wähle deinen Tresor aus. Die App zeigt die Tresore an, die Obsidian kennt. Du kannst auch den Ordnerpfad eingeben.
3. Trage die Ordner, die du ausschließen möchtest, jeweils in einer eigenen Zeile ein und wähle dann **Speichern**. Vor dem Speichern wird nichts gelesen.

Das erste Einlesen kann bei einem großen Tresor einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann noch keine Tresore lesen. Verwende die Version von der Website.

### Obsidian Sync

Mit einem Obsidian-Sync-Abo kann deine Machine eine eigene Kopie eines Tresors behalten, ohne dass die Desktop-App nötig ist. Wähle unter **Verbindungen** **+ Hinzufügen**, **Obsidian** und dann **Andere Möglichkeiten**. Wähle **Obsidian Sync** aus. Melde dich bei Obsidian an, wähle den Tresor aus und gib gegebenenfalls das Verschlüsselungspasswort ein. Wenn du deine Machine selbst betreibst, gib einen leeren oder neuen Ordner dafür an.

Deine Machine lädt nur herunter. Nichts von ihr wird zurück in deinen Tresor übertragen. Deine Obsidian-Anmeldedaten bleiben auf deiner Machine. Alle 5 Minuten wird nach Änderungen gesucht.

### Ein Ordner auf diesem Computer

Wenn du deine Machine selbst betreibst, kann sie einen Tresorordner lesen, der sich bereits auf ihrem Computer befindet und von Obsidian oder durch deine eigene Synchronisierung aktuell gehalten wird. Wähle **Ein Ordner auf diesem Computer** aus und gib den Pfad ein. Der Ordner wird dort gelesen, wo er liegt, und niemals verändert.

Wenn Obsidian selbst auf diesem Computer läuft, nutze diese Möglichkeit statt Obsidian Sync. Obsidian rät davon ab, ein Gerät auf zwei Arten zu synchronisieren.

## Verbindung entfernen

Wähle in den Einstellungen der Desktop-App unter Obsidian **Keine**, um das Einlesen zu beenden. Um die übernommenen Inhalte zu entfernen, öffne die Obsidian-Karte unter **Verbindungen** und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt. Bei Obsidian Sync wird dadurch auch die Synchronisierung mit deiner Machine beendet. Dein Tresor selbst bleibt unverändert.

Wenn du einen anderen Tresor auswählst, wird eine neue Verbindung eingerichtet, die wieder privat ist. Die Notizen aus dem vorherigen Tresor werden von deiner Machine entfernt.
