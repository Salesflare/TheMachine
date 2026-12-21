---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy, über die App von The Machine. Sie liest nur mit.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy, über die App von The Machine. Einmalcodes bleiben außen vor, ebenso dauerhaft angezeigte Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, bleiben außen vor, zum Beispiel Gmail, Slack oder Signal, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Ereignisse dieser Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, bleiben nur Benachrichtigungen des verbundenen Kontos außen vor, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder wenn es ein Problem damit gibt, kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Benachrichtigungen anderer Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App bleiben WhatsApp, Telegram, Signal und Discord außen vor.

Neue Nachrichtenbenachrichtigungen von LinkedIn, X, Teams und Intercom können deine Machine auffordern, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die App von The Machine kann auch deine Anrufe empfangen: eingehende, ausgehende, verpasste und abgelehnte Anrufe, mit Nummer und Land, ob die Nummer unterdrückt wurde, dem Kontaktnamen, den dein Handy anzeigt, der Uhrzeit, der Dauer und der Anruf-App, falls es nicht die Telefon-App des Handys ist.

Anrufe haben eine eigene Verbindung, getrennt von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, was wohin gesendet wird. Anschließend fragt Android nach Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie zu aktivieren.

Zuerst werden die letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden anhand ihrer Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Anrufe erscheinen auf der Karte deines Handys unter **Verbindungen**, getrennt von dessen Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, steht dort „Verbunden“ nicht mehr, sobald das Handy sich das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der App von The Machine auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die App von The Machine über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen treffen dann sofort nach ihrem Eingang ein. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Namen des Handy-Modells und zeigt „Warten auf das Handy“ an, bis das Handy zum ersten Mal etwas sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Siehe [Wear OS-App für die Uhr](wear-os.md).

### Oder über die OpenClaw App

Bei einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Zugriff auf Benachrichtigungen, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen **Benachrichtigungsereignisse weiterleiten**, damit Benachrichtigungen sofort nach ihrem Eingang eintreffen und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android, und tippe neben dem Handy auf **Entfernen**. Es sendet sofort nichts mehr. Auch bereits gesendete, aber noch nicht gelesene Inhalte werden entfernt. Bereits eingegangene Inhalte bleiben erhalten. Um es erneut zu verbinden, öffne in der App von The Machine auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die App von The Machine auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Bei einem über die OpenClaw App gekoppelten Handy: Öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Bei einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android, tippe auf **Details** und anschließend auf **Trennen**. Alle Handys hören auf zu senden.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die App von The Machine oder die OpenClaw App, oder entkopple das Handy in der OpenClaw App. Um Anrufe zu entfernen, deaktiviere den Zugriff der App von The Machine auf die Anrufliste.
