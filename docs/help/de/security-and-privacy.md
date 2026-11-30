---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts geht ohne dein OK raus. Das Wichtigste im Überblick, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft in der EU-Cloud, nur für dich und niemals gemeinsam mit anderen. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Die Machine liest und entwirft Nachrichten, du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir haben keine eigene KI. Dein Anbieter arbeitet mit deinem Konto und gemäß seinen Bedingungen.
- Erkenntnisse für dein Team, sofern du sie nicht deaktivierst: Ab und zu ein paar allgemeine Tipps, nichts Persönliches. Du prüfst sie, bevor sie weitergegeben werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, erfassen wir die Fehlerart und die Stelle im Code. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast, etwa geöffnete Aufgaben oder gesendete E-Mails. Nie deren Inhalt. Außerdem erfassen wir, wie schnell dein Dashboard lädt, also nur die Ladezeiten, auf dem Handy oder Computer, in der App oder im Browser.
- Nimm deine Daten mit oder lösch sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einer Schaltfläche. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Jeder Zugriff von uns wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch sie gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Sicherungen auf. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt, den wir ebenfalls besitzen und sicher verwahren. Er befindet sich niemals in der Sicherung.

Wenn du auch selbst einen Schlüssel besitzen möchtest, wähle **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt. Wir sehen ihn also nie. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb alles, was du nicht verlieren möchtest, auch selbst auf: Wähle **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Auf deinem eigenen Computer kannst du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** aktivieren. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Laufwerk oder einem Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Druck ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Bei einer Wiederherstellung wird nichts wieder aktiviert, was nach der Sicherung deaktiviert wurde. Wenn nicht festgestellt werden kann, was sich seit der Sicherung geändert hat, bleiben verbundene KIs deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich, und bei **Immer** in einer Fleet wirst du zuerst gefragt. Kurze Fakten werden auf **Nie** gesetzt.

Auch alles, was für dich freigegeben ist, wird deaktiviert: die Freigabe für Team Graph, das Network, Work in the second brain, was andere Machines fragen dürfen, die Suche nach Arbeitskontakten und die Freigabe der Fragen an Hilfe. Es wird nichts gelöscht und **Ausführen** bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** ist nach Namen aufgeführt, was beibehalten oder deaktiviert wurde: **Behalten** oder **Zurücklegen**.

Ein Export mit der Option **Alles** und einer Passphrase funktioniert ebenfalls: Speichere ihn auf einem anderen Laufwerk und importiere ihn zur Wiederherstellung. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldedaten und gibt weniger frei. Der gesamte Verlauf bleibt erhalten, wie bei Standard. Der Admin einer Work Fleet kann die Fleet auf Vorsichtig setzen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft sowie einen Authenticator-Code.

## Verbindungen

Im Artikel zu jeder Verbindung erfährst du, was sie liest und senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine gesendet, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Sicherheitslücke entdeckt? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
