---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur mit.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## Was gelesen wird

Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes werden nicht erfasst, ebenso wenig laufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen aus Apps, die deine Machine bereits über eine eigene Verbindung ausliest, etwa Gmail, Slack oder Signal, werden nicht erfasst, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht erfasst, wenn in der Benachrichtigung als Konto genau die Adresse oder der Workspace dieses Kontos angegeben ist. Ohne Verbindung oder bei Problemen mit der Verbindung kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Benachrichtigungen. Sie bleiben erhalten, werden aber nie für Aufgaben ausgelesen und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen aus oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App werden WhatsApp, Telegram, Signal und Discord nicht erfasst.

Personen, die dir im Messenger, auf Instagram oder per SMS schreiben, werden auch dann in deinem Graph berücksichtigt, wenn nur dein Handy die Nachricht anzeigt. Ein vollständiger Name, der eindeutig zu einer Person passt, die du kennst, wird mit ihr verknüpft. Andernfalls bleibt der Chat eigenständig und du kannst ihn zusammenführen. Wenn zwei Personen, die du kennst, denselben Namen haben, wird der Chat mit keiner von beiden verknüpft. Ein Vorname, ein Benutzername oder eine Nachricht von einer neuen Person wird niemandem zugeordnet.

Deine eigenen Antworten in diesen Apps erscheinen nicht in einer Benachrichtigung. Deshalb sagt deine Machine nie, dass du dort nicht geantwortet hast.

Neue Nachrichtenbenachrichtigungen von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu überprüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das zugehörige Land, ob die anrufende Person ihre Nummer unterdrückt hat, der auf deinem Handy angezeigte Kontaktname, die Uhrzeit und Dauer sowie die Anruf-App, falls es nicht die Telefon-App ist.

Anrufe sind eine eigene Verbindung und unabhängig von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe aus und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, was wohin übertragen wird. Anschließend fragt Android nach dem Zugriff auf Anruflisten. Bei einem Handy, das nur Anrufe überträgt, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie zu aktivieren.

Zuerst werden die letzten 30 Tage erfasst, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals ans Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von dessen Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ und der Name des Handys, solange dieses seine Anrufe überträgt. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald das Handy das nächste Mal eine Verbindung herstellt.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was die App kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden ab dann direkt nach Eingang übertragen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Weitere Informationen findest du unter [Wear OS-Uhren-App](wear-os.md).

### Oder über die OpenClaw App

Bei einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus, tippe auf **Verwende stattdessen die OpenClaw App** und anschließend auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen **Benachrichtigungsereignisse weiterleiten**, damit Benachrichtigungen direkt nach Eingang und nicht erst bei der Überprüfung alle 10 Minuten übertragen werden.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android und tippe neben dem Handy auf **Entfernen**. Die Übertragung wird sofort beendet. Noch nicht ausgelesene Daten, die das Handy gesendet hat, werden ebenfalls entfernt. Bereits übertragene Daten bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es sich meldet. Das dauert normalerweise nur ein paar Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Wenn das Handy über die OpenClaw App gekoppelt ist, öffne diese auf dem Handy. Ein neues Handy muss zuerst gekoppelt werden:

- Bei einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne anschließend den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android und **Details**, anschließend **Trennen**. Die Übertragung wird auf allen Handys beendet.
- Bei einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App oder entkopple das Handy in der OpenClaw App. Für Anrufe deaktivierst du den Zugriff der The Machine App auf die Anrufliste.
