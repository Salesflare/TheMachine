---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die App von The Machine. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die App von The Machine. Einmalcodes werden nicht weitergeleitet, ebenso wenig laufende Benachrichtigungen wie die von Musik-Apps. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, werden nicht weitergeleitet, zum Beispiel von Gmail, Slack oder Signal, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps werden weiterhin übermittelt.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht weitergeleitet, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder bei einem Problem damit werden sie übermittelt. Benachrichtigungen, die bereits eingegangen sind, bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Hinweise. Sie bleiben erhalten, werden aber nie auf Aufgaben geprüft und nie als Herkunft einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps werden immer übermittelt, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Inhalte, über die sie benachrichtigen, oder können nicht erkennen, für welches Konto eine Benachrichtigung ist. Über die OpenClaw App werden Benachrichtigungen von WhatsApp, Telegram, Signal und Discord nicht weitergeleitet.

Neue Nachrichtenbenachrichtigungen von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die App von The Machine kann auch deine Anrufe übermitteln: eingehende, ausgehende, verpasste und abgelehnte Anrufe, mit der Nummer und ihrem Land, ob der Anrufer die Nummer unterdrückt hat, dem Kontaktnamen, den dein Handy anzeigt, der Uhrzeit, der Dauer und der Anruf-App, falls es nicht die Telefon-App des Handys ist.

Anrufe haben eine eigene Verbindung, getrennt von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, wohin die Daten gehen. Anschließend fragt Android nach dem Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe übermittelt, werden die Benachrichtigungen als deaktiviert angezeigt. Deine Machine fragt dich nicht, ob du sie aktivieren möchtest.

Zuerst werden die letzten 30 Tage abgerufen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Zeitleiste und werden über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, nie an das Network.

Anrufe erscheinen auf der Handykarte unter **Verbindungen** und werden getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht **Verbunden** und der Name des Handys, solange dieses Handy seine Anrufe übermittelt. Mit **Aufgabe öffnen** wird diese Karte geöffnet. Wenn du den Zugriff auf die Anrufliste deaktivierst, steht dort nicht mehr **Verbunden**, sobald das Handy sich das nächste Mal meldet.

Um die Übermittlung zu beenden, deaktiviere den Zugriff auf die Anrufliste für die App von The Machine in den Android-Einstellungen oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, sobald du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die App von The Machine über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend **Verbunden**.

Benachrichtigungen werden dann übermittelt, sobald sie eintreffen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Namen des Handymodells und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal etwas sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen aufzunehmen. Siehe [Wear OS-App für die Uhr](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Zugriff auf Benachrichtigungen, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App die Option **Benachrichtigungsereignisse weiterleiten**, damit Benachrichtigungen eintreffen, sobald sie ankommen, und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: **Verbindungen** öffnen, Android auswählen und neben dem Handy auf **Entfernen** tippen. Die Übermittlung wird sofort beendet. Noch nicht gelesene Daten, die das Handy gesendet hat, werden ebenfalls entfernt. Bereits eingegangene Daten bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der App von The Machine auf dem Handy unter **Weitere hinzufügen** die Option **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die App von The Machine auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es sich meldet. Das dauert normalerweise ein paar Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App noch einmal auf **Benachrichtigungszugriff erlauben**.

Bei einem Handy, das über die OpenClaw App gekoppelt ist: Öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: **Verbindungen** öffnen, Android auswählen, auf **Details** und dann auf **Trennen** tippen. Die Übermittlung wird auf allen Handys beendet.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die App von The Machine oder für die OpenClaw App, oder entkopple das Handy in der OpenClaw App. Um Anrufe zu entfernen, deaktiviere den Zugriff auf die Anrufliste für die App von The Machine.
