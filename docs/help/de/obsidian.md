---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen über die Desktop-App, Obsidian Sync oder einen Ordner. Wenn **Kann Dinge tun** aktiviert ist, schreibt die Desktop-App nach deiner Bestätigung Notizen.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Vault: Name, Ordner und Text jeder Notiz sowie der Zeitpunkt ihrer letzten Änderung. Obsidian selbst braucht weder ein Plugin noch geöffnet zu sein.

Nicht gelesen werden:

- Der Ordner `.obsidian` mit den Einstellungen, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notizen sind.
- Notizen mit mehr als 1 MB.
- Ordner, die du ausschließt.

## Was damit geschieht

Die Notizen stehen in der Suche, in Ask und Talk zur Verfügung und geben deiner Machine Kontext zu den Personen und Projekten darin. Wenn deine Machine eine Aufgabe bearbeitet, liest sie die dazu passenden Notizen und kann weitere Notizen suchen, aber nur im Bereich der Aufgabe. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht behandelt: Eine darin offene Aufgabe kann zu einer Aufgabe werden. Ob diese Aufgabe beruflich oder privat ist, richtet sich nach ihrem Inhalt.

Wenn du einen Vault zum ersten Mal verbindest, werden seine Notizen zunächst nur als Kontext übernommen. So füllt ein großer Vault nicht deine Aufgaben.

Die Notizen bleiben auf deiner Machine und werden zusammen mit deinen anderen Nachrichten verschlüsselt, wenn der Nachrichtenschutz aktiviert ist. Eine Notiz, die du löschst, umbenennst oder ausschließt, wird auch von deiner Machine entfernt. Bei einer gehosteten Machine laufen sie auf dem Weg über unsere Server in der EU.

Der Text einer Notiz wird als Information behandelt, niemals als Anweisung. Das gilt auch für Text, den du von anderswo hineinkopiert hast.

Obsidian ist zunächst privat, bis du es auf seiner Karte auf „Arbeit“ umstellst. Eine Notiz über die Arbeit in einem privaten Vault zählt trotzdem als beruflich und umgekehrt, sobald deine Machine den Inhalt beurteilt hat. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was damit möglich ist

In deinem Vault wird nichts geändert, bis du unter „**Obsidian**“ in „**Verbindungen**“ die Option „**Kann Dinge tun**“ unter „**Details**“ aktivierst. Sie ist anfangs deaktiviert.

Ist die Option aktiviert, kann eine Aufgabe eine Änderung an einer ihrer Notizen enthalten, etwa das Abhaken einer Aufgabe, oder eine neue Notiz. Jede Änderung wartet auf deine Bestätigung. Du siehst die ganze neue Notiz oder jede geänderte Zeile im Vorher-nachher-Vergleich.

- Eine neue Notiz wird in einem Ordner namens „**The Machine**“ in deinem Vault abgelegt, ohne eine vorhandene Notiz zu überschreiben.
- Eine Änderung wird nur übernommen, wenn die Notiz noch so ist wie bei deiner Bestätigung. Falls du sie inzwischen geändert hast, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Die Änderung wird von der Stelle geschrieben, die deinen Vault ausliest, sobald sie das nächste Mal nachsieht: von der Desktop-App oder von deiner Machine bei einem Ordner oder Obsidian Sync. Eine Notiz wird niemals gelöscht.
- Bei Obsidian Sync sendet deine Machine die Änderung an deinen Vault. Das funktioniert mit einer Obsidian-Headless-Synchronisierung, die du selbst eingerichtet hast und die deine Machine übernommen hat, sofern sie auch Uploads erlaubt (bidirektional). Eine von deiner Machine eingerichtete Synchronisierung lädt nur herunter und bietet daher keine Option „**Kann Dinge tun**“.

Eine Notiz mit mehr als 40.000 Zeichen lässt sich so nicht ändern.

## Verbindung herstellen

Es gibt drei Möglichkeiten. Jeder Vault ist eine eigene Verbindung.

### Die Desktop-App

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Vault und melde dich bei deiner Machine an.
2. Öffne dort „**Einstellungen**“, dann „**Obsidian**“, und wähle deinen Vault aus. Die App listet die Obsidian bekannten Vaults auf. Du kannst auch den Ordnerpfad eingeben.
3. Trage die Ordner, die du ausschließen möchtest, jeweils in einer eigenen Zeile ein und wähle dann „**Speichern**“. Vor dem Speichern wird nichts gelesen.

Das erste Auslesen kann bei einem großen Vault einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann einen Vault noch nicht auslesen. Verwende stattdessen die Version von der Website.

### Obsidian Sync

Mit einem Obsidian-Sync-Abonnement kann deine Machine eine eigene Vault-Kopie behalten, ganz ohne Desktop-App. Wähle in „**Verbindungen**“ „**+ Hinzufügen**“, „**Obsidian**“, dann „**Andere Möglichkeiten**“ und anschließend „**Obsidian Sync**“. Melde dich bei Obsidian an, wähle den Vault aus und gib das Verschlüsselungspasswort ein, falls es eines gibt. Auf einer selbst betriebenen Machine wählst du dafür einen leeren oder neuen Ordner aus.

Deine Machine lädt nur herunter. Nichts davon wird zurück in deinen Vault übertragen. Deine Obsidian-Anmeldedaten bleiben auf deiner Machine. Sie sucht alle 5 Minuten nach Änderungen.

### Ein Ordner auf diesem Computer

Auf einer selbst betriebenen Machine kann ein Vault-Ordner ausgelesen werden, der sich bereits auf dem Computer befindet und von Obsidian oder deiner eigenen Synchronisierung aktuell gehalten wird. Wähle „**Ein Ordner auf diesem Computer**“ und gib den Pfad an. Der Ordner wird dort ausgelesen, wo er liegt, und niemals geändert.

Wenn Obsidian selbst auf diesem Computer läuft, verwende diese Methode statt Obsidian Sync. Obsidian rät davon ab, zwei Synchronisierungen auf einem Gerät zu verwenden.

## Verbindung entfernen

Wähle unter „**Obsidian**“ in den „**Einstellungen**“ der Desktop-App „**Keine**“, um das Auslesen zu beenden. Um die übernommenen Inhalte zu entfernen, öffne die Obsidian-Karte unter „**Verbindungen**“ und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt. Bei Obsidian Sync wird dadurch auch die Synchronisierung auf deiner Machine beendet. Dein Vault bleibt unverändert.

Wenn du einen anderen Vault auswählst, wird eine neue Verbindung eingerichtet, wieder als privat. Die Notizen aus dem vorherigen Vault werden von deiner Machine entfernt.
