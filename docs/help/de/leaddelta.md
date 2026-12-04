---
title: LeadDelta
area: connections
summary: E-Mail-Adressen, Telefonnummern und Jobtitel deiner LinkedIn-Verbindungen, ergänzt bei Personen, die du schon kennst. Es werden nur Daten gelesen.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## Was gelesen wird

Deine LinkedIn-Verbindungen, wie LeadDelta sie speichert: Name, E-Mail-Adressen, Telefonnummer, Jobtitel, Unternehmen und Standort. Die gesamte Liste wird etwa einmal täglich gelesen.

Die Daten werden Personen hinzugefügt, die bereits in deinem [Graph](graph.md) sind. Neue Personen werden nie hinzugefügt. Zuerst wird anhand der E-Mail-Adresse abgeglichen. Wenn nur eine Person in deinem Graph und eine Verbindung dieselbe E-Mail-Adresse haben, wird stattdessen anhand des Namens abgeglichen. Bei einem Treffer werden Jobtitel, Unternehmen, Standort, Telefonnummer und E-Mail-Adressen übernommen. So wird eine spätere E-Mail von dieser Person von Anfang an derselben Person zugeordnet.

Wenn sich der Jobtitel oder das Unternehmen einer Person ändert, wird das einmal auf ihrer Seite angezeigt, wie in der entsprechenden Zeile bei LinkedIn-Verbindungen. Nachrichten werden nicht importiert und es werden keine Aufgaben erstellt.

## Was damit möglich ist

Mit LeadDelta ist nichts möglich. Die Integration liest nur und ändert, markiert oder löscht keine Kontakte.

## Welche Berechtigungen nötig sind

Ein API-Schlüssel von LeadDelta, der in den kostenpflichtigen Tarifen verfügbar ist. LeadDelta bietet keine Anmeldung für Apps, sondern nur diesen Schlüssel. Mit dem Schlüssel könnten auch deine LeadDelta-Daten geändert werden. The Machine fragt deshalb immer nur nach deiner Kontaktliste.

## Verbinden

1. In LeadDelta: **Integrationen**, **API-Schlüssel**, **API-Schlüssel generieren**. Kopiere den Schlüssel.
2. Im Dashboard: **Verbindungen**, **Kunden**, LeadDelta. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, LeadDelta. Auf deinem eigenen Computer fragt auch `assistant connect leaddelta` danach.
3. Füge den Schlüssel ein und drücke **Verbinden**.

Der Schlüssel wird sofort überprüft. Wenn LeadDelta ihn später ablehnt, wirst du bei LeadDelta unter **Verbindungen** nach einem neuen Schlüssel gefragt.

## Entfernen

- Im Dashboard: **Verbindungen** öffnen, LeadDelta auswählen und dann **Details** und **Trennen** wählen. Bereits hinzugefügte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du LeadDelta auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.
- Wenn du bei einer Person **Dauerhaft löschen** auswählst, werden auch die von LeadDelta übernommenen Daten entfernt. Beim nächsten Einlesen werden sie nicht wieder hinzugefügt.

## Schlüssel in LeadDelta widerrufen

In LeadDelta: **Integrationen**, **API-Schlüssel** und dann einen neuen Schlüssel erstellen oder den Schlüssel entfernen.
