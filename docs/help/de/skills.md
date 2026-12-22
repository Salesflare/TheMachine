---
title: Skills
area: getting-started
summary: Anleitungen, an die sich deine Machine hält. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Ein Skill bringt deiner Machine bei, eine bestimmte Art von Aufgabe zu erledigen, zum Beispiel „Preisfragen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Skills schreiben

Öffne unter **Lernen** den Bereich **Skills** und drück auf **Neuer Skill** oder **Mit einem Beispiel starten**. Gib einen **Name**, **Wann er gilt** und **Anweisungen** ein und drück dann auf **Speichern**.

## Wann ein Skill verwendet wird

Jede Aufgabe, die deine Machine vorbereitet, bekommt automatisch den passenden Skill, ohne dass du danach fragen musst: einen, der genauso heißt wie das Board, das Projekt oder der Titel. Deine anderen Skills werden ebenfalls berücksichtigt. So wird auch ein Skill für diese Art von Arbeit verwendet, zum Beispiel für eine Antwort in einer bestimmten Art von Unterhaltung oder eine CRM-Aktualisierung.

## Einen Skill einzeln ausführen

Wähl bei einem Skill **Ausführen, wenn …** und gib an, wodurch er gestartet wird, zum Beispiel „wenn ein Kunde einen Fehler meldet“. Auch ein Zeitplan ist möglich, etwa „jeden Montag um 9“. Über **Testen** wird der Skill unter [Routinen](routines.md) mit einer Prüfung anhand deiner bisherigen Nachrichten geöffnet. Dort kannst du mit **Teste es mit dem neuesten Eintrag** den Skill auf einen davon anwenden und das Ergebnis ansehen. Dabei wird nichts gesendet oder gespeichert. Du kannst auch einen deaktivierten Skill testen.

Mit **Hinzufügen** wird der Skill als Routine gespeichert, die sich immer an diesen Skill hält. Routinen lesen nur und bereiten Entwürfe vor. Endet ein Skill mit dem Senden oder Veröffentlichen, wird stattdessen ein Entwurf für dich erstellt.

Wenn eine Routine selbstständig ausgeführt wurde, erscheint ein Entwurf als Aufgabe mit der Markierung **Aus deiner Routine**. Jedes andere Ergebnis findest du auf der zugehörigen Karte unter Routinen. Um eine Routine zu beenden, wähl auf der Karte im Menü ⋯ **Pausieren** oder **Stoppen**, oder deaktiviere den Skill. Nach zwei fehlgeschlagenen Ausführungen wartet die Routine auf den Skill. Wenn du ihn wieder aktivierst, wird diese Wartezeit aufgehoben. Eine pausierte Routine bleibt pausiert.

## Einen Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill anhand seines Namens zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Der Zugriff **Lesen** reicht aus.

Alle Quellen müssen zum Bereich der Verbindung passen, auch verwandte Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der Arbeit und Privates umfasst, oder ein selbst geschriebener Skill benötigt Zugriff auf beides.

Deaktivierte Skills, Skills, die auf Genehmigung warten, aus Notizen erstellte Skills sowie Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn ihre Unterhaltung mit einem Projekt **Nur du** verknüpft ist. Eine verbundene KI liest von einer KI verfasste Anweisungen als Daten, auch wenn du sie genehmigt hast.

## Importieren

Drück auf **Importieren**:

- **Aus Claude** oder **Aus ChatGPT** und dann auf **Meine Skills finden**. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge selbst einen Skill hinzu: **.skill oder .zip hochladen**, **Ordner hochladen** oder **SKILL.md einfügen**.

Wähl die gewünschten Skills aus und drück auf **Auswahl importieren**. Importiert werden nur Anweisungen, keine Skripte.

## Auf ClawHub suchen

Finde Skills, die andere veröffentlichen. Lies einen Skill, bevor du ihn installierst: Er stammt von anderen, nicht von The Machine.

## Aus deinen Notizen

Wenn es in vielen deiner Notizen um dieselbe Art von Aufgabe geht, schlägt eine Aufgabe einen Skill vor. Zuerst werden deine vorhandenen Skills geprüft:

- Ein Skill erledigt diese Aufgabe bereits: **<skill> aktualisieren** zeigt den Skill mit den Erkenntnissen aus den Notizen. Änderungen sind hervorgehoben. Nur **Skill aktualisieren** ändert ihn.
- Ein Skill ist thematisch verwandt, aber eigenständig: Die Aufgabe erklärt kurz, wie, und bietet weiterhin **Skill erstellen** an.

Mit **Nicht jetzt** bleiben die Notizen unverändert. Für Skills, die deine Machine unter **Lernen** > **Skills** vorschlägt, gilt dieselbe Prüfung.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine schreibt ihn dort. Öffne **Skill lesen** und drück dann auf **Skill erstellen** oder bei einem vorhandenen Skill auf **Skill aktualisieren**. Vorher wird nichts installiert. Hast du den Skill stattdessen unter Lernen > Skills verworfen? Dann zeigt die Aufgabe **Skill verworfen** an und bleibt offen, bis du sie schließt.

## Einen Skill teilen

Teile einen Skill mit Freunden oder Teammitgliedern. Sie können ihn lesen und selbst entscheiden, ob sie ihn installieren. Spätere Änderungen erhalten sie nur, wenn du den Skill erneut teilst.
