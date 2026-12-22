---
title: Trakkr
area: connections
summary: Tägliche Werte dazu, wie KI-Antworten deine Marke erwähnen. Trakkr liest nur.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## Was Trakkr liest

Die Werte, die Trakkr für deine Marken in KI-Antworten wie ChatGPT, Claude, Perplexity und Gemini speichert: die letzten 30 Tage ab dem Verbinden und danach jeden neuen Tag.

Für jeden Tag: deinen Sichtbarkeitswert (0 bis 100, je höher, desto früher nennen dich KI-Antworten), deine Präsenz (in wie vielen Antworten du überhaupt erwähnt wirst), deinen durchschnittlichen Rang und deine Erwähnungen sowie die Werte deiner Mitbewerber. Jeden Tag wird außerdem eine Übersicht der letzten 30 Tage aktualisiert: mit deinem Wert für jedes KI-Modell und den Websites, die in KI-Antworten am häufigsten zitiert werden.

[Seiten](pages.md) und der Chat können auf diese Zahlen zurückgreifen und sie als Quellen verlinken. Sie erstellen nie Aufgaben.

## Was Trakkr kann

Trakkr führt keine Aktionen aus. Es liest nur und ändert weder deine Marken noch deine Prompts oder Einstellungen.

## Was Trakkr benötigt

Einen Trakkr-API-Schlüssel. Die Trakkr-API ist im Scale-Tarif enthalten. Der Schlüssel kann bis zu fünf aktive Marken lesen.

## Trakkr verbinden

1. In Trakkr: „**Exporte**“ und „**API-Schlüssel**“. Erstelle einen Schlüssel und kopiere ihn.
2. Im Dashboard: „**Verbindungen**“, „**+ Hinzufügen**“ und Trakkr. Auf deinem eigenen Rechner fragt dich `assistant connect trakkr` ebenfalls danach.
3. Füge den Schlüssel ein, lass „**Arbeit**“ ausgewählt (oder wähle „**Privat**“) und klicke auf „**Verbinden**“.

Der Schlüssel wird sofort überprüft und die Verbindung nach deiner Marke benannt. Falls Trakkr den Schlüssel später nicht mehr akzeptiert, wirst du in „**Verbindungen**“ aufgefordert, einen neuen einzugeben.

Trakkr wird zunächst auf einigen Geräten mit The Machine getestet. Daher wird es möglicherweise noch nicht unter „**+ Hinzufügen**“ angezeigt.

## Trakkr entfernen

Öffne im Dashboard „**Verbindungen**“, dann Trakkr und „**Details**“, und wähle anschließend „**Trennen**“. Bereits importierte Daten bleiben erhalten.
