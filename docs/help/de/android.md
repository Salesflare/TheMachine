---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur mit.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes werden nicht weitergeleitet, ebenso wenig laufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, etwa Gmail, Slack oder Signal, werden nicht weitergeleitet, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, werden Benachrichtigungen nur dann nicht weitergeleitet, wenn die Kontoinformation exakt der Adresse oder dem Arbeitsbereich des verbundenen Kontos entspricht. Ohne Verbindung oder bei einem Problem mit der Verbindung kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Hinweise. Sie bleiben erhalten, werden aber nie auf Aufgaben geprüft und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen aus anderen Apps kommen immer an. Dazu gehören WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar, denn ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, zu welchem Konto eine Benachrichtigung gehört. Über die OpenClaw App werden Benachrichtigungen von WhatsApp, Telegram, Signal und Discord nicht weitergeleitet.

Mehrere Nachrichten hintereinander im selben Chat kommen alle an, bis zu den letzten 30 Zeilen. Das gilt auch, wenn die Benachrichtigung nur die neueste Nachricht anzeigt.

Auch Personen, die dir im Messenger, auf Instagram oder per SMS schreiben, werden in deinem Graph erfasst, selbst wenn die Nachricht nur auf dem Handy angezeigt wird. Ein vollständiger Name, der genau zu einer Person passt, die du kennst, wird mit dieser Person verknüpft. Andernfalls bleibt der Chat eigenständig und du kannst ihn zusammenführen. Wenn zwei Personen, die du kennst, denselben Namen haben, wird der Chat mit keiner von beiden verknüpft. Ein Vorname, ein Benutzername oder eine Nachricht von einer unbekannten Person wird mit niemandem verknüpft.

Deine eigenen Antworten in diesen Apps erscheinen nicht in einer Benachrichtigung. Deshalb sagt deine Machine nie, dass du dort nicht geantwortet hast.

Benachrichtigungen über neue Nachrichten von LinkedIn, X, Teams und Intercom können deine Machine dazu veranlassen, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem Chat in LinkedIn, X oder Teams zuordnen kann, zeigt sie die Nachricht im [Posteingang](inbox.md) an, bis die vollständige Nachricht eingeht.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das zugehörige Land, ob der Anrufer die Nummer unterdrückt hat, der vom Handy angezeigte Kontaktname, der Zeitpunkt, die Dauer und die Anruf-App, falls es nicht die Telefon-App des Handys ist.

Anrufe haben eine eigene Verbindung, unabhängig von Benachrichtigungen: Öffne in der App **Verbindungen** und dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, welche Daten wohin gehen. Danach fragt Android nach dem Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie zu aktivieren.

Zuerst werden die letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Zeitleiste und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, nie an das Network.

Jeder Anruf wird nur einmal angezeigt, auch wenn du die App erneut installierst, zu einem neuen Handy wechselst oder ein zweites Handy verbindest. Ein Anruf, der mehrmals aufgeführt war, wird automatisch zu einem einzigen zusammengeführt.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald das Handy das nächste Mal eine Verbindung herstellt.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen** und dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden dann übertragen, sobald sie eingehen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Siehe [Wear OS-App](wear-os.md).

### Oder über die OpenClaw App

Das funktioniert nur auf einer Machine, die noch OpenClaw nutzt. Überall sonst verwendest du die The Machine App.

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen** und dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere anschließend in den Einstellungen der App „Forward Notification Events“, damit Benachrichtigungen direkt eingehen und nicht nur bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android, und tippe neben dem Handy auf **Entfernen**. Es sendet sofort nichts mehr, und noch nicht gelesene Daten, die es gesendet hat, werden ebenfalls entfernt. Bereits eingegangene Daten bleiben erhalten. Um es erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** die Option **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es eine Verbindung herstellt, normalerweise innerhalb weniger Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Bei einem Handy, das über die OpenClaw App gekoppelt ist: Öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne den Code in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android, **Details** und anschließend **Trennen**. Alle Handys hören auf zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Verbindung auf dem Handy trennen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App. Wenn du das Handy über die OpenClaw App verbunden hast, deaktiviere den Zugriff für diese App oder entkopple das Handy dort. Deaktiviere für Anrufe den Zugriff der The Machine App auf die Anrufliste.
