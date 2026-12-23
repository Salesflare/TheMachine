---
title: Skills
area: getting-started
summary: Anleitungen, an die sich deine Machine hält. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Ein Skill bringt deiner Machine bei, eine bestimmte Art von Aufgabe zu erledigen, zum Beispiel „Fragen zu Preisen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine darf.

## Skill erstellen

Tippe unter **Lernen** > **Skills** auf **Neuer Skill** oder **Mit einem Beispiel starten**. Gib einen **Name**, **Wann er gilt** und **Anweisungen** ein und tippe auf **Speichern**.

## Wann ein Skill verwendet wird

Jede Aufgabe, die deine Machine vorbereitet, erhält automatisch den passenden Skill. Dazu gehört auch ein Skill, dessen Name vollständig mit dem Board, Projekt oder Titel der Aufgabe übereinstimmt. Deine anderen Skills werden ebenfalls berücksichtigt. So wird auch ein Skill für diese Art von Arbeit verwendet, etwa für eine Antwort in einer bekannten Art von Chat oder eine Aktualisierung im CRM.

## Skill einzeln ausführen

Wähle bei einem Skill **Ausführen, wenn …** und gib an, wodurch er ausgelöst wird, zum Beispiel „ein Kunde meldet einen Fehler“. Auch ein Zeitplan ist möglich, etwa „jeden Montag um 9 Uhr“. **Testen** öffnet den Skill unter [Routinen](routines.md) und testet ihn mit deinen früheren Nachrichten. Dort kannst du mit **Teste es mit dem neuesten Eintrag** den Skill auf einen davon anwenden und dir das Ergebnis ansehen. Dabei wird nichts gesendet oder gespeichert. Du kannst auch einen deaktivierten Skill testen.

Mit **Hinzufügen** speicherst du ihn als Routine, die diesen Skill immer verwendet. Routinen lesen Inhalte nur und erstellen Entwürfe. Wenn ein Skill mit dem Senden oder Veröffentlichen endet, erstellt die Routine stattdessen einen Entwurf für dich.

Wenn eine Routine selbstständig läuft, erscheint ein Entwurf als Aufgabe mit der Markierung **Aus deiner Routine**. Alle anderen Ergebnisse findest du auf der jeweiligen Karte unter Routinen. Um eine Routine zu beenden, wähle im Menü ⋯ auf der Karte **Pausieren** oder **Stoppen**, oder deaktiviere den Skill. Nach zwei fehlgeschlagenen Ausführungen wartet die Routine auf den Skill. Wenn du ihn wieder aktivierst, endet das Warten. Eine pausierte Routine bleibt pausiert.

## Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill beim Namen zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Der Zugriff **Lesen** genügt.

Jede Quelle muss zum Berechtigungsbereich der Verbindung passen. Dazu gehören auch verwandte Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der Arbeit und Privates umfasst, oder ein selbst erstellter Skill benötigt Zugriff auf beides.

Deine Machine behält deaktivierte Skills, Skills, die auf eine Freigabe warten, aus Notizen erstellte Skills sowie Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen. Eine Antwort ist privat, wenn ihr Chat mit einem **Nur du**-Projekt verknüpft ist. Eine verbundene KI liest von einer KI verfasste Anweisungen als Daten, auch nachdem du sie freigegeben hast.

## Importieren

Tippe auf **Importieren**:

- Wähle **Aus Claude** oder **Aus ChatGPT** und tippe dann auf **Meine Skills finden**. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge selbst einen Skill hinzu: **.skill oder .zip hochladen**, **Ordner hochladen** oder **SKILL.md einfügen**.

Wähle die gewünschten Skills aus und tippe auf **Auswahl importieren**. Importiert werden nur Anweisungen, keine Skripte.

## Auf ClawHub suchen

Finde Skills, die andere veröffentlicht haben. Lies einen Skill, bevor du ihn installierst. Er stammt von anderen, nicht von The Machine.

## Wenn ein Skill auf dein OK wartet

Ein Hinweis oben in **Aufgaben** nennt den Grund: Deine Machine hat einen Skill erstellt, jemand hat einen geteilt oder einer deiner Skills wurde aktualisiert. Wenn mehrere Skills warten, steht dort die Anzahl und der erste Skill wird genannt.

Mit **Lesen** öffnest du den Skill direkt. Dort erfährst du, wofür er gedacht ist, woher er stammt und welche Anweisungen er enthält. Mit **Prüfen** siehst du, was sich bei einer Aktualisierung geändert hat. Aktiviere ihn mit **Freigeben**, **Installieren** oder **Skill aktualisieren**. Mit **Verwerfen** oder **Ablehnen** lehnst du ihn ab. Danach verschwindet der Hinweis. Bis du dich entscheidest, ändert sich nichts. Dieselben Skills warten oben unter **Lernen** > **Skills**.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um dieselbe Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Zuerst werden deine Skills geprüft:

- Ein Skill erledigt diese Aufgabe bereits: **<skill> aktualisieren** zeigt den Skill zusammen mit den Erkenntnissen aus den Notizen. Änderungen sind hervorgehoben. Nur **Skill aktualisieren** ändert ihn.
- Ein Skill ist verwandt, aber eigenständig: Die Aufgabe erklärt den Zusammenhang in einer Zeile und bietet weiterhin **Skill erstellen** an.

Mit **Nicht jetzt** bleiben die Notizen unverändert. Skills, die deine Machine unter Lernen > Skills vorschlägt, werden genauso geprüft.

## Aus einer Aufgabe

Bitte deine Machine in einer Aufgabe um einen Skill, und sie erstellt ihn direkt dort. Öffne **Skill lesen** und tippe dann auf **Skill erstellen** oder bei einem vorhandenen Skill auf **Skill aktualisieren**. Vorher wird nichts installiert. Hast du ihn stattdessen unter Lernen > Skills verworfen? Dann steht in der Aufgabe **Skill verworfen**. Die Aufgabe bleibt geöffnet, bis du sie schließt.

## Skill teilen

Teile einen Skill mit einem Freund oder Teammitglied. Die Person kann ihn lesen und entscheiden, ob sie ihn installieren möchte. Spätere Änderungen erhält sie nur, wenn du den Skill erneut teilst.
