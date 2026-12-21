---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe von deinem Android-Handy über die The Machine App. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## Was sie liest

Benachrichtigungen von deinem Android-Handy über die The Machine App. Einmalcodes bleiben außen vor, ebenso laufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, etwa Gmail, Slack oder Signal, bleiben außen vor, solange die Verbindung funktioniert. Anrufe, Erinnerungen und Ereignisse aus diesen Apps kommen trotzdem durch.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, bleiben nur Benachrichtigungen des verbundenen Kontos außen vor, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder bei Problemen kommen sie durch. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Hinweise. Sie bleiben erhalten, werden aber nie auf Aufgaben geprüft und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps kommen immer durch. Dazu gehören WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar, denn ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App bleiben WhatsApp, Telegram, Signal und Discord außen vor.

Neue Nachrichtenbenachrichtigungen von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe, mit Nummer und Land, ob der Anrufer die Nummer unterdrückt hat, dem vom Handy angezeigten Kontaktnamen, der Uhrzeit, der Dauer und der Anruf-App, falls es nicht die Telefon-App des Handys ist.

Anrufe haben eine eigene Verbindung, unabhängig von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, wohin die Daten gehen. Anschließend fragt Android nach dem Zugriff auf Anruflisten. Bei einem Handy, das nur Anrufe sendet, werden die Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie zu aktivieren.

Zuerst werden die letzten 30 Tage erfasst, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden anhand ihrer Nummer Personen zugeordnet. Sie gehen nur an deine Machine, nie an das Network.

Anrufe erscheinen auf der Karte deines Handys unter **Verbindungen**, getrennt von den Benachrichtigungen. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. **Aufgabe öffnen** öffnet die Karte. Wenn du den Zugriff auf Anruflisten deaktivierst, steht dort „Verbunden“ nicht mehr, sobald sich das Handy das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf Anruflisten oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden dann bei ihrem Eingang erfasst. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Siehe [Wear OS-App für die Uhr](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen „Forward Notification Events“, damit Benachrichtigungen bei ihrem Eingang erfasst werden und nicht nur bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android und tippe neben dem Handy auf **Entfernen**. Es sendet sofort nichts mehr, und auch noch nicht gelesene Daten, die es gesendet hat, werden entfernt. Bereits erfasste Daten bleiben erhalten. Um es erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, kannst du mit **Erneut versuchen** die Einrichtung neu starten.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Bei einem Handy, das über die OpenClaw App gekoppelt ist: Öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android und **Details**, anschließend **Trennen**. Alle Handys beenden die Übertragung.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App, oder hebe die Kopplung des Handys in der OpenClaw App auf. Für Anrufe deaktivierst du den Zugriff der The Machine App auf Anruflisten.
