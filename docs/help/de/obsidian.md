---
title: Obsidian
area: connections
summary: Deine Obsidian-Notizen über die Desktop-App, Obsidian Sync oder einen Ordner. Wenn **Von dir genehmigte Notizen bearbeiten** aktiviert ist, schreibt die Desktop-App Notizen erst nach deiner Zustimmung.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## Was gelesen wird

Die Markdown-Notizen in einem Obsidian-Tresor: der Name, der Ordner und der Text jeder Notiz sowie der Zeitpunkt ihrer letzten Änderung. Obsidian selbst braucht dafür weder ein Plugin noch geöffnet zu sein.

Nicht gelesen werden:

- Der Einstellungsordner `.obsidian`, der Papierkorb und alle anderen versteckten Ordner.
- Anhänge: Bilder, PDFs und alle Dateien, die keine `.md`-Notiz sind.
- Notizen mit mehr als 1 MB.
- Ordner, die du ausschließt.

## Was mit den Notizen geschieht

Die Notizen fließen in die Suche, in Fragen und Chatten ein und geben deiner Machine Kontext zu den darin erwähnten Personen und Projekten. Wenn deine Machine eine Aufgabe bearbeitet, liest sie die dazu passenden Notizen und kann weitere suchen, aber nur im Bereich der Aufgabe. Eine Notiz, die du in den letzten 2 Tagen geändert hast, wird wie eine neue Nachricht gelesen: Eine offene Aufgabe darin kann zu einer Aufgabe werden. Ob diese Aufgabe Arbeit oder Persönliches betrifft, hängt von ihrem Inhalt ab.

Wenn du zum ersten Mal einen Tresor verbindest, dienen seine Notizen zunächst nur als Kontext. So füllt ein großer Tresor nicht deine Aufgaben.

Die Notizen werden auf deiner Machine gespeichert und zusammen mit deinen anderen Nachrichten verschlüsselt, wenn der Nachrichtenschutz aktiviert ist. Eine Notiz, die du löschst, umbenennst oder ausschließt, wird auch von deiner Machine entfernt. Auf einer gehosteten Machine laufen sie dabei über unsere Server in der EU.

Der Text einer Notiz wird als Information behandelt, niemals als Anweisung. Das gilt auch für Text, der von woanders kopiert wurde.

Obsidian ist zunächst Persönlich, bis du es auf der Karte auf Arbeit umstellst. Eine Notiz über die Arbeit in einem persönlichen Tresor zählt trotzdem als Arbeit, und umgekehrt, sobald deine Machine ihren Inhalt beurteilt hat. Eine verbundene KI mit Zugriff auf diesen Bereich kann deine Notizen durchsuchen und lesen.

## Was damit möglich ist

In deinem Tresor passiert nichts, bevor du unter Obsidian in **Verbindungen** bei **Details** die Option **Von dir genehmigte Notizen bearbeiten** aktivierst. Sie ist zunächst ausgeschaltet.

Wenn die Option aktiviert ist, kann eine Aufgabe eine Änderung an einer ihrer eigenen Notizen enthalten, zum Beispiel das Abhaken einer Aufgabe, oder eine neue Notiz. Jede Änderung wartet auf deine Zustimmung. Du siehst die ganze neue Notiz oder jede geänderte Zeile vorher und nachher.

- Eine neue Notiz wird in einem Ordner namens **The Machine** in deinem Tresor abgelegt. Eine vorhandene Notiz wird niemals überschrieben.
- Eine Änderung wird nur übernommen, wenn die Notiz noch genauso aussieht wie bei deiner Zustimmung. Wenn du sie seitdem geändert hast, wird nichts geschrieben und die Aufgabe weist dich darauf hin.
- Geschrieben wird von der Anwendung, die deinen Tresor liest, sobald sie ihn das nächste Mal prüft: von der Desktop-App oder deiner Machine bei einem Ordner oder Obsidian Sync. Eine Notiz wird niemals gelöscht.
- Bei Obsidian Sync sendet deine Machine die Änderung an deinen Tresor. Das funktioniert mit einer Obsidian-Headless-Synchronisierung, die du selbst eingerichtet hast und die deine Machine übernommen hat, wenn auch der Upload aktiviert ist (bidirektional). Eine Synchronisierung, die deine Machine einrichtet, lädt nur herunter. Dafür gibt es also keine Option **Von dir genehmigte Notizen bearbeiten**.

Notizen mit mehr als 40,000 Zeichen können auf diese Weise nicht geändert werden.

## Verbinden

Wähle unter **Verbindungen** **+ Hinzufügen** und dann **Obsidian** aus. Die Seite zeigt alle Möglichkeiten: **Obsidian Sync**, die **Desktop-App** und auf einer Machine, die du selbst betreibst, **Ein Ordner auf diesem Computer**. Jeder Tresor ist eine eigene Verbindung.

### Die Desktop-App

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf dem Computer mit deinem Tresor und melde dich bei deiner Machine an.
2. Öffne die **Einstellungen**, dann **Obsidian**, und wähle deinen Tresor aus. Die App zeigt die Tresore an, die Obsidian kennt. Du kannst auch den Pfad zum Ordner eingeben.
3. Gib die Ordner, die du ausschließen möchtest, jeweils in einer eigenen Zeile ein und wähle **Speichern**. Vor dem Speichern wird nichts gelesen.

Das erste Einlesen kann bei einem großen Tresor einige Minuten dauern. Danach sucht die App alle 5 Minuten nach Änderungen, solange sie läuft.

Die Desktop-App aus dem Mac App Store kann noch keine Tresore lesen. Verwende stattdessen die Version von der Website.

### Obsidian Sync

Mit einem Obsidian-Sync-Abo kann deine Machine eine eigene Kopie eines Tresors behalten, ohne die Desktop-App. Wähle unter **Obsidian Sync** die Option **Einrichten**. Melde dich bei Obsidian an, wähle den Tresor und gib sein Verschlüsselungspasswort ein, falls er eines hat. Auf einer Machine, die du selbst betreibst, gib einen leeren oder neuen Ordner dafür an.

Deine Machine lädt nur herunter: Nichts, was sie hinzufügt, wird an deinen Tresor zurückgesendet. Eine Notiz, die du in deinem Tresor löschst, kann bis zum nächsten Einlesen weiterhin auf deiner Machine angezeigt werden. Deine Obsidian-Anmeldedaten bleiben auf deiner Machine. Eine neue Verbindung wird jede Minute synchronisiert, sobald deine Machine startet, und versucht es nach einem Fehler automatisch erneut. Was schiefgelaufen ist, wird auf der Obsidian-Karte angezeigt.

Synchronisierst du bereits einen Tresor mit Obsidian Headless auf diesem Computer? Deine Machine füllt diesen Ordner und übernimmt die bestehende Synchronisierung, auch wenn sie Dateien hochlädt. Beim Einrichten wird angezeigt, was wie deine eigene Synchronisierung aussieht. Du musst sie selbst beenden und ausschalten, damit immer nur eine Synchronisierung für den Ordner läuft.

Deine Machine prüft, ob die alte Synchronisierung beendet ist. Du musst aber auch alles ausschalten, was sie erneut starten könnte.

Sie übernimmt niemals einen Ordner ohne Notizen oder einen Ordner, der sich in einem anderen Synchronisierungsordner befindet oder selbst einen enthält. Wenn diese Synchronisierung Dateien hochlädt, startet deine Machine sie nicht, solange Dateien fehlen, die zuvor von der alten Synchronisierung im Ordner waren, zum Beispiel nach einer teilweisen Wiederherstellung. Später stoppt sie, wenn viele Dateien auf einmal fehlen. Deine Karte weist dich darauf hin. Sie richtet diesen Tresor niemals erneut in einem anderen Ordner ein.

### Ein Ordner auf diesem Computer

Auf einer Machine, die du selbst betreibst, kann sie einen Tresorordner lesen, der sich bereits auf dem Computer befindet und von Obsidian oder deiner eigenen Synchronisierung aktuell gehalten wird. Wähle unter **Ein Ordner auf diesem Computer** die Option **Einrichten** und gib den Pfad an. Der Ordner wird an seinem Speicherort gelesen und nur geändert, wenn **Von dir genehmigte Notizen bearbeiten** aktiviert ist.

Wenn Obsidian selbst auf diesem Computer läuft, verwende diese Möglichkeit statt Obsidian Sync. Obsidian rät davon ab, zwei Synchronisierungen auf einem Gerät zu verwenden.

## Verbindung entfernen

Wähle unter Obsidian in den Einstellungen der Desktop-App **Keine**, um das Lesen zu beenden. Um die eingelesenen Inhalte zu entfernen, öffne die Obsidian-Karte unter **Verbindungen** und trenne die Verbindung. Die Notizen und ihre früheren Versionen werden von deiner Machine entfernt. Bei Obsidian Sync wird dadurch auch die Synchronisierung auf deiner Machine beendet. Dein Tresor bleibt unverändert.

Wenn du einen anderen Tresor auswählst, wird eine neue Verbindung eingerichtet, die wieder als Persönlich gilt. Die Notizen aus dem vorherigen Tresor werden von deiner Machine entfernt.
