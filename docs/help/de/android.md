---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die Machine-App. Sie liest nur mit.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die Machine-App. Einmalcodes werden nicht weitergeleitet, ebenso wenig laufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen einer App, die deine Machine bereits über eine eigene Verbindung liest, bleiben außen vor, zum Beispiel Gmail, Slack oder Signal, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Ereignisse aus diesen Apps kommen weiterhin durch.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, bleiben nur Benachrichtigungen des verbundenen Kontos außen vor, wenn in der Kontenzeile der Benachrichtigung genau dessen Adresse oder Workspace steht. Ohne Verbindung oder wenn es ein Problem damit gibt, kommen sie durch. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Nachrichten in deinem Chat mit dem eigenen Telegram-Bot deiner Machine sind eigene Hinweise. Sie bleiben erhalten, werden aber nie nach Aufgaben durchsucht und nie als Quelle einer Aufgabe angezeigt.

Benachrichtigungen anderer Apps kommen immer durch, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Inhalte, zu denen sie Benachrichtigungen senden, oder können nicht erkennen, zu welchem Konto eine Benachrichtigung gehört. Über die OpenClaw-App bleiben WhatsApp, Telegram, Signal und Discord außen vor.

Auch Personen, die dir über Messenger, Instagram oder per SMS schreiben, erscheinen in deinem Graph, selbst wenn nur dein Handy die Nachricht anzeigt. Ein vollständiger Name, der zu genau einer Person passt, die du kennst, wird mit ihr verknüpft. Andernfalls bleibt der Chat eigenständig, und du kannst ihn zusammenführen. Wenn zwei Personen, die du kennst, denselben Namen haben, wird er mit keiner von beiden verknüpft. Ein Vorname, ein Nutzername oder eine Nachricht von einer neuen Person wird mit niemandem verknüpft.

Deine eigenen Antworten in diesen Apps erscheinen nicht in einer Benachrichtigung. Deshalb sagt deine Machine nie, dass du dort nicht geantwortet hast.

Benachrichtigungen über neue Nachrichten von LinkedIn, X, Teams und Intercom können deine Machine auffordern, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie die Vorschau im [Posteingang](inbox.md), bis die vollständige Nachricht eintrifft.

### Anrufe

Die Machine-App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das Land, ob der Anrufer seine Nummer unterdrückt hat, der vom Handy angezeigte Kontaktname, der Zeitpunkt, die Dauer und die Anruf-App, falls es nicht die Telefon-App ist.

Anrufe haben eine eigene Verbindung, unabhängig von Benachrichtigungen. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, wohin die Daten gehen. Danach fragt Android nach Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, nie ans Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. **Aufgabe öffnen** öffnet diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald sich das Handy das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der Machine-App auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbindung herstellen

1. Installiere die Machine-App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht nun „Verbunden“.

Benachrichtigungen werden übertragen, sobald sie eingehen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy**, bis das Handy zum ersten Mal Daten sendet.

Wenn du eine Wear OS-Uhr mit demselben Android-Handy gekoppelt hast, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

### Oder über die OpenClaw-App

Bei einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw-App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den Einstellungen der App „Forward Notification Events“, damit Benachrichtigungen sofort übertragen werden und nicht nur bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer kopple das Handy in der OpenClaw-App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android und tippe neben dem Handy auf **Entfernen**. Die Übertragung wird sofort beendet. Noch nicht gelesene Daten, die es gesendet hat, werden ebenfalls entfernt. Bereits übertragene Daten bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der Machine-App auf dem Handy unter **Weitere hinzufügen** die Option **Android-Benachrichtigungen**. Solange **Warten auf das Handy** angezeigt wird, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die Machine-App auf dem Handy. Auf der Karte steht **Warten auf das Handy**, bis es sich meldet. Das dauert normalerweise ein paar Minuten. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App noch einmal auf **Benachrichtigungszugriff erlauben**.

Bei einem Handy, das über die OpenClaw-App gekoppelt ist, öffne die OpenClaw-App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Bei einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw-App, wie unter „Verbindung herstellen“ beschrieben.
- Auf deinem eigenen Computer: Führe `openclaw qr` in einem Terminal aus und scanne dann den Code in der OpenClaw-App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android und **Details**, anschließend **Trennen**. Dadurch wird die Übertragung von allen Handys beendet.
- Bei einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die Machine-App. Wenn du die Verbindung über die OpenClaw-App eingerichtet hast, deaktiviere den Zugriff für diese App oder entkopple das Handy dort. Für Anrufe deaktivierst du den Zugriff der Machine-App auf die Anrufliste.
