---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen über die Desktop-App, Obsidian Sync oder einen Ordner. Wenn **Kann Dinge tun** aktiviert ist, schreibt die Desktop-App Notizen, nachdem du zugestimmt hast.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Vault: Name, Ordner und Text jeder Notiz sowie der Zeitpunkt der letzten Änderung. Obsidian selbst braucht dafür weder ein Plugin noch geöffnet zu sein.

Nicht gelesen werden:

- Der Einstellungsordner `.obsidian`, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notiz sind.
- Notizen mit mehr als 1 MB.
- Ordner, die du ausschließt.

## Was damit passiert

Die Notizen erscheinen in der Suche, in Ask und Talk und geben deiner Machine Kontext zu den darin erwähnten Personen und Projekten. Wenn deine Machine an einer Aufgabe arbeitet, liest sie die Notizen, die dafür relevant sind, und kann weitere Notizen suchen, aber nur im Bereich der Aufgabe. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht gelesen: Eine darin enthaltene offene Aufgabe kann zu einer Aufgabe werden. Ob diese Aufgabe Arbeit oder Persönliches betrifft, hängt davon ab, worum es darin geht.

Wenn du zum ersten Mal einen Vault verbindest, werden seine Notizen zunächst nur als Kontext übernommen. So füllt ein großer Vault nicht deine Aufgabenliste.

Die Notizen werden auf deiner Machine gespeichert und zusammen mit deinen anderen Nachrichten verschlüsselt, wenn der Nachrichtenschutz aktiviert ist. Löschst oder benennst du eine Notiz um oder schließt sie aus, wird sie auch von deiner Machine entfernt. Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Der Text einer Notiz wird als Information behandelt, niemals als Anweisung. Das gilt auch, wenn er Text enthält, der von anderswo kopiert wurde.

Obsidian ist zunächst Persönlich, bis du es auf der zugehörigen Karte auf Arbeit umstellst. Eine Notiz über die Arbeit in einem persönlichen Vault zählt trotzdem als Arbeit und umgekehrt, sobald deine Machine beurteilt hat, worum es darin geht. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was damit möglich ist

In deinem Vault passiert nichts, bis du unter Obsidian in **Details** bei **Verbindungen** die Option **Kann Dinge tun** aktivierst. Sie ist anfangs ausgeschaltet.

Ist die Option aktiviert, kann eine Aufgabe eine Änderung an einer ihrer eigenen Notizen enthalten, zum Beispiel das Abhaken einer Aufgabe, oder eine neue Notiz. Jede Änderung wartet auf deine Zustimmung. Du siehst die vollständige neue Notiz oder bei jeder geänderten Zeile den Text davor und danach.

- Eine neue Notiz wird in einem Ordner namens **The Machine** in deinem Vault gespeichert. Eine vorhandene Notiz wird niemals überschrieben.
- Eine Änderung wird nur übernommen, wenn die Notiz noch genauso aussieht wie zum Zeitpunkt deiner Zustimmung. Hast du sie inzwischen geändert, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Geschrieben wird von dem, womit du deinen Vault liest, sobald es das nächste Mal nach Änderungen sucht: der Desktop-App oder deiner Machine bei einem Ordner oder Obsidian Sync. Eine Notiz wird niemals gelöscht.
- Bei Obsidian Sync sendet deine Machine die Änderung an deinen Vault. Das funktioniert mit einer Obsidian-Headless-Synchronisierung, die du selbst eingerichtet und deiner Machine übergeben hast, sofern sie auch zum Hochladen eingerichtet ist (bidirektional). Eine Synchronisierung, die deine Machine eingerichtet hat, lädt nur herunter. Daher gibt es dort keine Option **Kann Dinge tun**.

Eine Notiz mit mehr als 40.000 Zeichen kann auf diese Weise nicht geändert werden.

## Obsidian verbinden

Wähle unter **Verbindungen** **+ Hinzufügen** und dann **Obsidian** aus. Auf der Seite werden alle Verbindungsmöglichkeiten angezeigt: **Obsidian Sync**, die **Desktop-App** und auf einer selbst betriebenen Machine **Ein Ordner auf diesem Computer**. Jeder Vault ist eine eigene Verbindung.

### Die Desktop-App

1. Installiere [die Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Vault und melde dich bei deiner Machine an.
2. Öffne **Einstellungen**, dann **Obsidian**, und wähle deinen Vault aus. Die Liste zeigt die Obsidian bekannten Vaults. Alternativ kannst du den Pfad zum Ordner eingeben.
3. Trage die Ordner, die du für dich behalten möchtest, jeweils in eine eigene Zeile ein und wähle dann **Speichern**. Vor dem Speichern wird nichts gelesen.

Bei einem großen Vault kann das erste Einlesen einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann einen Vault noch nicht lesen. Verwende stattdessen die Version von der Website.

### Obsidian Sync

Mit einem Obsidian-Sync-Abo kann deine Machine eine eigene Kopie eines Vaults behalten, ohne die Desktop-App. Wähle unter **Obsidian Sync** die Option **Einrichten**. Melde dich bei Obsidian an, wähle den Vault aus und gib sein Verschlüsselungspasswort ein, falls vorhanden. Auf einer selbst betriebenen Machine gib einen leeren oder neuen Ordner dafür an.

Deine Machine lädt nur herunter. Nichts von dem, was sie enthält, wird zurück in deinen Vault übertragen. Deine Obsidian-Anmeldedaten bleiben auf deiner Machine. Alle 5 Minuten wird nach Änderungen gesucht.

### Ein Ordner auf diesem Computer

Auf einer selbst betriebenen Machine kann ein Vault-Ordner gelesen werden, der sich bereits auf ihrem Computer befindet und von Obsidian oder deiner eigenen Synchronisierung aktuell gehalten wird. Wähle unter **Ein Ordner auf diesem Computer** die Option **Einrichten** und gib den Pfad an. Der Ordner wird an seinem Speicherort gelesen und nur geändert, wenn **Kann Dinge tun** aktiviert ist.

Wenn Obsidian selbst auf diesem Computer läuft, verwende diese Methode statt Obsidian Sync. Obsidian rät davon ab, zwei Synchronisierungen auf einem Gerät zu verwenden.

## Verbindung entfernen

Wähle in den Einstellungen der Desktop-App unter Obsidian **Keine**, um das Lesen zu beenden. Um die übernommenen Inhalte zu entfernen, öffne die Obsidian-Karte unter **Verbindungen** und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt. Bei Obsidian Sync wird dadurch auch die Synchronisierung auf deiner Machine beendet. Dein Vault selbst bleibt unverändert.

Wenn du einen anderen Vault auswählst, wird eine neue Verbindung eingerichtet, die wieder auf Persönlich eingestellt ist. Die Notizen aus dem vorherigen Vault werden von deiner Machine entfernt.
