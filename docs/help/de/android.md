---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Es werden nur Daten gelesen.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## Was gelesen wird

Die Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes werden nicht weitergeleitet, ebenso wenig dauerhaft angezeigte Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung ausliest, etwa Gmail, Slack oder Signal, werden nicht weitergeleitet, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht weitergeleitet. Dafür muss in der Kontenzeile der Benachrichtigung genau die E-Mail-Adresse oder der Workspace dieses Kontos stehen. Ohne Verbindung oder wenn es ein Problem mit ihr gibt, kommen sie an. Bereits angekommene Benachrichtigungen bleiben erhalten.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil dessen aus, worüber sie benachrichtigen, oder können nicht erkennen, zu welchem Konto eine Benachrichtigung gehört. Über die OpenClaw App werden Benachrichtigungen von WhatsApp, Telegram, Signal und Discord nicht weitergeleitet.

### Anrufe

Die The Machine App kann auch deine Anrufe übernehmen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dabei werden die Nummer und das Land, die Information, ob der Anrufer seine Nummer unterdrückt hat, der auf deinem Handy angezeigte Kontaktname, der Zeitpunkt, die Dauer und die Anruf-App erfasst, sofern es nicht die Telefon-App des Handys ist. Nachdem du den Benachrichtigungszugriff erlaubt hast, fragt die App einmal nach. Anschließend bittet Android um Zugriff auf die Anrufliste.

Zuerst werden die Anrufe der letzten 30 Tage übernommen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Zeitleiste und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Um die Übernahme zu beenden, deaktiviere in den Android-Einstellungen den Zugriff auf die Anrufliste für die The Machine App oder entferne das Handy. Bereits übernommene Anrufe bleiben erhalten.

## Was möglich ist

Auf deinem Handy passiert nichts. Die App liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App „**Verbindungen**“ und dann „**Andere**“. Wähle Android-Benachrichtigungen aus und tippe auf „**Benachrichtigungszugriff erlauben**“.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück.

Benachrichtigungen werden ab dann direkt nach ihrem Eingang übernommen. Ist das Handy offline, speichert die App sie und sendet sie später.

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard „**Verbindungen**“ und dann „**Andere**“. Wähle Android-Benachrichtigungen aus, tippe auf „**Verwende stattdessen die OpenClaw App**“ und dann auf „**Einrichtungscode zeigen**“.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf „**Freigeben**“.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App „Forward Notification Events“, damit Benachrichtigungen direkt nach ihrem Eingang übernommen werden und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne „**Verbindungen**“, wähle Android aus und tippe neben dem Handy auf „**Entfernen**“. Es sendet dann sofort nichts mehr. Auch bereits gesendete, aber noch nicht gelesene Daten werden entfernt. Was schon übernommen wurde, bleibt erhalten.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App noch einmal auf „**Benachrichtigungszugriff erlauben**“.

Ein Handy, das über die OpenClaw App gekoppelt ist: Öffne darauf die OpenClaw App. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf „**Einrichtungscode zeigen**“ und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne „**Verbindungen**“, wähle Android aus und dann „**Details**“ und „**Trennen**“. Alle Handys hören auf zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf „**Entfernen**“ tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App. Du kannst das Handy auch in der OpenClaw App entkoppeln. Um Anrufe zu entfernen, deaktiviere für die The Machine App den Zugriff auf die Anrufliste.
