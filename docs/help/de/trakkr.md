---
title: Trakkr
area: connections
summary: Tägliche Scores dazu, wie KI-Antworten deine Marke erwähnen. Trakkr liest nur.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## Was Trakkr liest

Die Scores, die Trakkr für deine Marken in KI-Antworten wie ChatGPT, Claude, Perplexity und Gemini erfasst: die letzten 30 Tage ab dem Zeitpunkt der Verbindung und danach jeden neuen Tag.

Für jeden Tag: deinen Sichtbarkeitswert (0 bis 100, je höher, desto früher erwähnen dich KI-Antworten), deine Präsenz (wie viele Antworten dich überhaupt erwähnen), deinen durchschnittlichen Rang und die Erwähnungen sowie die Scores deiner Wettbewerber. Jeden Tag wird außerdem eine Übersicht der letzten 30 Tage aktualisiert, mit deinem Score für jedes KI-Modell und den Websites, die in KI-Antworten am häufigsten zitiert werden.

Frag im Chat nach diesen Zahlen oder finde sie unter „Suche“. Daraus entstehen keine Aufgaben.

## Was Trakkr kann

Trakkr kann nichts tun. Es liest nur und ändert niemals deine Marken, Prompts oder Einstellungen.

## Was Trakkr benötigt

Einen Trakkr-API-Schlüssel. Die Trakkr-API ist im Scale-Tarif enthalten. Trakkr liest bis zu fünf aktive Marken, auf die der Schlüssel Zugriff hat.

## Verbindung herstellen

1. In Trakkr: **Exporte**, **API-Schlüssel**. Erstelle einen Schlüssel und kopiere ihn.
2. Im Dashboard: **Verbindungen**, **Statistiken**, Trakkr. Auf deinem eigenen Computer fragt auch `assistant connect trakkr` danach.
3. Füge den Schlüssel ein, lass **Arbeit** ausgewählt (oder wähle **Privat**) und tippe auf **Verbinden**.

Trakkr prüft den Schlüssel sofort und benennt die Verbindung nach deiner Marke. Wenn Trakkr den Schlüssel später ablehnt, wirst du in **Verbindungen** bei Trakkr aufgefordert, einen neuen einzugeben.

## Verbindung entfernen

Im Dashboard: **Verbindungen**, öffne Trakkr, dann **Details** und **Trennen**. Bereits importierte Daten bleiben erhalten.
