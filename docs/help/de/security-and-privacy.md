---
title: Sicherheit und Datenschutz
area: security
summary: Deine private Machine, verschlüsselt gespeicherte E-Mails und nichts wird ohne dein OK gesendet. Die Kurzfassung mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## Kurzfassung

- Deine eigene Machine: Eine gehostete Machine läuft in der EU-Cloud, nur für dich und niemals gemeinsam mit anderen. Oder du lässt sie auf deinem eigenen Computer laufen.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Die Machine liest und entwirft Nachrichten, aber du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir haben keine eigene KI. Dein Anbieter arbeitet über dein Konto und nach seinen Bedingungen.
- Erkenntnisse fürs Team, sofern du sie nicht deaktivierst: Hin und wieder ein paar allgemeine Tipps, nichts Persönliches, die vor dem Teilen geprüft werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zählungen deiner Aktivitäten (zum Beispiel geöffnete Aufgaben oder gesendete E-Mails), niemals deren Inhalte. Außerdem wird erfasst, wie schnell dein Dashboard geöffnet wird (nur Ladezeiten, auf Handy oder Computer, in der App oder im Browser).
- Nimm deine Daten mit oder lösche sie: Exportiere alles über **Einstellungen** › **Allgemein**, oder lösche deine Machine und ihre Sicherungen mit einem Klick. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also insgesamt etwa 3 Monate. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Sicherungen auf. Die Nachrichten in einer Sicherung sind zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel bewahren wir versiegelt auf, und er befindet sich niemals in der Sicherung.

Wenn du selbst auch einen Schlüssel haben möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab dieser Nacht kannst du damit deine Sicherung und ihre Nachrichten ohne uns öffnen.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren möchtest: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Wenn du die Machine auf deinem eigenen Computer betreibst, aktiviere **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Datenträger oder einem Server deiner Wahl gespeichert. Bei uns wird keine Kopie abgelegt. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einem anderen Datenträger auf und importiere ihn zur Wiederherstellung. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keine Texte in Benachrichtigungen, speichert keine Anmeldungen und teilt weniger. Dein gesamter Verlauf bleibt erhalten, genau wie bei **Standard**. Der Admin einer Work Fleet kann die Fleet auf **Vorsichtig** einstellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für das Dashboard einer gehosteten Machine brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft sowie einen Authenticator-Code.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen: siehe [Verbindungen](connections.md).

## Hilfe

Die Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. An das Team von The Machine wird nur das Thema jeder Frage übermittelt, niemals dein Wortlaut. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Sicherheitslücke entdeckt? Siehe die [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
