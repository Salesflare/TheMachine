---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## Was sie liest

Die Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes werden nicht weitergeleitet, genauso wenig wie laufende Benachrichtigungen, etwa zu Musik. Auch neue E-Mail- und Chat-Benachrichtigungen aus Apps, die deine Machine bereits über eine eigene Verbindung liest, werden nicht weitergeleitet, zum Beispiel aus Gmail, Slack oder Signal, solange die Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht weitergeleitet, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder wenn es ein Problem damit gibt, kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App werden WhatsApp, Telegram, Signal und Discord nicht weitergeleitet.

### Anrufe

Die The Machine App kann auch deine Anrufe übermitteln: eingehende, ausgehende, verpasste und abgelehnte Anrufe, mit der Nummer und dem Land, ob die anrufende Person ihre Nummer unterdrückt hat, dem Kontaktnamen, den dein Handy anzeigt, dem Zeitpunkt und der Dauer sowie der Anruf-App, falls es nicht die Telefon-App ist.

Anrufe haben eine eigene Verbindung, unabhängig von den Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, wohin die Daten gehen. Anschließend fragt Android nach Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe übermittelt, werden Benachrichtigungen als deaktiviert angezeigt und deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Zeitachse und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden ab dann sofort übertragen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Namen des Handy-Modells und zeigt „Wartet auf das Handy“ an, bis das Handy zum ersten Mal Daten sendet.

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App „Benachrichtigungsereignisse weiterleiten“, damit Benachrichtigungen sofort ankommen und nicht nur bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne unter **Verbindungen** den Bereich Android und tippe neben dem Handy auf **Entfernen**. Die Übertragung stoppt sofort, und noch nicht gelesene Daten, die es gesendet hat, werden ebenfalls entfernt. Bereits übertragene Daten bleiben erhalten.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Ein Handy, das über die OpenClaw App gekoppelt ist: Öffne darauf die OpenClaw App. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** den Bereich Android, tippe auf **Details** und dann auf **Trennen**. Alle Handys hören auf, Daten zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App, oder hebe die Kopplung des Handys in der OpenClaw App auf. Für Anrufe deaktivierst du den Zugriff der The Machine App auf die Anrufliste.
