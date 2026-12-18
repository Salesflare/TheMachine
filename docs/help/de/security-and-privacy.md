---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts, was ohne dein OK gesendet wird. Das Wichtigste in Kürze, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft in der EU-Cloud, nur für dich und niemals gemeinsam mit anderen. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Die Machine liest und entwirft, aber du entscheidest, was rausgeht. Mehr dazu unter [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir trainieren keine KI-Modelle. Dein Anbieter arbeitet mit deinem Konto und nach seinen Bedingungen. Wenn du die enthaltene KI auswählst, läuft sie in der EU auf Microsoft Azure OpenAI.
- Erkenntnisse fürs Team, außer du schaltest sie aus: Ab und zu werden ein paar allgemeine Tipps geteilt, nichts Persönliches. Du kannst sie prüfen, bevor sie geteilt werden. Mehr dazu unter [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, außer du schaltest sie aus: Wenn etwas nicht funktioniert, enthalten sie die Art des Fehlers und die Stelle im Code. Niemals deine Nachrichten, Namen oder Adressen. Mehr dazu unter [Fehlerberichte](error-reports.md).
- Nutzungszahlen für eine gehostete Machine: tägliche Zahlen dazu, was du getan hast, zum Beispiel geöffnete Aufgaben oder gesendete E-Mails. Niemals deren Inhalt. Außerdem werden die Uhrzeit deiner letzten Nutzung von The Machine und deiner zuletzt bearbeiteten Aufgabe erfasst sowie die Ladezeit deines Dashboards, auf dem Handy oder Computer, in der App oder im Browser.
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem Button. Mehr dazu unter [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Mehr dazu unter [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie sie verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also ungefähr 3 Monate. Sie werden gelöscht, wenn deine Machine gelöscht wird.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir verwahren den Schlüssel getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt, den wir ebenfalls verwahren. Er ist versiegelt und befindet sich niemals in der Sicherung.

Wenn du zusätzlich einen eigenen Schlüssel aufbewahren möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Der Schlüssel wird auf deiner Machine erstellt und nur einmal angezeigt. Wir sehen ihn also nie. Ab dieser Nacht kannst du damit deine Sicherung und ihre Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch alle Änderungen erhalten, mit denen du nach der Sicherung etwas gelöscht oder ausgeschaltet hast. Deine Machine speichert neben den Sicherungen einen kurzen Eintrag dazu, ohne Inhalte. Bei der Wiederherstellung wird dieser Eintrag angewendet, bevor deine Machine startet.

Dieser Eintrag erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn der Eintrag nicht vollständig verwendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren möchtest: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Mehr dazu unter [Auf einen anderen Computer übertragen](moving.md).

Auf deinem eigenen Computer schaltest du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** ein. Jede Nacht wird eine verschlüsselte Kopie auf eine andere Festplatte oder einen Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Druck ihn aus oder speichere ihn außerhalb dieses Computers. Ohne ihn lässt sich die Sicherung nicht öffnen.

Neue Wiederherstellungsschlüssel bestehen aus 14 Gruppen mit je vier Zeichen. Vorhandene Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung werden keine Daten zurückgebracht, die du nach der Sicherung gelöscht oder ausgeschaltet hast. Wenn nicht klar ist, was sich seit der Sicherung geändert hat, wird die Wiederherstellung abgebrochen. Du erfährst den Grund und nichts wird geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin abgebrochen wird, wird alles rückgängig gemacht, was sie angewendet hat. Nach einem Absturz oder Stromausfall weist dich die Wiederherstellung darauf hin: Verschiebe den Datenordner an einen anderen Ort und starte die Wiederherstellung erneut.

Um die Wiederherstellung trotzdem durchzuführen, füge `--restricted` hinzu. Alles, was noch als vertrauenswürdig gilt, wird angewendet. Dabei können einige Daten zurückkommen, die du seitdem gelöscht hast. Verbundene KIs sind deshalb ausgeschaltet, Nachfassnachrichten und Erkenntnisse warten auf dich und eine Fleet mit **Immer** fragt dich zuerst (kurze Fakten gehen zu **Nie**).

Auch das Teilen für dich ist ausgeschaltet: das Teilen im Team Graph, das Network, Arbeiten im zweiten Gehirn, wonach andere Machines fragen dürfen, die Suche nach beruflichen Kontakten und das Teilen der Themen, zu denen Help befragt wird. Es wird nichts gelöscht und **Ausführen** bleibt so eingestellt, wie du es festgelegt hast. Was beibehalten oder zurückgelegt wurde, ist unter **Sicherung** einzeln aufgeführt: für jeden Eintrag **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einer anderen Festplatte auf und importiere ihn, um die Daten wiederherzustellen. Mehr dazu unter [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldungen und teilt weniger. Dein gesamter Verlauf bleibt erhalten, wie bei Standard. Admins einer Work Fleet können die Fleet auf Vorsichtig setzen. Mehr dazu unter [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung mit Google oder Microsoft und einen Authenticator-Code.

Neues Gerät, Passkey auf deinem Handy? Drück auf **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Anschließend kannst du einen Passkey für das neue Gerät hinzufügen.

Du hast dein Handy nicht dabei? Öffne **Handy nicht dabei? E-Mail-Link anfordern** und drück auf **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmal, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät bei Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde erhalten. Jedes Mal, wenn auf diesem Weg ein Passkey hinzugefügt wird, bekommst du eine E-Mail.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Mehr dazu unter [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage geht an das Team von The Machine, niemals deine Worte. Mehr dazu unter [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie sie aufgebaut ist, was unsere Mitarbeitenden sehen und nicht sehen können und wie wir nach Sicherheitsproblemen suchen.
- [Datenschutzhinweis](/privacy) und [Bedingungen zur Datenverarbeitung](/dpa).
- Eine Sicherheitslücke gefunden? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
