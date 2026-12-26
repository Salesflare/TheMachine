---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte Mails und nichts wird ohne dein Okay verschickt. Das Wichtigste kurz zusammengefasst, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## Kurz zusammengefasst

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Nichts wird ohne dein Okay verschickt: Die Machine liest und erstellt Entwürfe. Du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir trainieren keine KI-Modelle. Dein Anbieter arbeitet mit deinem Konto und gemäß seinen Nutzungsbedingungen. Wenn du Included AI auswählst, läuft es auf Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.
- Erkenntnisse für das Team, sofern du sie nicht deaktivierst: Ab und zu ein paar allgemeine Tipps, nichts Persönliches. Sie werden geprüft, bevor sie weitergegeben werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefgeht, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zahlen zu deinen Aktionen, etwa geöffneten Aufgaben oder gesendeten E-Mails, niemals zu deren Inhalt. Außerdem werden die Uhrzeit deiner letzten Nutzung von The Machine und der letzten bearbeiteten Aufgabe erfasst, wie schnell dein Dashboard geöffnet wird (nur Ladezeiten, auf Handy oder Computer, in der App oder im Browser) und wie schnell deine Machine selbst arbeitet (ein paar Zahlen pro Tag: wie oft und wie lange, und nur ungefähr, ob sie wenige oder viele Nachrichten enthält).
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine samt Sicherungen mit einem Klick. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Wenn deine Machine gelöscht wird, werden auch die Sicherungen gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir verwahren den Schlüssel getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel verwahren wir versiegelt und außerhalb der Sicherung.

Wenn du auch selbst einen Schlüssel verwahren möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie zu sehen bekommen. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleibt außerdem alles gelöscht oder deaktiviert, was du nach der Sicherung gelöscht oder deaktiviert hast. Deine Machine speichert dazu neben den Sicherungen ein kurzes Protokoll ohne Inhalte. Bei der Wiederherstellung wird es angewendet, bevor deine Machine startet.

Dieses Protokoll erfasst nicht die letzten 30 Minuten, bevor ein Server verloren ging, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn das Protokoll nicht vollständig verwendet werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren kannst: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer umziehen](moving.md).

Aktiviere auf deinem eigenen Computer **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Datenträger oder Server gespeichert, den du auswählst. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Wenn eine nächtliche Sicherung fehlschlägt, zum Beispiel weil der Datenträger nicht angeschlossen ist, wird sie einige Stunden später erneut versucht. Wenn drei Tage lang keine Sicherung erstellt wurde, erhältst du eine Aufgabe namens **Deine Sicherung braucht deine Aufmerksamkeit.** mit dem Grund.

Neue Wiederherstellungsschlüssel bestehen aus 14 Gruppen mit je vier Zeichen. Vorhandene Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung wird nie zurückgebracht, was du nach der Sicherung gelöscht oder deaktiviert hast. Wenn sich nicht feststellen lässt, was sich seit der Sicherung geändert hat, wird der Vorgang abgebrochen. Du erfährst den Grund und es wird nichts geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin abgebrochen wird, werden alle vorgenommenen Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall wird dir mitgeteilt, dass du den Datenordner verschieben und die Wiederherstellung erneut starten sollst.

Um die Wiederherstellung trotzdem fortzusetzen, füge `--restricted` hinzu. Alles, was noch zuverlässig festgestellt werden kann, wird angewendet. Dabei könnten einige Dinge zurückkommen, die du seitdem gelöscht hast. Deshalb sind verbundene KIs deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich und eine Fleet fragt bei **Immer** zuerst nach (kurze Fakten werden auf **Nie** gesetzt).

Auch alle Freigaben sind deaktiviert: die Freigabe für Team Graph, das Network, Arbeiten im zweiten Gehirn, wonach andere Machines fragen dürfen, die Suche nach beruflichen Kontakten und die Freigabe der Fragen an Help. Es wird nichts gelöscht und Ausführen bleibt so eingestellt, wie du es festgelegt hast. Was beibehalten oder zurückgesetzt wurde, ist unter **Sicherung** namentlich aufgeführt: **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Speichere ihn auf einem anderen Datenträger und importiere ihn, um die Daten wiederherzustellen. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keine Texte in Benachrichtigungen an, speichert keine Anmeldedaten und gibt weniger frei. Dein gesamter Verlauf bleibt erhalten, wie bei Standard. Admins einer Work Fleet können die Fleet auf Vorsichtig einstellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung bei Google oder Microsoft plus einen Authenticator-Code.

Neues Gerät und Passkey auf deinem Handy? Tippe auf **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Du hast dein Handy nicht dabei? Öffne **Kein Handy dabei? E-Mail-Link anfordern** und tippe auf **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmal, 15 Minuten lang und nur, nachdem du dich auf diesem Gerät bei Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde anfordern. Jedes Mal, wenn auf diesem Weg ein Passkey hinzugefügt wird, erhältst du eine E-Mail.

Authenticator-App verloren? Melde dich bei Google oder Microsoft an. Öffne auf der Seite, auf der nach deinem Code gefragt wird, **Authenticator-App verloren?** und tippe auf **Link per E-Mail senden**. Der Link funktioniert genauso. Deine alte Authenticator-App funktioniert weiter, bis du auf deiner Kontoseite unter **Sicherheit** auf **Authenticator-App entfernen** tippst.

## Verbindungen

Im Artikel zu jeder Verbindung erfährst du, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine weitergegeben, niemals der genaue Wortlaut. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie sie aufgebaut ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Bedingungen zur Datenverarbeitung](/dpa).
- Sicherheitsproblem entdeckt? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
