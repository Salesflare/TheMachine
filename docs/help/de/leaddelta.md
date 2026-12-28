---
title: LeadDelta
area: connections
summary: E-Mail-Adressen, Telefonnummern und Jobdaten deiner LinkedIn-Verbindungen werden bestehenden Kontakten zugeordnet. Die Verbindung liest nur.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## Was gelesen wird

Deine LinkedIn-Verbindungen, so wie LeadDelta sie speichert: Name, E-Mail-Adressen, Telefonnummer, Titel, Unternehmen und Standort. Die gesamte Liste wird etwa einmal täglich eingelesen.

Die Daten werden bestehenden Personen in deinem [Graph](graph.md) hinzugefügt. Neue Personen werden nie hinzugefügt. Zuerst wird anhand der E-Mail-Adresse abgeglichen. Wenn nur eine Person in deinem Graph und eine Verbindung denselben Namen haben, wird anhand des Namens abgeglichen. Bei einer Übereinstimmung werden Titel, Unternehmen, Standort, Telefonnummer und E-Mail-Adressen übernommen. So wird eine spätere E-Mail von einer dieser Adressen vom ersten Moment an der richtigen Person zugeordnet.

Wenn sich Titel oder Unternehmen einer Person ändern, wird das einmal auf ihrer Seite angezeigt, so wie in der Zeile, die LinkedIn-Verbindungen schreiben. Es werden keine Nachrichten übernommen und keine Aufgaben erstellt.

## Was die Verbindung kann

Nichts in LeadDelta. Die Verbindung liest nur und ändert, markiert oder löscht keine Kontakte.

## Was du brauchst

Einen API-Schlüssel von LeadDelta, der in den kostenpflichtigen Tarifen verfügbar ist. LeadDelta bietet keine Anmeldung für Apps, sondern nur diesen Schlüssel. Mit dem Schlüssel könnten auch deine LeadDelta-Daten geändert werden. The Machine fragt deshalb nur deine Kontaktliste ab.

## LeadDelta verbinden

1. In LeadDelta: **Integrationen**, **API-Schlüssel**, **API-Schlüssel generieren**. Kopiere ihn.
2. Im Dashboard: **Verbindungen**, **Kunden**, LeadDelta. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, LeadDelta. Auf deinem eigenen Computer wirst du auch von `assistant connect leaddelta` danach gefragt.
3. Füge den Schlüssel ein und wähle **Verbinden**.

Der Schlüssel wird sofort überprüft. Wenn LeadDelta ihn später nicht mehr akzeptiert, wirst du bei LeadDelta unter **Verbindungen** nach einem neuen Schlüssel gefragt.

## LeadDelta entfernen

- Im Dashboard: **Verbindungen** öffnen, LeadDelta auswählen, **Details** und dann **Trennen**. Bereits hinzugefügte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du LeadDelta auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.
- Wenn du bei einer Person **Endgültig löschen** auswählst, werden auch die Daten entfernt, die LeadDelta zu dieser Person hinzugefügt hat. Beim nächsten Einlesen werden sie nicht wieder hinzugefügt.

## API-Schlüssel in LeadDelta widerrufen

In LeadDelta: **Integrationen**, **API-Schlüssel** und dann einen neuen Schlüssel erstellen oder den vorhandenen entfernen.
