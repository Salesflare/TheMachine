---
title: Rankshift
area: connections
summary: Tägliche Zahlen dazu, wie oft KI-Antworten deine Marke erwähnen, von Rankshift. Die Verbindung liest nur Daten.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## Was gelesen wird

Die Zahlen, die Rankshift für deine eigene Marke in KI-Antworten wie ChatGPT, Perplexity und Gemini erfasst: Beim Verbinden die letzten 30 Tage, danach jeden neuen Tag.

Für jeden Tag: deine Sichtbarkeit (in wie vielen KI-Antworten deine Marke erwähnt wurde), dein Anteil an den Erwähnungen, wie oft deine Website zitiert wurde, die Sichtbarkeit pro KI-Modell und die Mitbewerber, die Rankshift neben deiner Marke erfasst. Jeden Tag wird außerdem eine Übersicht der letzten 30 Tage mit den Websites aktualisiert, die in KI-Antworten am häufigsten zitiert werden.

[Seiten](pages.md) und der Chat können diese Zahlen verwenden und als Quellen verlinken. Sie erstellen nie Aufgaben.

## Was damit möglich ist

Rankshift kann nichts verändern. Es liest nur und ändert nie deine Prompts, Marken oder Einstellungen.

## Was dafür benötigt wird

Ein Rankshift-API-Token. Ein Token liest ein Projekt aus. API-Zugriff ist in den kostenpflichtigen Rankshift-Tarifen enthalten.

## Verbindung herstellen

1. In Rankshift: **Integrationen**, **API**. Erstelle ein Token und kopiere es.
2. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Rankshift. Auf deinem eigenen Rechner fragt auch `assistant connect rankshift` danach.
3. Füge das Token ein, lass **Arbeit** ausgewählt (oder wähle **Privat**) und klicke auf **Verbinden**.

Das Token wird sofort geprüft und die Verbindung nach deiner Marke benannt. Falls im Projekt noch keine Marke als deine eigene festgelegt ist, wirst du aufgefordert, das zuerst in Rankshift zu tun. Falls Rankshift das Token später ablehnt, fragt Rankshift unter **Verbindungen** nach einem neuen.

Rankshift wird zunächst auf einigen wenigen Machines ausprobiert. Deshalb wird es möglicherweise noch nicht unter **+ Hinzufügen** angezeigt.

## Verbindung entfernen

Im Dashboard: **Verbindungen**, öffne Rankshift, **Details** und dann **Trennen**. Bereits importierte Daten bleiben erhalten.
