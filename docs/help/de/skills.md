---
title: Skills
area: getting-started
summary: Anleitungen, an die sich deine Machine hält. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Ein Skill bringt deiner Machine bei, eine bestimmte Aufgabe zu erledigen, zum Beispiel „Fragen zu Preisen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Selbst schreiben

Tippe unter „**Lernen**“ > „**Skills**“ auf „**Neuer Skill**“ oder „**Mit einem Beispiel starten**“. Gib einen „**Name**“, „**Wann er gilt**“ und „**Anweisungen**“ ein und tippe dann auf „**Speichern**“.

## Wann ein Skill verwendet wird

Für jede Aufgabe, die deine Machine vorbereitet, wählt sie automatisch den passenden Skill aus, ohne dass du darum bitten musst: einen, der vollständig so heißt wie das zugehörige Board, Projekt oder der Titel. Deine anderen Skills werden ebenfalls berücksichtigt. Ein Skill für diese Art von Arbeit, etwa eine Antwort in einer bestimmten Art von Unterhaltung oder eine CRM-Aktualisierung, wird also auch befolgt.

## Einen Skill einzeln ausführen

Wähle bei einem Skill „**Ausführen, wenn …**“ und gib an, wodurch er ausgelöst wird, zum Beispiel „wenn ein Kunde einen Fehler meldet“. Auch ein regelmäßiger Zeitpunkt ist möglich, zum Beispiel „jeden Montag um 9 Uhr“. „**Testen**“ öffnet den Skill unter [Routinen](routines.md) und testet ihn mit deinen bisherigen Nachrichten. Dort kannst du mit „**Teste es mit dem neuesten Eintrag**“ den Skill auf einen davon anwenden und das Ergebnis ansehen. Dabei wird nichts gesendet oder gespeichert. Du kannst auch einen deaktivierten Skill testen.

Mit „**Hinzufügen**“ wird der Skill als Routine gespeichert, die sich immer an diesen Skill hält. Routinen lesen nur und erstellen Entwürfe. Wenn ein Skill mit dem Senden oder Veröffentlichen endet, erstellt die Routine stattdessen einen Entwurf für dich.

Wenn eine Routine selbstständig ausgeführt wurde, erhältst du einen Entwurf als Aufgabe mit der Markierung „**Aus deiner Routine**“. Jedes andere Ergebnis findest du auf der zugehörigen Karte unter „**Routinen**“. Um eine Routine zu stoppen, wähle im Menü ⋯ auf der Karte „**Pausieren**“ oder „**Stoppen**“ oder deaktiviere den Skill. Nach zwei fehlgeschlagenen Ausführungen wartet die Routine, bis der Skill wieder verfügbar ist. Wenn du ihn wieder aktivierst, wird die Wartezeit aufgehoben. Eine Routine, die du pausiert hast, bleibt pausiert.

## Einen Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können Skills auch als Slash-Befehle anzeigen. Der Zugriff „**Lesen**“ reicht aus.

Alle Quellen müssen in den Zugriffsbereich der Verbindung fallen. Das gilt auch für zugehörige Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der sich auf Arbeit und Privates erstreckt, oder ein selbst geschriebener Skill benötigt Zugriff auf beides.

Deaktivierte Skills, Skills, die auf eine Freigabe warten, aus Notizen erstellte Skills sowie Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn die Unterhaltung zu einem Projekt mit der Einstellung „**Nur du**“ gehört. Eine verbundene KI liest von einer KI verfasste Anweisungen als Daten, auch nachdem du sie freigegeben hast.

## Importieren

Tippe auf „**Importieren**“:

- Tippe auf „**Aus Claude**“ oder „**Aus ChatGPT**“ und dann auf „**Meine Skills finden**“. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge selbst einen Skill hinzu: „**.skill oder .zip hochladen**“, „**Ordner hochladen**“ oder „**SKILL.md einfügen**“.

Wähle die gewünschten Skills aus und tippe auf „**Auswahl importieren**“. Importiert werden nur die Anweisungen, keine Skripte.

## ClawHub durchsuchen

Finde Skills, die andere veröffentlichen. Lies einen Skill, bevor du ihn installierst: Er stammt von anderen, nicht von The Machine. Ohne OpenClaw werden nur die Anweisungen eines Skills übernommen, keine Skripte. Er wird deinen eigenen Skills hinzugefügt und lässt sich dort bearbeiten.

## Wenn ein Skill auf deine Freigabe wartet

Ein Hinweis oben in „**Aufgaben**“ nennt den Grund: Deine Machine hat einen Skill geschrieben, jemand hat einen Skill geteilt oder ein Skill von dir wurde aktualisiert. Wenn mehrere Skills warten, steht dort, wie viele es sind, und der erste wird genannt.

„**Lesen**“ öffnet den Skill direkt dort. Du siehst, wofür er gedacht ist, woher er stammt und welche Anweisungen er enthält. Mit „**Prüfen**“ kannst du sehen, was sich bei einem Update geändert hat. Aktiviere den Skill mit „**Freigeben**“, „**Installieren**“ oder „**Skill aktualisieren**“. Mit „**Verwerfen**“ oder „**Ablehnen**“ lehnst du ihn ab. Danach verschwindet der Hinweis. Bis du dich entscheidest, ändert sich nichts. Dieselben Skills warten auch oben unter „**Lernen**“ > „**Skills**“.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um dieselbe Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Zuerst werden deine Skills überprüft:

- Ein Skill erledigt diese Aufgabe bereits: „**Update <skill>**“ zeigt den Skill mit den Erkenntnissen aus deinen Notizen. Änderungen sind hervorgehoben. Nur „**Skill aktualisieren**“ übernimmt die Änderungen.
- Ein Skill ist verwandt, aber eigenständig: Die Aufgabe erklärt kurz, worin der Unterschied besteht, und bietet weiterhin „**Skill erstellen**“ an.

Mit „**Nicht jetzt**“ bleiben die Notizen unverändert. Skills, die deine Machine unter Lernen > Skills vorschlägt, werden ebenfalls so überprüft.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine schreibt ihn direkt dort. Öffne „**Skill lesen**“ und tippe dann auf „**Skill erstellen**“ oder bei einem vorhandenen Skill auf „**Skill aktualisieren**“. Vorher wird nichts installiert. Danach ist die Aufgabe erledigt, es sei denn, darin steht noch etwas aus, zum Beispiel eine Antwort, die gesendet werden muss. Dann bleibt sie offen.

Hast du den Skill stattdessen unter Lernen > Skills verworfen? Die Aufgabe zeigt dann „**Skill verworfen**“ an und bleibt offen, bis du sie schließt.

## Einen Skill teilen

Teile einen Skill mit einem Freund oder Teammitglied. Die Person kann ihn lesen und selbst entscheiden, ob sie ihn installiert. Spätere Änderungen erreichen sie nur, wenn du den Skill erneut teilst.
