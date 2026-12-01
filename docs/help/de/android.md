---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die App von The Machine. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die App von The Machine. Einmalcodes werden nicht weitergeleitet, ebenso wenig dauerhafte Benachrichtigungen wie die von Musik-Apps. Neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, etwa Gmail, Slack oder Signal, werden ebenfalls nicht weitergeleitet, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, werden Benachrichtigungen nur dann nicht weitergeleitet, wenn die Kontenzeile genau die Adresse oder den Workspace des verbundenen Kontos enthält. Ohne Verbindung oder bei einem Problem mit der Verbindung werden sie weitergeleitet. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Benachrichtigungen von anderen Apps werden immer weitergeleitet, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App werden Benachrichtigungen von WhatsApp, Telegram, Signal und Discord nicht weitergeleitet.

### Anrufe

Die App von The Machine kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das Land, ob der Anrufer seine Nummer unterdrückt hat, der Name des Kontakts, wie er auf deinem Handy angezeigt wird, der Zeitpunkt und die Dauer des Anrufs sowie die Anruf-App, falls es nicht die Telefon-App ist.

Anrufe werden unabhängig von Benachrichtigungen über eine eigene Verbindung erfasst. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, welche Daten wohin gehen. Anschließend fragt Android nach dem Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe übermittelt, werden Benachrichtigungen als deaktiviert angezeigt und deine Machine fragt nicht danach, sie zu aktivieren.

Zuerst werden die Anrufe der letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Zeitleiste und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von dessen Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange dieses seine Anrufe übermittelt. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald sich das Handy das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der App von The Machine auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die App von The Machine über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden dann direkt nach ihrem Eingang weitergeleitet. Ist das Handy offline, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt „Warten auf das Handy“ an, bis das Handy zum ersten Mal Daten sendet.

### Oder über die OpenClaw App

Bei einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und anschließend auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Wechsle zurück zum Dashboard und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen „Forward Notification Events“, damit Benachrichtigungen direkt nach ihrem Eingang weitergeleitet werden und nicht nur bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne unter **Verbindungen** den Eintrag Android und tippe neben dem Handy auf **Entfernen**. Die Übertragung wird sofort beendet. Auch bereits gesendete, aber noch nicht gelesene Inhalte werden entfernt. Bereits eingegangene Inhalte bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der App von The Machine auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Während die Seite **Warten auf das Handy** anzeigt, kannst du mit **Erneut versuchen** die Einrichtung von vorn starten.

## Handy nicht verbunden

Öffne die App von The Machine auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Wenn das Handy über die OpenClaw App gekoppelt ist, öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Bei einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne unter **Verbindungen** den Eintrag Android, tippe auf **Details** und dann auf **Trennen**. Alle Handys hören auf, Daten zu senden.
- Bei einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die App von The Machine oder die OpenClaw App, oder entkopple das Handy in der OpenClaw App. Für Anrufe musst du den Zugriff der App von The Machine auf die Anrufliste deaktivieren.
