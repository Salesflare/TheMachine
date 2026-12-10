---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte E-Mails und nichts wird ohne dein OK versendet. Das Wichtigste in Kürze, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: a66fc66804b48b27
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts versendet: Die Machine liest und entwirft Nachrichten, aber du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir haben keine eigene KI. Dein Anbieter arbeitet mit deinem Konto und nach seinen Bedingungen.
- Erkenntnisse für dein Team, außer du schaltest sie aus: Ab und zu ein paar allgemeine Tipps, nichts Persönliches, geprüft, bevor sie geteilt werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, außer du schaltest sie aus: Wenn etwas schiefgeht, werden die Fehlerart und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast, zum Beispiel geöffnete Aufgaben oder versendete E-Mails, niemals deren Inhalt. Außerdem wird erfasst, wie schnell dein Dashboard geöffnet wird, also nur die Ladezeiten, auf Handy oder Computer, in der App oder im Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem Button. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir bewahren den Schlüssel getrennt von den Sicherungen auf. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel bewahren wir versiegelt auf. Er befindet sich niemals in der Sicherung.

Wenn du selbst auch einen Schlüssel haben möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Der Schlüssel wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab dieser Nacht kannst du damit deine Sicherung und ihre Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch Dinge gelöscht oder ausgeschaltet, die du nach der Sicherung gelöscht oder ausgeschaltet hast. Neben den Sicherungen speichert deine Machine eine kurze Aufzeichnung davon, ohne Inhalte. Bei der Wiederherstellung wird diese Aufzeichnung angewendet, bevor deine Machine startet.

Diese Aufzeichnung umfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support wählt, wenn die Aufzeichnung nicht vollständig angewendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren möchtest: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer übertragen](moving.md).

Auf deinem eigenen Computer schaltest du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** ein. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Datenträger oder Server gespeichert, den du auswählst. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne den Schlüssel kann die Sicherung nicht geöffnet werden.

Neue Wiederherstellungsschlüssel bestehen aus 14 Gruppen mit je vier Zeichen. Vorhandene Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung werden Dinge, die du nach der Sicherung gelöscht oder ausgeschaltet hast, nicht wiederhergestellt. Wenn nicht ermittelt werden kann, was sich nach der Sicherung geändert hat, wird der Vorgang abgebrochen. Du erfährst warum, und es wird nichts geändert. Schlägt die Wiederherstellung fehl oder wird sie mittendrin abgebrochen, werden alle Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall weist die Wiederherstellung darauf hin: Verschiebe den Datenordner und starte die Wiederherstellung dann erneut.

Um die Wiederherstellung trotzdem fortzusetzen, füge `--restricted` hinzu. Alles, dem weiterhin vertraut werden kann, wird angewendet. Einige Dinge, die du seit der Sicherung gelöscht hast, könnten zurückkommen. Deshalb sind verbundene KIs ausgeschaltet, Nachfassnachrichten und Erkenntnisse warten auf dich und bei **Immer** fragt eine Fleet zuerst nach deiner Zustimmung (kurze Fakten werden auf **Nie** gesetzt).

Auch alles, was für dich geteilt wird, ist ausgeschaltet: das Teilen im Team Graph, das Network, Work im zweiten Gehirn, was andere Machines anfragen dürfen, die Suche nach Arbeitskontakten und das Teilen dessen, wonach Help gefragt wird. Es wird nichts gelöscht, und Ausführen bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** ist für jedes Element namentlich aufgeführt, ob es beibehalten oder ausgeschaltet wurde: **Behalten** oder **Zurücklegen**.

Du kannst auch einen Export von **Alles** mit einer Passphrase verwenden: Bewahre ihn auf einem anderen Datenträger auf und importiere ihn zur Wiederherstellung. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keine Texte in Benachrichtigungen an, speichert keine Anmeldungen und teilt weniger. Der gesamte Verlauf bleibt erhalten, wie bei Standard. Der Admin einer Work Fleet kann die Fleet auf Vorsichtig einstellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung mit Google oder Microsoft sowie einen Authentifizierungscode.

Neues Gerät und Passkey auf deinem Handy? Drücke auf **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Handy nicht dabei? Öffne **Handy nicht dabei? E-Mail-Link anfordern** und drücke auf **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmalig, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät mit Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde anfordern und erhältst jedes Mal eine E-Mail, wenn auf diese Weise ein Passkey hinzugefügt wird.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine gesendet, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen und nicht sehen können und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Bedingungen zur Datenverarbeitung](/dpa).
- Sicherheitslücke entdeckt? Siehe die [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
