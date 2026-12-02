---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein OK versendet. Das Wichtigste mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie mit anderen geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Nichts wird ohne dein OK versendet: Die Machine liest und entwirft Nachrichten, du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Keine Nutzung zum Trainieren von KI: Wir haben keine eigene KI. Dein Anbieter arbeitet mit deinem Konto und nach seinen Bedingungen.
- Erkenntnisse fürs Team, außer wenn du sie ausschaltest: Von Zeit zu Zeit ein paar allgemeine Tipps, nichts Persönliches, und sie werden geprüft, bevor sie weitergegeben werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, außer wenn du sie ausschaltest: Wenn etwas schiefgeht, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast (zum Beispiel geöffnete Aufgaben oder gesendete E-Mails), niemals deren Inhalte. Außerdem wird erfasst, wie schnell dein Dashboard lädt (nur Ladezeiten, auf Handy oder Computer, in der App oder im Browser).
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einer Schaltfläche. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleet](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also ungefähr 3 Monate. Sie werden gelöscht, wenn deine Machine gelöscht wird.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir haben den Schlüssel, getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt, den wir ebenfalls haben. Er ist versiegelt und befindet sich nie in der Sicherung.

Wenn du zusätzlich einen eigenen Schlüssel haben möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch alle Daten gelöscht oder ausgeschaltet, die du nach der Sicherung entfernt oder deaktiviert hast. Deine Machine speichert dazu neben den Sicherungen einen kurzen Eintrag ohne Inhalte. Bei der Wiederherstellung wird er angewendet, bevor deine Machine startet.

Dieser Eintrag erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn der Eintrag nicht vollständig verwendet werden kann) oder Verbindungen, die nach einer Schlüsseländerung entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren kannst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Aktiviere auf deinem eigenen Computer **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Laufwerk oder einem Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn kann die Sicherung nicht geöffnet werden.

Bei einer Wiederherstellung werden nie Daten zurückgebracht, die du nach der Sicherung gelöscht oder ausgeschaltet hast. Wenn nicht festgestellt werden kann, was sich nach der Sicherung geändert hat, wird der Vorgang abgebrochen. Du erfährst den Grund und es wird nichts geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin abgebrochen wird, wird alles rückgängig gemacht, was sie eingerichtet hat. Nach einem Absturz oder Stromausfall weist die Wiederherstellung darauf hin: Verschiebe den Datenordner an einen anderen Ort und starte die Wiederherstellung dann erneut.

Um die Wiederherstellung trotzdem fortzusetzen, füge `--restricted` hinzu. Alles, was weiterhin als zuverlässig gilt, wird angewendet. Einige Daten, die du seitdem gelöscht hast, können dadurch zurückkommen. Deshalb sind verbundene KIs ausgeschaltet, Nachfassnachrichten und Erkenntnisse warten auf dich, und bei **Immer** in einer Fleet wirst du zuerst gefragt (kurze Fakten werden auf **Nie** gesetzt).

Auch alles, was für dich geteilt wird, ist ausgeschaltet: das Teilen im Team Graph, das Network, Work im zweiten Gehirn, was andere Machines fragen dürfen, die Suche nach beruflichen Kontakten und das Teilen dessen, wonach Help gefragt wird. Es wird nichts gelöscht, und Ausführen bleibt so eingestellt, wie du es festgelegt hast. Was behalten oder ausgeschaltet wurde, ist unter **Sicherung** namentlich aufgeführt: **Behalten** oder **Zurücklegen** für jeden Eintrag.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einem anderen Laufwerk auf und importiere ihn zur Wiederherstellung. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldungen und teilt weniger. Wie bei Standard bleibt dein gesamter Verlauf erhalten. Admins einer Work Fleet können die Fleet auf Vorsichtig setzen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft plus einen Authenticator-Code.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine gesendet, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Eine Sicherheitslücke gefunden? Siehe die [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
