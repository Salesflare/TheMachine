---
title: Skills
area: settings
summary: Anleitungen, denen deine Machine folgt. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 4c609a7b052d0a1f
---
Ein Skill bringt deiner Machine bei, eine bestimmte Art von Aufgabe zu erledigen, zum Beispiel „Preisfragen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Skill erstellen

Wähle unter **Einstellungen** > **Skills** die Option **Neuer Skill** oder **Mit einem Beispiel starten**. Gib einen **Name**, **Wann er gilt** und die **Anweisungen** ein und wähle dann **Speichern**.

## Wann ein Skill zum Einsatz kommt

Jede Aufgabe, die deine Machine vorbereitet, erhält automatisch den passenden Skill, ohne dass du darum bitten musst. Das gilt für einen Skill, dessen Name genau dem Board, Projekt oder Titel der Aufgabe entspricht. Deine anderen Skills werden ebenfalls aufgeführt. So wird auch ein Skill für diese Art von Arbeit befolgt, zum Beispiel für eine Antwort in einer bestimmten Art von Unterhaltung oder eine CRM-Aktualisierung.

## Skill einzeln ausführen

Wähle bei einem Skill **Ausführen, wenn …** und beschreibe, wodurch er ausgelöst wird, zum Beispiel „wenn ein Kunde einen Fehler meldet“. Auch ein Zeitplan ist möglich, etwa „jeden Montag um 9 Uhr“. Mit **Testen** wird der Skill unter [Routinen](routines.md) mit deinen bisherigen Nachrichten getestet. Dort führt **Teste es mit dem neuesten Eintrag** den Skill auf einen davon aus und zeigt dir das Ergebnis. Dabei wird nichts gesendet oder gespeichert. Du kannst auch einen ausgeschalteten Skill testen.

Mit **Hinzufügen** wird der Skill als Routine gespeichert, die ihm immer folgt. Routinen lesen nur und bereiten Entwürfe vor. Endet ein Skill mit dem Senden oder Veröffentlichen, wird für dich nur ein Entwurf erstellt.

Wird der Skill automatisch ausgeführt, erscheint ein Entwurf als Aufgabe mit der Markierung **Aus deiner Routine**. Jedes andere Ergebnis findest du auf der zugehörigen Karte unter „Routinen“. Um die Routine zu beenden, wähle im ⋯-Menü der Karte **Pausieren** oder **Stoppen**, oder schalte den Skill aus.

## Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill nach Namen zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Der Zugriff **Lesen** reicht aus.

Alle Quellen müssen zum Bereich der Verbindung passen, auch zugehörige Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der Arbeit und Privatleben umfasst, oder ein Skill, den du direkt unter „Einstellungen“ erstellt hast, braucht Zugriff auf beides.

Ausgeschaltete Skills, Skills, die auf eine Genehmigung warten, aus Notizen erstellte Skills und Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn der zugehörige Unterhaltungsthread mit einem Projekt **Nur du** verknüpft ist. Eine verbundene KI behandelt von einer KI geschriebene Anweisungen als Daten, auch nachdem du sie genehmigt hast.

## Importieren

Wähle **Importieren**:

- **Aus Claude** oder **Aus ChatGPT** und dann **Meine Skills finden**. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge selbst einen Skill hinzu: **.skill oder .zip hochladen**, **Ordner hochladen** oder **SKILL.md einfügen**.

Wähle die gewünschten Skills aus und wähle **Auswahl importieren**. Importiert werden nur Anweisungen, keine Skripte.

## ClawHub durchsuchen

Finde Skills, die andere veröffentlicht haben. Lies einen Skill, bevor du ihn installierst: Er stammt von anderen, nicht von The Machine.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um eine bestimmte Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Dabei werden zuerst deine Skills geprüft:

- Erledigt ein Skill diese Aufgabe bereits, zeigt **<skill> aktualisieren** den Skill zusammen mit dem, was deine Notizen vermitteln. Änderungen sind hervorgehoben. Nur **Skill aktualisieren** ändert den Skill.
- Passt ein Skill thematisch dazu, ist aber eigenständig, erklärt die Aufgabe den Zusammenhang in einer Zeile und bietet weiterhin **Skill erstellen** an.

Mit **Nicht jetzt** bleiben die Notizen unverändert. Für Skills, die deine Machine unter „Einstellungen“ > „Skills“ vorschlägt, gilt dieselbe Prüfung.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine erstellt ihn dort. Öffne **Skill lesen** und wähle dann **Skill erstellen** oder **Skill aktualisieren**, wenn du bereits einen hast. Vorher wird nichts installiert. Hast du den Skill stattdessen unter „Einstellungen“ > „Skills“ verworfen? Dann zeigt die Aufgabe **Skill verworfen** an und bleibt offen, bis du sie schließt.

## Skill teilen

Teile einen Skill mit einem Freund oder Teammitglied. Die Person kann ihn lesen und entscheiden, ob sie ihn installieren möchte. Spätere Änderungen werden nur geteilt, wenn du den Skill erneut teilst.
