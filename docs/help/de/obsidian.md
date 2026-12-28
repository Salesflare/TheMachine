---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen über die Desktop-App, Obsidian Sync oder einen Ordner. Ist **Von dir genehmigte Notizen bearbeiten** aktiviert, schreibt die Desktop-App Notizen erst nach deiner Zustimmung.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: d8efa199f0b3671e
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Vault: Name, Ordner und Text jeder Notiz sowie der Zeitpunkt ihrer letzten Änderung. Obsidian selbst braucht weder ein Plugin noch geöffnet zu sein.

Nicht gelesen werden:

- Der Ordner `.obsidian` mit den Einstellungen, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notiz sind.
- Notizen mit mehr als 1 MB.
- Ordner, die du ausschließt.

## Was damit passiert

Die Notizen erscheinen in der Suche, in „Fragen“ und „Talk“ und geben deiner Machine Kontext zu den darin erwähnten Personen und Projekten. Wenn deine Machine eine Aufgabe bearbeitet, liest sie nur die Notizen, die dafür relevant sind, und zwar nur im Bereich der Aufgabe. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht behandelt: Eine darin offene Aufgabe kann zu einer Aufgabe werden. Ob diese Aufgabe Arbeit oder privat ist, hängt davon ab, worum es geht.

Wenn eine Aufgabe etwas betrifft, das du vielleicht notiert hast, etwa eine Entscheidung, einen Preis oder einen Plan, durchsucht deine Machine deine Notizen einmal.

Wenn du zum ersten Mal einen Vault verbindest, werden seine Notizen zunächst nur als Kontext verwendet. So füllt sich deine Aufgabenliste nicht mit Aufgaben aus einem großen Vault.

Die Notizen werden auf deiner Machine gespeichert und zusammen mit deinen anderen Nachrichten verschlüsselt, wenn der Nachrichtenschutz aktiviert ist. Wenn du eine Notiz löschst, umbenennst oder ausschließt, wird sie auch von deiner Machine entfernt. Bei einer gehosteten Machine laufen die Notizen auf dem Weg über unsere Server in der EU.

Der Text einer Notiz wird immer als Information behandelt, niemals als Anweisung. Das gilt auch für Text, den du von woanders hineinkopiert hast.

Obsidian ist zunächst privat, bis du es auf seiner Karte auf Arbeit umstellst. Eine Notiz über die Arbeit in einem privaten Vault zählt trotzdem als Arbeit, und umgekehrt, sobald deine Machine festgestellt hat, worum es geht. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was es tun kann

In deinem Vault wird nichts geändert, bis du unter Obsidian in **Details** in **Verbindungen** die Option **Von dir genehmigte Notizen bearbeiten** aktivierst. Sie ist standardmäßig deaktiviert.

Ist die Option aktiviert, kann eine Aufgabe eine Änderung an einer ihrer eigenen Notizen enthalten, zum Beispiel das Abhaken einer Aufgabe, oder eine neue Notiz. Jede Änderung wartet auf deine Zustimmung. Du siehst die ganze neue Notiz oder bei einer Änderung jede betroffene Zeile vorher und nachher.

- Eine neue Notiz kommt in einen Ordner namens **The Machine** in deinem Vault. Eine vorhandene Notiz wird niemals überschrieben.
- Eine Änderung wird nur übernommen, wenn die Notiz noch genauso aussieht wie bei deiner Zustimmung. Wenn du sie seitdem geändert hast, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Die Änderung wird beim nächsten Einlesen von dem Programm geschrieben, das deinen Vault liest: von der Desktop-App oder von deiner Machine, wenn du einen Ordner oder Obsidian Sync verwendest. Eine Notiz wird niemals gelöscht.
- Über Obsidian Sync sendet deine Machine die Änderung an deinen Vault. Das funktioniert mit einer Obsidian-Headless-Synchronisierung, die du selbst eingerichtet und deiner Machine übergeben hast und die auch Uploads durchführt (bidirektional). Eine Synchronisierung, die deine Machine eingerichtet hat, lädt nur herunter. Deshalb gibt es dort keine Option **Von dir genehmigte Notizen bearbeiten**.

Notizen mit mehr als 40.000 Zeichen können auf diese Weise nicht geändert werden.

## Verbinden

Öffne unter **Verbindungen** den Bereich **Dokumente und Dateien** und wähle **Obsidian** aus. Dort findest du alle Möglichkeiten: **Obsidian Sync**, die **Desktop-App** und auf einer Machine, die du selbst betreibst, **Ein Ordner auf diesem Computer**. Jeder Vault ist eine eigene Verbindung.

### Die Desktop-App

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Vault und melde dich bei deiner Machine an.
2. Öffne die **Einstellungen** der App, dann **Obsidian**, und wähle deinen Vault aus. Die App zeigt die Vaults an, die Obsidian kennt. Du kannst auch den Ordnerpfad eingeben.
3. Trage alle Ordner, die du ausschließen möchtest, jeweils in eine eigene Zeile ein und wähle dann **Speichern**. Vor dem Speichern wird nichts gelesen.

Bei einem großen Vault kann das erste Einlesen einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann Vaults noch nicht lesen. Verwende stattdessen die App von der Website.

### Obsidian Sync

Mit einem Obsidian-Sync-Abo kann deine Machine eine eigene Vault-Kopie behalten, ohne dass die Desktop-App gebraucht wird. Wähle unter **Obsidian Sync** die Option **Einrichten**. Melde dich bei Obsidian an, wähle den Vault aus und gib, falls vorhanden, das Verschlüsselungspasswort ein. Wenn du eine Machine selbst betreibst, gib einen leeren oder neuen Ordner dafür an.

Deine Machine lädt nur herunter. Nichts von deiner Machine wird zurück in deinen Vault übertragen. Eine Notiz, die du in deinem Vault löschst, kann bis zum nächsten Einlesen noch auf deiner Machine zu sehen sein. Deine Obsidian-Anmeldedaten bleiben auf deiner Machine. Eine neue Verbindung wird ab dem Start deiner Machine jede Minute synchronisiert. Nach einem Fehler versucht sie es automatisch erneut. Auf der Obsidian-Karte wird angezeigt, was schiefgelaufen ist.

Synchronisierst du einen Vault auf diesem Computer bereits mit Obsidian Headless? Deine Machine füllt dann diesen Ordner und übernimmt die vorhandene Synchronisierung, auch wenn sie Uploads durchführt. Bei der Einrichtung wird angezeigt, wenn es nach deiner eigenen Synchronisierung aussieht. Du musst sie selbst anhalten und deaktivieren, damit für den Ordner immer nur eine Synchronisierung läuft.

Deine Machine prüft, ob die alte Synchronisierung angehalten wurde. Du musst außerdem alles deaktivieren, was sie erneut starten könnte.

Deine Machine übernimmt niemals einen Ordner ohne Notizen oder einen Ordner, der sich innerhalb eines anderen Synchronisierungsordners befindet oder einen solchen enthält. Wenn diese Synchronisierung Uploads durchführt, startet deine Machine sie nicht, solange Dateien fehlen, die zuvor von der alten Synchronisierung im Ordner abgelegt wurden, zum Beispiel nach einer teilweisen Wiederherstellung. Später wird die Synchronisierung angehalten, wenn viele Dateien auf einmal fehlen. Auf deiner Karte wird das angezeigt. Deine Machine richtet diesen Vault niemals noch einmal in einem anderen Ordner ein.

### Ein Ordner auf diesem Computer

Auf einer Machine, die du selbst betreibst, kann sie einen Vault-Ordner lesen, der sich bereits auf ihrem Computer befindet und von Obsidian oder deiner eigenen Synchronisierung aktuell gehalten wird. Wähle unter **Ein Ordner auf diesem Computer** die Option **Einrichten** und gib den Pfad an. Deine Machine liest den Ordner an seinem aktuellen Speicherort und ändert ihn nur, wenn **Von dir genehmigte Notizen bearbeiten** aktiviert ist.

Wenn Obsidian selbst auf diesem Computer läuft, verwende diese Möglichkeit statt Obsidian Sync. Obsidian rät davon ab, auf einem Gerät zwei Synchronisierungen zu verwenden.

## Entfernen

Wähle unter Obsidian in den **Einstellungen** der Desktop-App **Keine**, um das Einlesen zu beenden. Um die bereits übernommenen Inhalte zu entfernen, öffne die Obsidian-Karte in **Verbindungen** und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt. Bei Obsidian Sync wird dadurch auch die Synchronisierung auf deiner Machine beendet. Dein Vault selbst bleibt unverändert.

Wenn du einen anderen Vault auswählst, wird eine neue Verbindung eingerichtet, die wieder privat ist. Die Notizen aus dem vorherigen Vault werden von deiner Machine entfernt.
