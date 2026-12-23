---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte E-Mails und nichts wird ohne dein OK versendet. Kurz erklärt, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## Kurz zusammengefasst

- Deine eigene Machine: Eine gehostete Machine läuft nur für dich in der EU-Cloud und wird nie mit anderen geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unser Support kann sie nicht öffnen.
- Ohne dein OK wird nichts versendet: Die Machine liest und erstellt Entwürfe. Du entscheidest, was rausgeht. Mehr dazu unter [Ausführen](do-it.md).
- Deine Daten werden nicht zum Trainieren von KI verwendet: Wir trainieren keine KI-Modelle. Dein Anbieter arbeitet mit deinem Konto und unter seinen Bedingungen. Wenn du Included AI auswählst, läuft es auf Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden.
- Erkenntnisse für dein Team, sofern du sie nicht deaktivierst: Ab und zu werden ein paar allgemeine Tipps erstellt, keine persönlichen Informationen. Du prüfst sie, bevor sie weitergegeben werden. Mehr dazu unter [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Mehr dazu unter [Fehlerberichte](error-reports.md).
- Nutzungszahlen auf einer gehosteten Machine: tägliche Zählungen deiner Aktivitäten (zum Beispiel geöffnete Aufgaben oder versendete E-Mails), niemals deren Inhalte; die Uhrzeit, zu der du The Machine zuletzt genutzt und zuletzt eine Aufgabe bearbeitet hast; wie schnell dein Dashboard geladen wird (nur Ladezeiten, nach Handy oder Computer sowie App oder Browser); und wie schnell die Machine ihre eigenen Aufgaben erledigt (ein paar Zahlen pro Tag: wie oft und wie lange, und nur grob, ob sie wenige oder viele Nachrichten verarbeitet).
- Nimm deine Daten mit oder lösche sie: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine und ihre Sicherungen mit einem Klick. Mehr dazu unter [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine aufruft. Inhaber und Admins einer Fleet sehen die Einträge unter **Aktivität**. Mehr dazu unter [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also insgesamt etwa 3 Monate. Wenn deine Machine gelöscht wird, werden auch sie gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir verwahren den Schlüssel getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt, den wir ebenfalls verwahren. Er ist versiegelt und befindet sich nie in der Sicherung.

Wenn du selbst auch einen Schlüssel verwahren möchtest, verwende **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab dieser Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine wird auch weiterhin berücksichtigt, was du nach der Sicherung gelöscht oder deaktiviert hast. Deine Machine speichert dazu neben den Sicherungen einen kurzen Eintrag ohne Inhalte. Bei der Wiederherstellung wird er angewendet, bevor deine Machine startet.

Dieser Eintrag deckt nicht die letzten 30 Minuten vor dem Ausfall eines Servers ab, keine eingeschränkte Wiederherstellung (die der Support auswählt, wenn der Eintrag nicht vollständig angewendet werden kann) und keine Verbindungen, die nach einer Schlüsseländerung entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb eine eigene Kopie von allem auf, was du nicht verlieren möchtest: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Mehr dazu unter [Auf einen anderen Computer übertragen](moving.md).

Auf deinem eigenen Computer aktiviere **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren**. Jede Nacht wird eine verschlüsselte Kopie auf einem anderen Datenträger oder einem Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt. Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Wenn eine Sicherung in einer Nacht fehlschlägt, zum Beispiel weil der Datenträger nicht angeschlossen ist, wird es ein paar Stunden später erneut versucht. Nach drei Tagen ohne Sicherung erhältst du eine Aufgabe mit dem Titel **Deine Sicherung braucht deine Aufmerksamkeit.**, in der der Grund steht.

Neue Wiederherstellungsschlüssel bestehen aus 14 Gruppen mit jeweils vier Zeichen. Bestehende Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung werden gelöschte oder deaktivierte Inhalte nicht wiederhergestellt, wenn du sie nach der Sicherung gelöscht oder deaktiviert hast. Wenn nicht festgestellt werden kann, was sich seit der Sicherung geändert hat, wird die Wiederherstellung abgebrochen. Der Grund wird angezeigt und es wird nichts geändert. Wenn die Wiederherstellung fehlschlägt oder mittendrin abgebrochen wird, werden alle Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall wird dir mitgeteilt, dass du den Datenordner an einen anderen Ort verschieben und die Wiederherstellung dann erneut starten sollst.

Um trotzdem wiederherzustellen, füge `--restricted` hinzu. Alles, was weiterhin als vertrauenswürdig gilt, wird angewendet. Es kann aber sein, dass manche seitdem gelöschten Inhalte zurückkommen. Deshalb werden verbundene KIs deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich, und bei einer Fleet fragt dich **Immer** zuerst (kurze Fakten kommen unter **Nie**).

Auch alle Freigaben für dich werden deaktiviert: die Freigabe von Team Graph, das Network, Arbeiten im zweiten Gehirn, Fragen anderer Machines, die Suche nach Arbeitskontakten und die Freigabe der Fragen an Help. Es wird nichts gelöscht und „Ausführen“ bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** wird für jedes Element nach Namen aufgelistet, was beibehalten oder deaktiviert wurde: **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einem anderen Datenträger auf und importiere ihn, um die Daten wiederherzustellen. Mehr dazu unter [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die heutigen Standardeinstellungen bei. **Vorsichtig** zeigt keinen Text in Benachrichtigungen an, speichert keine Anmeldedaten und gibt weniger weiter. Dein gesamter Verlauf bleibt erhalten, wie bei Standard. Der Admin einer Work Fleet kann die Fleet auf Vorsichtig einstellen. Mehr dazu unter [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder eine Anmeldung mit Google oder Microsoft und einen Authenticator-Code.

Neues Gerät und Passkey auf deinem Handy? Drücke **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Du hast dein Handy nicht dabei? Öffne **Kein Handy dabei? E-Mail-Link anfordern** und drücke **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmal, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät mit Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde erhalten. Jedes Mal, wenn auf diesem Weg ein Passkey hinzugefügt wird, erhältst du eine E-Mail.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Mehr dazu unter [Verbindungen](connections.md).

## Hilfe

Help läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage wird an das Team von The Machine gesendet, niemals deine Worte. Mehr dazu unter [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie die Sicherheit umgesetzt ist, was unsere Mitarbeitenden sehen können und was nicht und wie wir nach Problemen suchen.
- [Datenschutzhinweis](/privacy) und [Bedingungen zur Datenverarbeitung](/dpa).
- Eine Sicherheitslücke gefunden? Lies unsere [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
