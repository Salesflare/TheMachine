---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein OK gesendet. Kurz erklärt, mit Links.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3d4997d33addc7e1
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird mit niemandem geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Die Machine liest und entwirft Nachrichten. Du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir trainieren keine KI-Modelle. Dein Anbieter arbeitet über dein Konto und nach seinen Nutzungsbedingungen. Wenn du **Enthaltene KI** auswählst, läuft sie auf Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.
- Erkenntnisse fürs Team, wenn du sie nicht ausschaltest: Ab und zu werden ein paar allgemeine Tipps erstellt, ohne persönliche Angaben, und vor dem Teilen überprüft. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, wenn du sie nicht ausschaltest: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen einer gehosteten Machine: tägliche Zahlen dazu, was du getan hast (etwa geöffnete Aufgaben oder gesendete E-Mails), aber niemals zu deren Inhalt. Dazu gehören die Uhrzeit, zu der du The Machine zuletzt genutzt und zuletzt eine Aufgabe bearbeitet hast, wie schnell dein Dashboard lädt (nur Ladezeiten, auf dem Handy oder Computer, in der App oder im Browser) und wie schnell deine Machine selbst arbeitet (ein paar Zahlen pro Tag: wie oft und wie lange, und nur ungefähr, ob sie wenige oder viele Nachrichten enthält). Außerdem werden die Namen von Einstellungen übermittelt, die von der Standardeinstellung abweichen, aber niemals, was du eingegeben oder ausgewählt hast. Bei einem Ein/Aus-Schalter zeigt der Name, ob er ein- oder ausgeschaltet ist. Wir speichern nur die jeweils neueste Liste.
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem Klick. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir haben den Schlüssel, getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel haben wir. Er ist versiegelt und befindet sich nie in der Sicherung.

Wenn du zusätzlich selbst einen Schlüssel aufbewahren möchtest, wähle **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt. Wir sehen ihn also nie. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleiben auch Dinge gelöscht oder ausgeschaltet, die du nach der Sicherung entfernt oder deaktiviert hast. Deine Machine speichert dazu neben den Sicherungen eine kurze Liste ohne Inhalte. Bei der Wiederherstellung wird sie angewendet, bevor deine Machine startet.

Diese Liste erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn die Liste nicht vollständig angewendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren darfst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Auf deinem eigenen Computer kannst du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** aktivieren. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Laufwerk oder einem Server deiner Wahl gespeichert. Wir haben keine Kopie. Du siehst einen Wiederherstellungsschlüssel einmalig. Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Wenn eine Sicherung fehlschlägt, zum Beispiel weil das Laufwerk nicht angeschlossen ist, wird es ein paar Stunden später erneut versucht. Wenn drei Tage lang keine Sicherung erstellt wurde, erhältst du eine Aufgabe mit dem Titel **Deine Sicherung braucht deine Aufmerksamkeit.** und dem Grund dafür.

Neue Wiederherstellungsschlüssel bestehen aus 14 Gruppen mit je vier Zeichen. Bestehende Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung werden niemals Dinge zurückgeholt, die du nach der Sicherung gelöscht oder ausgeschaltet hast. Wenn nicht festgestellt werden kann, was sich seit der Sicherung geändert hat, wird der Vorgang angehalten. Du erfährst warum und es wird nichts geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin angehalten wird, werden alle vorgenommenen Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall wirst du darüber informiert: Verschiebe den Datenordner und starte die Wiederherstellung dann erneut.

Um trotzdem wiederherzustellen, füge `--restricted` hinzu. Alles, was sich noch sicher zuordnen lässt, wird angewendet. Dabei können einige Dinge zurückkommen, die du seitdem gelöscht hast. Deshalb werden verbundene KIs ausgeschaltet, Nachfassnachrichten und Erkenntnisse warten auf dich, und bei **Immer** in einer Fleet wirst du zuerst gefragt (kurze Fakten werden auf **Nie** gesetzt).

Auch alles, was für dich freigegeben wird, ist ausgeschaltet: das Teilen über Team Graph, das Network, die Arbeit im Second Brain, was andere Machines fragen dürfen, die Suche nach beruflichen Kontakten und das Teilen der Fragen an Help. Es wird nichts gelöscht, und „Ausführen“ bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** wird für jedes Element anhand des Namens angezeigt, ob es behalten oder ausgeschaltet wurde: **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Speichere ihn auf einem anderen Laufwerk und importiere ihn, um die Daten wiederherzustellen. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldedaten und teilt weniger. Der gesamte Verlauf bleibt erhalten, genau wie bei Standard. Admins einer Work Fleet können die Fleet auf Vorsichtig setzen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmelden

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung über Google oder Microsoft sowie einen Authenticator-Code.

Neues Gerät und Passkey auf deinem Handy? Drücke **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Du hast dein Handy nicht dabei? Öffne **Du hast dein Handy nicht dabei? E-Mail-Link erhalten** und drücke **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link kann einmal verwendet werden und ist 15 Minuten lang gültig. Außerdem funktioniert er nur, nachdem du dich auf diesem Gerät über Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde anfordern. Jedes Mal, wenn auf diese Weise ein Passkey hinzugefügt wird, erhältst du eine E-Mail.

Authenticator-App verloren? Melde dich über Google oder Microsoft an. Öffne auf der Seite, auf der du nach deinem Code gefragt wirst, **Authenticator-App verloren?** und drücke **Link per E-Mail senden**. Der Link funktioniert genauso. Deine alte Authenticator-App funktioniert weiter, bis du auf deiner Kontoseite unter **Sicherheit** auf **Authenticator-App entfernen** drückst.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Help

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage geht an das Team von The Machine, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie sie aufgebaut ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Vereinbarung zur Datenverarbeitung](/dpa).
- Sicherheitsproblem gefunden? Siehe die [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
