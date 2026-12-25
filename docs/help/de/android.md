---
title: Android-Benachrichtigungen
area: connections
summary: Die Benachrichtigungen und Anrufe auf deinem Android-Handy über die App von The Machine.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## Was gelesen wird

Die Benachrichtigungen auf deinem Android-Handy über die App von The Machine. Einmalcodes werden nicht erfasst, ebenso wenig fortlaufende Benachrichtigungen wie die von Musik-Apps. Auch Benachrichtigungen über neue E-Mails und Chats aus Apps, die deine Machine bereits über eine eigene Verbindung liest, werden nicht erfasst, zum Beispiel Gmail, Slack oder Signal, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen trotzdem durch.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht erfasst, und auch nur dann, wenn in der Kontenzeile der Benachrichtigung exakt die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder wenn es ein Problem mit der Verbindung gibt, kommen sie durch. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Benachrichtigungen. Sie bleiben erhalten, werden aber nie auf Aufgaben geprüft und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps kommen immer durch, auch aus WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App werden Benachrichtigungen aus WhatsApp, Telegram, Signal und Discord nicht erfasst.

Auch Personen, die dir über Messenger, Instagram oder per SMS schreiben, werden in deinem Graph erfasst, selbst wenn du die Nachricht nur auf dem Handy siehst. Ein vollständiger Name, der eindeutig zu einer Person passt, die du kennst, wird mit dieser Person verknüpft. Andernfalls bleibt der Chat für sich und du kannst ihn zusammenführen. Wenn zwei Personen, die du kennst, denselben Namen haben, wird der Chat mit keiner von beiden verknüpft. Ein Vorname, ein Benutzername oder eine Nachricht von jemandem, den du nicht kennst, wird mit niemandem verknüpft.

Deine eigenen Antworten in diesen Apps erscheinen nicht in einer Benachrichtigung. Deshalb sagt deine Machine nie, dass du dort nicht geantwortet hast.

Benachrichtigungen über neue Nachrichten von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die App von The Machine kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe, einschließlich Nummer und Land, ob der Anrufer die Nummer unterdrückt hat, des auf deinem Handy angezeigten Kontaktnamens, der Uhrzeit, der Dauer und der Anruf-App, falls es nicht die Telefon-App ist.

Anrufe haben eine eigene Verbindung, getrennt von den Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe aus und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, welche Daten wohin gehen. Anschließend fragt Android nach dem Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe übermittelt, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die letzten 30 Tage erfasst, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, nie an das Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange das Handy Anrufe übermittelt. **Aufgabe öffnen** öffnet diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald das Handy sich das nächste Mal meldet.

Um die Übermittlung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der App von The Machine auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was möglich ist

Die App liest Benachrichtigungen und, sobald du zustimmst, auch deine Anrufe. Sie öffnet und verwirft keine Benachrichtigungen.

### Messenger- und Instagram-Chats

Diese Funktion wird gerade getestet und ist noch nicht für alle verfügbar. Wenn sie für dich verfügbar ist, öffne in der App auf deinem Handy **Verbindungen**, dann Android, und tippe neben Messenger- und Instagram-Chats auf **Einschalten**. Die App erklärt zuerst, welche Daten wohin gehen.

- Was eingeht: die Nachrichten aus Messenger- oder Instagram-Benachrichtigungen, mit Absender und Zeitpunkt. Auch deine eigenen Antworten sind dabei. Ältere Nachrichten, Fotos und Dateien werden nicht erfasst.
- Antworten: Eine Antwort, die du freigibst, wird über die Chat-Benachrichtigung auf deinem Handy von deinem eigenen Konto aus gesendet. Nur Text.
- Wenn es nicht funktioniert: Sobald die Benachrichtigung weg ist, weil du den Chat gelesen oder weggewischt hast, kann von hier aus keine Antwort mehr gesendet werden. Deine Machine teilt dir dann mit, dass nichts gesendet wurde, und bietet an, stattdessen Messenger oder Instagram zu öffnen. Dasselbe gilt, wenn das Handy ausgeschaltet oder nicht erreichbar ist. Eine Machine, die du selbst hostest und die unser Relay nicht nutzt, kann dein Handy nicht aktivieren. Lass die App beim Senden auf dem Handy geöffnet, sonst wird nichts gesendet und die Aufgabe weist darauf hin.

Tippe an derselben Stelle auf **Ausschalten**, um die Funktion zu beenden. Bereits eingegangene Nachrichten bleiben erhalten. Die Funktion wird nur auf diesem Handy beendet. Auf der Karte wird jedes andere Handy angezeigt, das weiterhin Chats übermittelt.

## Verbinden

1. Installiere die App von The Machine über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden ab dann erfasst, sobald sie eingehen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus, tippe auf **Verwende stattdessen die OpenClaw App** und anschließend auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App die Option „Forward Notification Events“, damit Benachrichtigungen direkt eingehen und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android und tippe neben dem Handy auf **Entfernen**. Es sendet sofort keine Daten mehr. Noch nicht gelesene Daten, die es gesendet hat, werden ebenfalls entfernt. Bereits erfasste Daten bleiben erhalten. Um das Handy erneut zu verbinden, öffne **Android-Benachrichtigungen** unter **Weitere hinzufügen** in der App von The Machine auf dem Handy. Solange auf der Seite **Warten auf das Handy** steht, kannst du mit **Erneut versuchen** die Einrichtung neu starten.

## Handy nicht verbunden

Öffne die App von The Machine auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es sich meldet, normalerweise innerhalb weniger Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Wenn das Handy über die OpenClaw App gekoppelt ist, öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android und **Details**, und tippe anschließend auf **Trennen**. Alle Handys hören auf, Daten zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die App von The Machine. Wenn du das Handy über die OpenClaw App verbunden hast, deaktiviere den Zugriff für diese App oder entkopple das Handy dort. Um Anrufe zu entfernen, deaktiviere den Zugriff der App von The Machine auf die Anrufliste.
