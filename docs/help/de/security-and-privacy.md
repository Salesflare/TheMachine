---
title: Sicherheit und Datenschutz
area: security
summary: Deine eigene private Machine, verschlüsselt gespeicherte E-Mails und nichts wird ohne dein OK gesendet. Das Wichtigste kurz erklärt, mit Links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6d80872ee32156bc
---
## Kurz gesagt

- Deine eigene Machine: Eine gehostete Machine läuft allein für dich in der EU-Cloud und wird nie geteilt. Oder du betreibst sie auf deinem eigenen Computer.
- Wir lesen deine E-Mails nicht: Nachrichten werden verschlüsselt gespeichert und unsere Support-Tools können sie nicht öffnen.
- Ohne dein OK wird nichts gesendet: Die Machine liest und entwirft Nachrichten, du entscheidest, was rausgeht. Siehe [Ausführen](do-it.md).
- Keine Nutzung zum Trainieren von KI: Wir haben keine eigene KI. Dein Anbieter arbeitet unter deinem Konto und seinen Bedingungen.
- Erkenntnisse fürs Team, sofern du sie nicht deaktivierst: Von Zeit zu Zeit werden ein paar allgemeine Tipps geteilt, nichts Persönliches. Du prüfst sie, bevor sie geteilt werden. Siehe [Erkenntnisse teilen](share-learnings.md).
- Fehlerberichte, sofern du sie nicht deaktivierst: Wenn etwas schiefläuft, werden die Art des Fehlers und die Stelle im Code erfasst. Niemals deine Nachrichten, Namen oder Adressen. Siehe [Fehlerberichte](error-reports.md).
- Nutzungszahlen bei einer gehosteten Machine: tägliche Zählwerte zu deinen Aktivitäten (z. B. geöffnete Aufgaben oder gesendete E-Mails), niemals deren Inhalte, die Uhrzeit deiner letzten Nutzung von The Machine und deiner letzten Bearbeitung einer Aufgabe sowie die Ladezeit deines Dashboards (nur Ladezeiten, unterschieden nach Handy oder Computer und App oder Browser).
- Mitnehmen oder löschen: Exportiere alles unter **Einstellungen** › **Allgemein** oder lösche deine Machine samt Sicherungen mit einem Klick. Siehe [Kündigen oder löschen](cancel-and-delete.md).
- Unser Zugriff wird protokolliert: Jedes Mal, wenn unser Team den Bericht oder die Protokolle deiner gehosteten Machine liest. Inhaber und Admins einer Fleet sehen das unter **Aktivität**. Siehe [Fleets](fleet.md).

## Sicherungen

Eine gehostete Machine sichert deine Daten jede Nacht. Die Sicherung wird auf deiner Machine verschlüsselt, bevor sie diese verlässt, und in Microsoft Azure in den Niederlanden (EU) gespeichert. Die letzten 7 täglichen, 4 wöchentlichen und 3 monatlichen Sicherungen bleiben erhalten, also etwa 3 Monate lang. Beim Löschen deiner Machine werden sie ebenfalls gelöscht.

Können wir sie öffnen? Ja, um eine ausgefallene Machine wiederherzustellen: Wir verwahren den Schlüssel getrennt von den Sicherungen. Die Nachrichten in einer Sicherung werden zusätzlich mit einem zweiten Schlüssel verschlüsselt. Auch diesen Schlüssel verwahren wir versiegelt. Er befindet sich nie in der Sicherung.

Wenn du selbst einen Schlüssel aufbewahren möchtest, nutze **Wiederherstellungsschlüssel erstellen** unter **Sicherung** in **Einstellungen** › **Allgemein** › **Exportieren**. Er wird auf deiner Machine erstellt und nur einmal angezeigt, sodass wir ihn nie sehen. Ab der nächsten Nacht kannst du damit deine Sicherung und die darin enthaltenen Nachrichten ohne uns öffnen.

Bei der Wiederherstellung einer gehosteten Machine bleibt außerdem alles gelöscht oder deaktiviert, was du nach der Sicherung gelöscht oder deaktiviert hast. Deine Machine speichert dazu neben den Sicherungen eine kurze Aufzeichnung ohne Inhalte. Bei der Wiederherstellung wird sie angewendet, bevor deine Machine startet.

Diese Aufzeichnung erfasst nicht die letzten 30 Minuten vor dem Verlust eines Servers, eine eingeschränkte Wiederherstellung (die der Support auswählt, wenn die Aufzeichnung nicht vollständig genutzt werden kann) oder Verbindungen, die nach einem Schlüsselwechsel entfernt wurden.

Sicherungen sind ein Sicherheitsnetz. Bewahre deshalb selbst eine Kopie von allem auf, was du nicht verlieren möchtest: **Alles** unter **Einstellungen** › **Allgemein** › **Exportieren**. Siehe [Auf einen anderen Computer übertragen](moving.md).

Auf deinem eigenen Computer kannst du **Sicherung** unter **Einstellungen** › **Allgemein** › **Exportieren** aktivieren. Jede Nacht wird eine verschlüsselte Kopie auf einen anderen Datenträger oder einen Server deiner Wahl gespeichert. Wir haben keine Kopie. Ein Wiederherstellungsschlüssel wird dir einmal angezeigt: Drucke ihn aus oder speichere ihn getrennt von diesem Computer. Ohne ihn lässt sich die Sicherung nicht öffnen.

Neue Wiederherstellungsschlüssel bestehen aus 14 Vierergruppen. Vorhandene Schlüssel mit neun Gruppen funktionieren weiterhin.

Bei einer Wiederherstellung werden niemals Inhalte zurückgeholt, die du nach der Sicherung gelöscht oder deaktiviert hast. Wenn nicht feststellbar ist, was sich seit der Sicherung geändert hat, wird der Vorgang abgebrochen. Du erfährst warum, und es wird nichts geändert. Schlägt die Wiederherstellung fehl oder wird sie mittendrin abgebrochen, werden alle bis dahin vorgenommenen Änderungen rückgängig gemacht. Nach einem Absturz oder Stromausfall weist die Wiederherstellung darauf hin: Verschiebe den Datenordner an einen anderen Ort und starte die Wiederherstellung erneut.

Um trotzdem wiederherzustellen, füge `--restricted` hinzu. Alles, was sich noch verlässlich wiederherstellen lässt, wird übernommen. Dabei können einige Dinge zurückkommen, die du inzwischen gelöscht hast. Deshalb sind verbundene KIs deaktiviert, Nachfassnachrichten und Erkenntnisse warten auf dich, und eine Fleet mit **Immer** fragt dich zuerst (kurze Fakten werden unter **Nie** abgelegt).

Auch alles, was du teilst, ist deaktiviert: das Teilen im Team Graph, das Network, Arbeit im Second Brain, Fragen anderer Machines, die Suche nach beruflichen Kontakten und das Teilen der an die Hilfe gestellten Fragen. Nichts wird gelöscht, und „**Ausführen**“ bleibt so eingestellt, wie du es festgelegt hast. Unter **Sicherung** ist für jeden Eintrag aufgeführt, ob er beibehalten oder deaktiviert wurde: **Behalten** oder **Zurücklegen**.

Ein Export von **Alles** mit einer Passphrase funktioniert ebenfalls: Bewahre ihn auf einem anderen Datenträger auf und importiere ihn zur Wiederherstellung. Siehe [Erste Schritte](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Sicherheitsstufen

**Standard** behält die aktuellen Standardeinstellungen bei. **Vorsichtig** zeigt keine Texte in Benachrichtigungen an, speichert keine Anmeldedaten und teilt weniger. Der gesamte Verlauf bleibt erhalten, wie bei **Standard**. Admins einer Work Fleet können die Fleet auf **Vorsichtig** einstellen. Siehe [Sicherheitsstufen](security-levels.md).

## Anmeldung

Für ein gehostetes Dashboard brauchst du einen Passkey oder die Anmeldung mit Google oder Microsoft plus einen Authentifizierungscode.

Neues Gerät, Passkey auf deinem Handy? Tippe auf **Passkey verwenden**, wähle im geöffneten Fenster dein Handy aus und scanne den Code. Danach kannst du einen Passkey für das neue Gerät hinzufügen.

Handy gerade nicht dabei? Öffne **Kein Handy dabei? E-Mail-Link anfordern** und tippe auf **Link per E-Mail senden**. Öffne den Link auf dem neuen Gerät, um dort einen Passkey hinzuzufügen. Der Link funktioniert einmalig, 15 Minuten lang und erst, nachdem du dich auf diesem Gerät mit Google oder Microsoft angemeldet hast. Du kannst höchstens 3 Links pro Stunde anfordern. Jedes Mal, wenn auf diese Weise ein Passkey hinzugefügt wird, erhältst du eine E-Mail.

## Verbindungen

Im Artikel zu jeder Verbindung steht, was sie liest und was sie senden kann. Du kannst jede Verbindung jederzeit trennen. Siehe [Verbindungen](connections.md).

## Hilfe

Die Hilfe läuft auf deiner eigenen Machine und kann deine Daten nicht sehen. Nur das Thema jeder Frage geht an das Team von The Machine, niemals deine Worte. Siehe [Hilfe fragen](help-chat.md#what-the-team-sees).

## Mehr

- [Sicherheit](/security): wie sie aufgebaut ist, was unser Team sehen kann und was nicht und wie wir nach Sicherheitslücken suchen.
- [Datenschutzhinweis](/privacy) und [Auftragsverarbeitungsbedingungen](/dpa).
- Eine Sicherheitslücke entdeckt? Siehe die [Sicherheitsrichtlinie](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
