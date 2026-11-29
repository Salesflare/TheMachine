---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein OK verschickt. Kurz erklärt, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 87c49f7da0fd43db
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft in der EU-Cloud, nur für dich und niemals gemeinsam genutzt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts verschickt: Die Machine liest und erstellt Entwürfe. Du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir haben keine eigene KI. Dein Anbieter arbeitet über dein Konto und gemäß seinen Bedingungen.
- Erkenntnisse fürs Team, sofern du sie nicht deaktivierst: Ab und zu werden ein paar allgemeine Tipps vorgeschlagen, nichts Persönliches. Du prüfst sie, bevor sie weitergegeben werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast, etwa geöffnete Aufgaben oder versendete E-Mails. Nie deren Inhalte. Außerdem wird erfasst, wie schnell dein Dashboard lädt. Dabei geht es nur um Ladezeiten, auf Handy oder Computer sowie in App oder Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles über **Einstellungen** › **Allgemein** oder lösche deine Machine samt Backups mit einem Button. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine aufruft. Inhaber und Admins von Fleets sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Backups

Eine gehostete Machine sichert deine Daten jede Nacht. Bevor das Backup deine Machine verlässt, wird es dort verschlüsselt. Es wird in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Backups bleiben erhalten, also etwa 3 Monate. Wenn deine Machine gelöscht wird, werden auch die Backups gelöscht.

Können wir die Backups öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Backups auf. Die Nachrichten in einem Backup werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel bewahren wir versiegelt auf, und er ist nie im Backup enthalten.

Backups sind ein Sicherheitsnetz. Bewahre deshalb eine eigene Kopie von allem auf, was du nicht verlieren darfst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Auf deinem eigenen Computer werden keine automatischen Backups erstellt, und wir haben keine Kopie. Dein Backup ist ein Export von **Alles**, der mit einer Passphrase geschützt ist. Bewahre ihn auf einem anderen Laufwerk auf und importiere ihn zur Wiederherstellung. Du kannst auch jede Nacht ein verschlüsseltes Backup deines Benutzerordners erstellen: siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Logins und gibt weniger weiter. Dein gesamter Verlauf bleibt erhalten, genau wie bei Standard. Der Admin einer Work Fleet kann die Fleet auf „Vorsichtig“ stellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung mit Google oder Microsoft und einen Authenticator-Code.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen: siehe [Verbindungen](connections.md).

## Hilfe

Die Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine weitergegeben, niemals dein Wortlaut. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie sie aufgebaut ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Auftragsverarbeitungsbedingungen](/dpa).
- Sicherheitslücke gefunden? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
