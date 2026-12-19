---
title: Skills
area: getting-started
summary: Anleitungen, an die sich deine Machine hält. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde welche auf ClawHub.
covers: learning:skills
code: skills.py, dashboard.html
order: 5
translated: aa49a6397bc05fb4
---
Ein Skill bringt deiner Machine bei, eine bestimmte Art von Aufgabe zu erledigen, zum Beispiel „Fragen zu Preisen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Einen Skill schreiben

Tippe unter „**Lernen**“ > „**Skills**“ auf „**Neuer Skill**“ oder „**Mit einem Beispiel starten**“. Gib einen „**Name**“, „**Wann er gilt**“ und „**Anweisungen**“ ein und tippe dann auf „**Speichern**“.

## Wann ein Skill verwendet wird

Jede Aufgabe, die deine Machine vorbereitet, erhält automatisch den passenden Skill, ohne dass du darum bitten musst: einen, dessen Name genau dem Board, Projekt oder Titel der Aufgabe entspricht. Deine anderen Skills werden ebenfalls berücksichtigt. So wird auch ein Skill für diese Art von Arbeit befolgt, zum Beispiel für eine Antwort in einer bekannten Art von Thread oder eine CRM-Aktualisierung.

## Einen Skill eigenständig ausführen

Wähle bei einem Skill „**Ausführen, wenn …**“ und gib an, wodurch er ausgelöst wird, zum Beispiel „wenn ein Kunde einen Fehler meldet“. Auch ein fester Rhythmus ist möglich, etwa „jeden Montag um 9 Uhr“. „**Testen**“ öffnet den Skill unter [Routinen](routines.md) und testet ihn anhand deiner früheren Nachrichten. Dort führt „**Teste es mit dem neuesten Eintrag**“ den Skill für eine dieser Nachrichten aus und zeigt das Ergebnis. Dabei wird nichts gesendet oder gespeichert. Du kannst auch einen ausgeschalteten Skill testen.

Mit „**Hinzufügen**“ speicherst du ihn als Routine, die immer diesem Skill folgt. Routinen lesen nur und erstellen Entwürfe. Endet ein Skill mit dem Senden oder Veröffentlichen, bleibt es bei einem Entwurf für dich.

Wenn eine Routine selbstständig ausgeführt wurde, erscheint ein Entwurf als Aufgabe mit der Markierung **Aus deiner Routine**. Jedes andere Ergebnis findest du auf der zugehörigen Karte unter Routinen. Um die Routine anzuhalten, wähle im Menü ⋯ der Karte „**Pausieren**“ oder „**Stoppen**“ oder schalte den Skill aus. Nach zwei fehlgeschlagenen Ausführungen wartet die Routine, bis der Skill wieder verfügbar ist. Wenn du ihn wieder einschaltest, wird diese Wartezeit aufgehoben. Eine pausierte Routine bleibt pausiert.

## Einen Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen Skill namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Der Zugriff „**Lesen**“ reicht aus.

Jede Quelle muss zum Bereich der Verbindung passen. Das gilt auch für zugehörige Nachrichten, die beim Vorbereiten zusätzlich zu den Nachrichten der Aufgabe selbst gelesen wurden. Ein Skill, der Arbeit und Privates umfasst, oder ein selbst geschriebener Skill benötigt Zugriff auf beides.

Ausgeschaltete Skills, Skills, die auf eine Genehmigung warten, aus Notizen erstellte Skills und Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn der zugehörige Thread mit einem Projekt „**Nur du**“ verknüpft ist. Eine verbundene KI liest von einer KI geschriebene Anweisungen als Daten, auch nachdem du sie genehmigt hast.

## Importieren

Tippe auf „**Importieren**“:

- Tippe auf „**Aus Claude**“ oder „**Aus ChatGPT**“ und dann auf „**Meine Skills finden**“. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge selbst einen Skill hinzu: „**.skill oder .zip hochladen**“, „**Ordner hochladen**“ oder „**SKILL.md einfügen**“.

Wähle die gewünschten Skills aus und tippe auf „**Auswahl importieren**“. Es werden nur Anweisungen importiert, keine Skripte.

## ClawHub durchsuchen

Finde Skills, die andere veröffentlicht haben. Lies einen Skill, bevor du ihn installierst. Die Skills stammen von anderen, nicht von The Machine.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um eine bestimmte Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Zuerst werden deine vorhandenen Skills geprüft:

- Ein Skill erledigt diese Aufgabe bereits: „**<skill> aktualisieren**“ zeigt den Skill und die Erkenntnisse aus den Notizen. Änderungen sind hervorgehoben. Nur „**Skill aktualisieren**“ übernimmt sie.
- Ein Skill passt dazu, ist aber nicht derselbe: Die Aufgabe erklärt in einer Zeile, wie er damit zusammenhängt, und bietet weiterhin „**Skill erstellen**“ an.

„**Nicht jetzt**“ lässt die Notizen unverändert. Auch Skills, die deine Machine unter „**Lernen**“ > „**Skills**“ vorschlägt, werden auf dieselbe Weise geprüft.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine schreibt ihn dort. Öffne „**Skill lesen**“ und tippe dann auf „**Skill erstellen**“ oder bei einem vorhandenen Skill auf „**Skill aktualisieren**“. Vorher wird nichts installiert. Hast du den Skill stattdessen unter „**Lernen**“ > „**Skills**“ verworfen? Dann zeigt die Aufgabe „**Skill verworfen**“ an und bleibt geöffnet, bis du sie schließt.

## Einen Skill teilen

Teile einen Skill mit einem Freund oder Teammitglied. Die Person kann ihn lesen und entscheiden, ob sie ihn installieren möchte. Spätere Änderungen erhält sie nur, wenn du den Skill erneut teilst.
