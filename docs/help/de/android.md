---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## Was gelesen wird

Die Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes bleiben außen vor, ebenso dauerhafte Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, etwa Gmail, Slack oder Signal, bleiben außen vor, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, etwa Gmail oder Slack, bleiben nur die Benachrichtigungen des verbundenen Kontos außen vor, wenn die Kontozeile der Benachrichtigung genau dessen Adresse oder Workspace enthält. Ohne Verbindung oder bei einem Problem mit der Verbindung kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Benachrichtigungen oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw App bleiben WhatsApp, Telegram, Signal und Discord außen vor.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dazu gehören die Nummer und das Land, ob die anrufende Person ihre Nummer unterdrückt hat, der auf deinem Handy angezeigte Kontaktname, die Uhrzeit und Dauer sowie die Anruf-App, falls es nicht die Telefon-App ist.

Anrufe haben eine eigene Verbindung, getrennt von den Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, welche Daten wohin gehen. Danach bittet Android um Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die Anrufe der letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Chronik und werden über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Anrufe werden auf der Handy-Karte unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, steht dort nach der nächsten Verbindung des Handys nicht mehr „Verbunden“.

Um die Übertragung zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits eingegangene Anrufe bleiben erhalten.

## Was die App tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbinden

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht nun „Verbunden“.

Benachrichtigungen werden übertragen, sobald sie eingehen. Ist das Handy offline, speichert die App sie und sendet sie später. Die Karte trägt den Namen des Handymodells und zeigt „Warten auf das Handy“, bis das Handy zum ersten Mal etwas sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, wichtigste Aufgaben und Besprechungsnotizen zu erfassen. Weitere Informationen findest du unter [Wear OS-App für Smartwatches](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen „Benachrichtigungsereignisse weiterleiten“, damit Benachrichtigungen bei Eingang übertragen werden und nicht nur bei der Überprüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne unter **Verbindungen** den Eintrag „Android“ und tippe neben dem Handy auf **Entfernen**. Die Übertragung wird sofort beendet. Auch bereits gesendete, aber noch nicht gelesene Inhalte werden entfernt. Bereits eingegangene Inhalte bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, richtet **Erneut versuchen** die Verbindung neu ein.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Bei einem über die OpenClaw App gekoppelten Handy: Öffne darauf die OpenClaw App. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** den Eintrag „Android“, tippe auf **Details** und dann auf **Trennen**. Alle Handys hören auf zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App, oder entkopple das Handy in der OpenClaw App. Für Anrufe deaktivierst du den Zugriff der The Machine App auf die Anrufliste.
