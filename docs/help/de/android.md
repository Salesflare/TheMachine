---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalige Codes bleiben außen vor, ebenso dauerhaft angezeigte Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen aus Apps, die deine Machine bereits über eine eigene Verbindung liest, bleiben außen vor, zum Beispiel Gmail, Slack oder Signal, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen trotzdem an.

Bei Apps mit mehreren Konten, zum Beispiel Gmail oder Slack, bleiben nur Benachrichtigungen des verbundenen Kontos außen vor, wenn in der Kontenzeile der Benachrichtigung genau die E-Mail-Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder bei einem Problem mit der Verbindung kommen sie an. Bereits angekommene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Hinweise. Sie bleiben erhalten, werden aber nie auf Aufgaben geprüft und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil dessen, worüber sie benachrichtigen, oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App bleiben WhatsApp, Telegram, Signal und Discord außen vor.

Auch Personen, die dir über Messenger, Instagram oder per SMS schreiben, erscheinen in deinem Graph, selbst wenn nur dein Handy die Nachricht anzeigt. Ein vollständiger Name, der eindeutig zu einer Person passt, die du kennst, wird mit ihr verknüpft. Andernfalls bleibt der Chat eigenständig und du kannst ihn zusammenführen. Wenn zwei Personen, die du kennst, denselben Namen haben, wird der Chat mit keiner von beiden verknüpft. Ein Vorname, ein Benutzername oder eine Nachricht von einer neuen Person wird mit niemandem verknüpft.

Deine eigenen Antworten in diesen Apps erscheinen nicht in einer Benachrichtigung. Deshalb sagt deine Machine nie, dass du dort nicht geantwortet hast.

Benachrichtigungen über neue Nachrichten von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das Land, ob der Anrufer seine Nummer unterdrückt hat, der Kontaktname, den dein Handy anzeigt, der Zeitpunkt, die Dauer und die Anruf-App, falls es nicht die Telefon-App deines Handys ist.

Anrufe haben eine eigene Verbindung, unabhängig von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe aus und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, welche Daten wohin gehen. Danach fragt Android nach Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt und deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden anhand ihrer Nummer mit Personen verknüpft. Sie werden nur an deine Machine gesendet, nie an das Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange dieses Handy seine Anrufe sendet. Mit **Aufgabe öffnen** öffnest du die zugehörige Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald das Handy sich das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits übertragene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht jetzt „Verbunden“.

Benachrichtigungen werden dann direkt nach ihrem Eingang übertragen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt „Warten auf das Handy“ an, bis das Handy zum ersten Mal Daten sendet.

Wenn du eine Wear OS-Uhr mit demselben Android-Handy gekoppelt hast, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Zugriff auf Benachrichtigungen, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen „Forward Notification Events“, damit Benachrichtigungen direkt nach ihrem Eingang und nicht nur bei der Prüfung alle 10 Minuten übertragen werden.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android, und tippe neben dem Handy auf **Entfernen**. Das Handy sendet sofort nichts mehr. Noch nicht gelesene Inhalte, die es gesendet hat, werden ebenfalls entfernt. Bereits übertragene Inhalte bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** die Option **Android-Benachrichtigungen**. Solange die Seite **Warten auf das Handy** anzeigt, setzt **Erneut versuchen** die Einrichtung neu auf.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es sich meldet. Das dauert normalerweise nur ein paar Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App noch einmal auf **Benachrichtigungszugriff erlauben**.

Wenn das Handy über die OpenClaw App gekoppelt ist, öffne diese App auf dem Handy. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne den Code dann in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android, tippe auf **Details** und anschließend auf **Trennen**. Dann senden alle Handys nichts mehr.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff der The Machine App. Wenn du das Handy über die OpenClaw App verbunden hast, deaktiviere den Zugriff für diese App oder entkopple das Handy dort. Für Anrufe kannst du den Zugriff der The Machine App auf die Anrufliste deaktivieren.
