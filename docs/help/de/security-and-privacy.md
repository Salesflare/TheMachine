---
title: Sicherheit und Datenschutz
area: security
summary: Deine private Machine, verschlüsselt gespeicherte Mails und nichts geht ohne dein OK raus. Kurz erklärt, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Deine Machine liest und erstellt Entwürfe. Du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir haben keine eigene KI. Dein Anbieter arbeitet unter deinem Konto und seinen Bedingungen.
- Erkenntnisse fürs Team, wenn du sie nicht deaktivierst: Ab und zu teilen wir ein paar allgemeine Tipps, nichts Persönliches. Du prüfst sie, bevor sie rausgehen. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, wenn du sie nicht deaktivierst: Wenn etwas schiefläuft, erfassen wir die Art des Fehlers und die Stelle im Code. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast, etwa geöffnete Aufgaben oder gesendete E-Mails. Nie deren Inhalte. Außerdem erfassen wir, wie schnell dein Dashboard lädt, und zwar nur die Ladezeiten, auf Handy oder Computer, in der App oder im Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem einzigen Button. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unsere Zugriffe werden protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleet](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate. Beim Löschen deiner Machine werden sie ebenfalls gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir verwahren den Schlüssel getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt, den wir ebenfalls verwahren. Er ist versiegelt und befindet sich nie in der Sicherung.

Wenn du auch selbst einen Schlüssel verwahren möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, wir sehen ihn also nie. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch alle Daten gelöscht oder deaktiviert, die du nach der Sicherung gelöscht oder deaktiviert hast. Deine Machine speichert neben den Sicherungen eine kurze Aufzeichnung davon, ohne Inhalte. Bei der Wiederherstellung wird diese Aufzeichnung angewendet, bevor deine Machine startet.

Die Aufzeichnung erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn die Aufzeichnung nicht vollständig verwendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren kannst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Aktiviere auf deinem eigenen Computer **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf eine andere Festplatte oder einen Server deiner Wahl übertragen. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt. Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Bei einer Wiederherstellung werden Daten, die du nach der Sicherung gelöscht oder deaktiviert hast, nicht wiederhergestellt. Wenn nicht festgestellt werden kann, was sich seit der Sicherung geändert hat, wird der Vorgang abgebrochen, der Grund angezeigt und nichts geändert. Schlägt die Wiederherstellung fehl oder wird sie mittendrin abgebrochen, werden alle Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall zeigt die Wiederherstellung eine entsprechende Meldung an: Verschiebe den Datenordner an einen anderen Ort und starte die Wiederherstellung dann erneut.

Um trotzdem wiederherzustellen, füge `--restricted` hinzu. Alles, was sich noch verlässlich wiederherstellen lässt, wird übernommen. Dabei könnten jedoch einige Daten zurückkommen, die du seitdem gelöscht hast. Verbundene KIs werden deshalb deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich, und bei **Immer** fragt eine Fleet zuerst nach (kurze Fakten werden auf **Nie** gesetzt).

Auch alles, was für dich geteilt wird, ist deaktiviert: das Teilen im Team Graph, das Network, Arbeit im zweiten Gehirn, was andere Machines abfragen dürfen, die Suche nach beruflichen Kontakten und das Teilen der Fragen an Help. Es wird nichts gelöscht, und Ausführen bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** wird einzeln aufgeführt, was beibehalten oder zurückgelegt wurde: **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einer anderen Festplatte auf und importiere ihn, um die Daten wiederherzustellen. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldedaten und teilt weniger. Der gesamte Verlauf bleibt erhalten, wie bei Standard. Der Admin einer Work Fleet kann die Fleet auf Vorsichtig setzen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung mit Google oder Microsoft und einen Authenticator-Code.

Neues Gerät, Passkey auf deinem Handy? Tippe auf „**Passkey verwenden**“, wähle im Fenster, das sich öffnet, dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Kein Handy dabei? Öffne „**Kein Handy dabei? E-Mail-Link anfordern**“ und tippe auf „**Link per E-Mail senden**“. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Er funktioniert einmalig, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät bei Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde anfordern und erhältst jedes Mal eine E-Mail, wenn auf diese Weise ein Passkey hinzugefügt wird.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage geht an das Team von The Machine, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit aufgebaut ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Eine Sicherheitslücke gefunden? Siehe unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
