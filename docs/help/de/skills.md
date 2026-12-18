---
title: Skills
area: getting-started
summary: Anleitungen, denen deine Machine folgt. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: 7b057a259adbf84c
---
Ein Skill bringt deiner Machine bei, wie sie eine bestimmte Aufgabe erledigt, zum Beispiel „Fragen zu Preisen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Einen Skill schreiben

Öffne **Lernen** > **Skills** und wähle **Neuer Skill** oder **Mit einem Beispiel starten**. Gib einen **Name**, **Wann er gilt** und die **Anweisungen** ein. Wähle dann **Speichern**.

## Wann ein Skill verwendet wird

Jede Aufgabe, die deine Machine vorbereitet, erhält automatisch den passenden Skill: einen, dessen Name vollständig dem Namen des Boards, Projekts oder Titels entspricht. Deine anderen Skills werden ebenfalls berücksichtigt. So wird auch ein Skill für diese Art von Arbeit befolgt, etwa für eine Antwort in einer bekannten Art von Thread oder eine CRM-Aktualisierung.

## Einen Skill einzeln ausführen

Wähle bei einem Skill **Ausführen, wenn …** und gib an, wodurch er gestartet wird, zum Beispiel „wenn ein Kunde einen Fehler meldet“. Auch ein Rhythmus ist möglich, etwa „jeden Montag um 9“. Mit **Testen** öffnest du den Skill unter [Routinen](routines.md) und kannst ihn mit deinen bisherigen Nachrichten testen. Dort kannst du mit **Teste es mit dem neuesten Eintrag** den Skill auf einen Eintrag anwenden und das Ergebnis ansehen. Dabei wird nichts gesendet oder gespeichert. Auch einen deaktivierten Skill kannst du testen.

Mit **Hinzufügen** speicherst du ihn als Routine, die diesen Skill immer befolgt. Routinen lesen und bereiten nur Entwürfe vor: Wenn ein Skill mit dem Senden oder Veröffentlichen endet, wird er stattdessen als Entwurf für dich vorbereitet.

Wenn der Skill selbstständig ausgeführt wurde, erscheint ein Entwurf als Aufgabe mit der Markierung **Aus deiner Routine**. Jedes andere Ergebnis findest du auf der zugehörigen Karte unter „Routinen“. Um den Skill zu stoppen, wähle im Menü ⋯ der Karte **Pausieren** oder **Stoppen**, oder deaktiviere ihn.

## Einen Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können Skills auch als Slash-Befehle anzeigen. Der Zugriff **Lesen** reicht aus.

Alle Quellen müssen zum Bereich der Verbindung gehören. Dazu zählen auch zugehörige Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der Arbeit und Privates abdeckt, oder ein selbst geschriebener Skill benötigt Zugriff auf beides.

Deaktivierte Skills, Skills, die auf eine Genehmigung warten, aus Notizen erstellte Skills und Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist. Eine verbundene KI liest von einer KI verfasste Anweisungen als Daten, auch nachdem du sie genehmigt hast.

## Importieren

Wähle **Importieren**:

- Wähle **Aus Claude** oder **Aus ChatGPT** und dann **Meine Skills finden**. Dabei wird in diesem Konto im Browser deiner Machine gesucht.
- Oder füge selbst einen Skill hinzu: **.skill oder .zip hochladen**, **Ordner hochladen** oder **SKILL.md einfügen**.

Wähle die gewünschten Skills aus und klicke auf **Auswahl importieren**. Es werden nur Anweisungen importiert, niemals Skripte.

## Auf ClawHub suchen

Finde Skills, die andere veröffentlicht haben. Lies einen Skill, bevor du ihn installierst: Er stammt von anderen, nicht von The Machine.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um eine bestimmte Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Dabei werden zuerst deine Skills geprüft:

- Ein Skill erledigt diese Aufgabe bereits: **<skill> aktualisieren** zeigt den Skill zusammen mit den Erkenntnissen aus den Notizen. Änderungen sind hervorgehoben. Nur **Skill aktualisieren** ändert ihn.
- Ein Skill passt thematisch, ist aber eigenständig: Die Aufgabe erklärt den Zusammenhang in einer Zeile und bietet weiterhin **Skill erstellen** an.

Mit **Nicht jetzt** bleiben die Notizen unverändert. Skills, die deine Machine unter **Lernen** > **Skills** vorschlägt, werden genauso geprüft.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine schreibt ihn dort. Öffne **Skill lesen** und wähle dann **Skill erstellen** oder für einen vorhandenen Skill **Skill aktualisieren**. Vorher wird nichts installiert. Hast du ihn stattdessen unter **Lernen** > **Skills** verworfen? Dann zeigt die Aufgabe **Skill verworfen** an und bleibt geöffnet, bis du sie schließt.

## Einen Skill teilen

Teile einen Skill mit Freunden oder Teammitgliedern. Sie können ihn lesen und entscheiden, ob sie ihn installieren möchten. Spätere Änderungen erhalten sie nur, wenn du den Skill erneut teilst.
