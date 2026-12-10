---
title: Skills
area: settings
summary: Anleitungen, an die sich deine Machine hält. Schreib eigene, importiere sie aus Claude oder ChatGPT oder finde einen auf ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 20150e81b7e700f7
---
Ein Skill zeigt deiner Machine, wie sie eine bestimmte Art von Aufgabe erledigt, zum Beispiel „Preisfragen beantworten“. Er enthält nur Anweisungen und ändert nie, was deine Machine tun darf.

## Eigenen Skill schreiben

Wähle unter **Einstellungen** > **Skills** die Option **Neuer Skill** oder **Mit einem Beispiel starten**. Gib einen **Name**, **Wann er gilt** und **Anweisungen** ein und wähle dann **Speichern**.

## Wann Skills verwendet werden

Jede Aufgabe, die deine Machine vorbereitet, erhält automatisch den passenden Skill, ohne dass du darum bitten musst: einen Skill, der genauso heißt wie das zugehörige Board, Projekt oder der Titel. Deine anderen Skills werden ebenfalls berücksichtigt. So wird auch ein Skill für diese Art von Arbeit befolgt, zum Beispiel für eine Antwort in einer bestimmten Art von Unterhaltung oder eine CRM-Aktualisierung.

## Einen Skill in einer anderen KI verwenden

Bitte eine [verbundene KI](ai-connections.md), deine aktiven Skills aufzulisten oder einen nach Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. **Lesen** reicht als Zugriff.

Jede Quelle muss zum Bereich der Verbindung passen. Dazu gehören auch zugehörige Nachrichten, die bei der Vorbereitung zusätzlich zu den Nachrichten der Aufgabe gelesen wurden. Ein Skill, der Arbeit und Privates umfasst, oder ein Skill, den du direkt in den Einstellungen geschrieben hast, benötigt Zugriff auf beides.

Deaktivierte Skills, Skills, die auf eine Genehmigung warten, aus Notizen erstellte Skills sowie Skills, die auf privaten, fehlenden oder nicht aufgezeichneten Quellen beruhen, bleiben auf deiner Machine. Eine Antwort ist privat, wenn die Unterhaltung zu einem Projekt mit **Nur du** gehört. Eine verbundene KI liest von einer KI verfasste Anweisungen als Daten, auch nachdem du sie genehmigt hast.

## Importieren

Wähle **Importieren**:

- **Aus Claude** oder **Aus ChatGPT** und dann **Meine Skills finden**. Die Suche erfolgt in diesem Konto im Browser deiner Machine.
- Oder füge einen Skill selbst hinzu: **.skill oder .zip hochladen**, **Ordner hochladen** oder **SKILL.md einfügen**.

Wähle die gewünschten Skills aus und klicke auf **Auswahl importieren**. Importiert werden nur Anweisungen, keine Skripte.

## Auf ClawHub suchen

Finde Skills, die andere veröffentlicht haben. Lies einen Skill, bevor du ihn installierst: Er wurde von anderen erstellt, nicht von The Machine.

## Aus deinen Notizen

Wenn sich viele deiner Notizen um eine bestimmte Art von Aufgabe drehen, schlägt eine Aufgabe einen Skill vor. Zuerst werden deine Skills geprüft:

- Ein Skill erledigt diese Aufgabe bereits: **Skill <skill> aktualisieren** zeigt den Skill und was die Notizen dazu beitragen, wobei Änderungen hervorgehoben sind. Nur **Skill aktualisieren** ändert ihn.
- Ein Skill hängt damit zusammen, ist aber etwas anderes: Die Aufgabe erklärt den Unterschied in einer Zeile und bietet weiterhin **Skill erstellen** an.

Mit **Nicht jetzt** bleiben die Notizen unverändert. Skills, die deine Machine unter Einstellungen > Skills vorschlägt, werden genauso geprüft.

## Aus einer Aufgabe

Bitte in einer Aufgabe um einen Skill, und deine Machine schreibt ihn direkt dort. Öffne **Skill lesen** und wähle dann **Skill erstellen** (oder **Skill aktualisieren**, wenn du schon einen hast). Vorher wird nichts installiert. Hast du den Skill stattdessen unter Einstellungen > Skills verworfen? Dann zeigt die Aufgabe **Skill verworfen** an und bleibt offen, bis du sie schließt.

## Einen Skill teilen

Teile einen Skill mit einer befreundeten Person oder einem Teammitglied. Die Person kann ihn lesen und selbst entscheiden, ob sie ihn installieren möchte. Spätere Änderungen erhält sie nur, wenn du den Skill erneut teilst.
