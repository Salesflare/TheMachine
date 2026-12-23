---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein OK versendet. Das Wichtigste in Kürze, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie mit anderen geteilt. Oder du führst sie auf deinem eigenen Computer aus.
- Wir lesen deine Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Nichts wird ohne dein OK versendet: Die Machine liest und erstellt Entwürfe. Du entscheidest, was verschickt wird. Mehr dazu unter [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir trainieren keine KI-Modelle. Dein Anbieter arbeitet unter deinem Konto und seinen Nutzungsbedingungen. Wenn du **Included AI** auswählst, läuft sie auf Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.
- Erkenntnisse für das Team, sofern du sie nicht deaktivierst: Ab und zu werden ein paar allgemeine Tipps geteilt, nichts Persönliches. Vor dem Teilen werden sie überprüft. Mehr dazu unter [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Mehr dazu unter [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zählungen deiner Aktivitäten, etwa geöffnete Aufgaben oder versendete Mails, niemals deren Inhalt. Außerdem werden erfasst, wann du The Machine zuletzt verwendet und eine Aufgabe zuletzt bearbeitet hast und wie schnell dein Dashboard geöffnet wird. Dabei werden nur Ladezeiten erfasst, auf Handy oder Computer und in App oder Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einer Schaltfläche. Mehr dazu unter [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Mehr dazu unter [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Sicherungen auf. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel bewahren wir versiegelt auf, und er befindet sich nie in der Sicherung.

Wenn du auch selbst einen Schlüssel aufbewahren möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch Dinge gelöscht oder deaktiviert, die du nach der Sicherung gelöscht oder deaktiviert hast. Deine Machine speichert dafür neben den Sicherungen einen kurzen Eintrag ohne Inhalte. Bei der Wiederherstellung wird dieser Eintrag angewendet, bevor deine Machine startet.

Dieser Eintrag erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn der Eintrag nicht vollständig angewendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren kannst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Mehr dazu unter [Auf einen anderen Computer übertragen](moving.md).

Auf deinem eigenen Computer kannst du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** aktivieren. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Datenträger oder einem Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn kann die Sicherung nicht geöffnet werden.

Wenn eine nächtliche Sicherung fehlschlägt, weil zum Beispiel der Datenträger nicht angeschlossen ist, wird sie ein paar Stunden später erneut versucht. Wenn drei Tage lang keine Sicherung erstellt wurde, erhältst du eine Aufgabe mit dem Grund: **Deine Sicherung braucht deine Aufmerksamkeit.**

Neue Wiederherstellungsschlüssel bestehen aus 14 Vierergruppen. Vorhandene Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung wird nie etwas zurückgebracht, das du nach der Sicherung gelöscht oder deaktiviert hast. Wenn nicht festgestellt werden kann, was sich seit der Sicherung geändert hat, wird die Wiederherstellung abgebrochen. Der Grund wird angezeigt und es wird nichts geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin abgebrochen wird, werden alle vorgenommenen Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall wird dir mitgeteilt, dass du den Datenordner beiseitelegen und die Wiederherstellung erneut starten sollst.

Um trotzdem wiederherzustellen, füge `--restricted` hinzu. Alles, worauf weiterhin vertraut werden kann, wird angewendet. Einige Dinge, die du seitdem gelöscht hast, könnten jedoch zurückkommen. Deshalb sind verbundene KIs deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich und bei **Immer** fragt eine Fleet zuerst nach deiner Zustimmung. Kurze Fakten werden auf **Nie** gesetzt.

Auch alles, was du teilst, ist deaktiviert: das Teilen über Team Graph, das Network, die Arbeit im zweiten Gehirn, was andere Machines abfragen dürfen, die Suche nach beruflichen Kontakten und das Teilen dessen, wonach in der Hilfe gefragt wird. Es wird nichts gelöscht und **Ausführen** bleibt so eingestellt, wie du es festgelegt hast. Was behalten oder deaktiviert wurde, ist unter **Sicherung** nach Name aufgeführt: jeweils **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit Passphrase funktioniert ebenfalls: Bewahre ihn auf einem anderen Datenträger auf und importiere ihn zur Wiederherstellung. Mehr dazu unter [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldedaten und teilt weniger. Dein gesamter Verlauf bleibt erhalten, wie bei Standard. Admins einer Work Fleet können die Fleet auf Vorsichtig einstellen. Mehr dazu unter [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft und einen Authenticator-Code.

Neues Gerät und Passkey auf deinem Handy? Tippe auf **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Anschließend kannst du einen Passkey für das neue Gerät hinzufügen.

Du hast dein Handy nicht dabei? Öffne **Handy nicht dabei? Link per E-Mail erhalten** und tippe auf **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmal, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät über Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde erhalten. Jedes Mal, wenn auf diese Weise ein Passkey hinzugefügt wird, bekommst du eine E-Mail.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Mehr dazu unter [Verbindungen](connections.md).

## Hilfe

Die Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine gesendet, niemals deine Worte. Mehr dazu unter [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen und nicht sehen können und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Auftragsverarbeitungsbedingungen](/dpa).
- Eine Sicherheitslücke gefunden? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
