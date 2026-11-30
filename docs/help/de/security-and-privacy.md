---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein Okay gesendet. Kurz erklärt, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein Okay wird nichts gesendet: Die Machine liest und entwirft Nachrichten, aber du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Kein Training von KI: Wir haben keine eigene KI. Dein Anbieter arbeitet über dein Konto und nach seinen Bedingungen.
- Erkenntnisse fürs Team, sofern du sie nicht deaktivierst: Ab und zu ein paar allgemeine Tipps, nichts Persönliches. Sie werden geprüft, bevor sie geteilt werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast, zum Beispiel geöffnete Aufgaben oder gesendete E-Mails. Niemals deren Inhalte. Außerdem wird erfasst, wie schnell dein Dashboard geöffnet wird. Dabei geht es nur um Ladezeiten, auf dem Handy oder Computer, in der App oder im Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles über **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem Button. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und bei Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Sicherungen auf. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel bewahren wir versiegelt auf. Er befindet sich nie in der Sicherung.

Wenn du auch einen eigenen Schlüssel haben möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Von dieser Nacht an kannst du damit deine Sicherung und deren Nachrichten ohne uns öffnen.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb eine eigene Kopie von allem auf, was du nicht verlieren kannst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Aktiviere auf deinem eigenen Computer **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf eine andere Festplatte oder einen Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn außerhalb dieses Computers. Ohne ihn lässt sich die Sicherung nicht öffnen.

Bei einer Wiederherstellung werden Einstellungen, die nach der Sicherung deaktiviert wurden, nicht wieder eingeschaltet. Unter **Sicherung** ist nach Namen aufgelistet, was aus der Sicherung übernommen wurde. Wähle für jeden Eintrag **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einer anderen Festplatte auf und importiere ihn, um deine Daten wiederherzustellen. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldungen und teilt weniger. Der gesamte Verlauf bleibt erhalten, wie bei Standard. Admins einer Work Fleet können die Fleet auf Vorsichtig stellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft mit einem Authenticator-Code.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Die Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema der jeweiligen Frage geht an das Team von The Machine, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen können und was nicht, und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Sicherheitslücke gefunden? Siehe unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
