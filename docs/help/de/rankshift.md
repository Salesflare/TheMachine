---
title: Rankshift
area: connections
summary: Tägliche Zahlen von Rankshift dazu, wie oft KI-Antworten deine Marke erwähnen. Rankshift liest nur.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## Was gelesen wird

Die Zahlen, die Rankshift für deine eigene Marke in KI-Antworten wie ChatGPT, Perplexity und Gemini erfasst: beim Verbinden die letzten 30 Tage, danach jeden neuen Tag.

Für jeden Tag: deine Sichtbarkeit (in wie vielen KI-Antworten deine Marke vorkam), dein Share of Voice, wie oft deine Website zitiert wurde, die Sichtbarkeit nach KI-Modell und die Wettbewerber, die Rankshift neben dir erfasst. Außerdem wird täglich eine Übersicht der letzten 30 Tage mit den Websites aktualisiert, die in KI-Antworten am häufigsten zitiert werden.

Frag im Chat nach diesen Zahlen oder finde sie in der Suche. Daraus entstehen nie Aufgaben.

## Was möglich ist

Mit Rankshift kannst du nichts verändern. Es liest nur und ändert niemals deine Prompts, Marken oder Einstellungen.

## Was benötigt wird

Ein Rankshift-API-Token. Mit einem Token wird ein Projekt ausgelesen. Der API-Zugriff ist in den kostenpflichtigen Tarifen von Rankshift enthalten.

## Verbinden

1. In Rankshift: **Integrationen**, **API**. Erstelle ein Token und kopiere es.
2. Im Dashboard: **Verbindungen**, **Statistiken**, Rankshift. Auf deinem eigenen Computer wirst du auch von `assistant connect rankshift` danach gefragt.
3. Füge das Token ein, lass **Arbeit** ausgewählt (oder wähle **Privat**) und klicke auf **Verbinden**.

Das Token wird sofort geprüft und die Verbindung nach deiner Marke benannt. Wenn im Projekt noch keine Marke als deine eigene markiert ist, wirst du aufgefordert, sie zuerst in Rankshift zu markieren. Lehnt Rankshift das Token später ab, wirst du in Rankshift unter **Verbindungen** aufgefordert, ein neues Token einzugeben.

## Verbindung trennen

Im Dashboard: **Verbindungen**, öffne Rankshift, **Details** und dann **Trennen**. Was bereits übertragen wurde, bleibt erhalten.
