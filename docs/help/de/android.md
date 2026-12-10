---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy, über die The Machine-App. Sie liest nur.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 8eac8c361d85eb41
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy, über die The Machine-App. Einmalcodes werden nicht erfasst, ebenso fortlaufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, wie Gmail, Slack oder Signal, werden nicht erfasst, solange diese Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin an.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, werden nur Benachrichtigungen des verbundenen Kontos nicht erfasst, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder wenn es ein Problem damit gibt, kommen sie an. Bereits eingegangene Benachrichtigungen bleiben erhalten.

Benachrichtigungen aus anderen Apps kommen immer an, darunter WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Inhalte, zu denen sie Benachrichtigungen senden, oder können nicht erkennen, für welches Konto eine Benachrichtigung bestimmt ist. Über die OpenClaw-App werden WhatsApp, Telegram, Signal und Discord nicht erfasst.

### Anrufe

Die The Machine-App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe, mit Nummer und Land, ob der Anrufer die Nummer unterdrückt hat, dem Kontaktnamen, den dein Handy anzeigt, der Uhrzeit, der Dauer und der Anruf-App, falls es nicht die Telefon-App ist.

Anrufe haben eine eigene Verbindung, unabhängig von Benachrichtigungen: Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe aus und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, was wohin übertragen wird. Anschließend fragt Android nach Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie einzuschalten.

Zuerst werden die Anrufe der letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe erscheinen in der Timeline und werden über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an Network.

Anrufe erscheinen auf der Karte deines Handys unter **Verbindungen** und werden getrennt von dessen Benachrichtigungen gezählt. Bei Android-Anrufen steht „Verbunden“ mit dem Namen des Handys, solange es Anrufe sendet. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird „Verbunden“ nicht mehr angezeigt, sobald sich das Handy das nächste Mal meldet.

Um die Übertragung zu beenden, deaktiviere den Zugriff auf die Anrufliste für die The Machine-App in den Android-Einstellungen oder entferne das Handy. Bereits übertragene Anrufe bleiben erhalten.

## Was sie kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, auch deine Anrufe.

## Verbinden

1. Installiere die The Machine-App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden dann übertragen, sobald sie eingehen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Meeting-Notizen zu erfassen. Siehe [Wear OS-App für deine Uhr](wear-os.md).

### Oder über die OpenClaw-App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen aus, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw-App ein Gateway hinzu und scanne den Code. Tippe anschließend im Dashboard auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere dann in den App-Einstellungen die Option „Forward Notification Events“, damit Benachrichtigungen sofort übertragen werden und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer: Kopple das Handy in der OpenClaw-App und führe dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android, und tippe neben dem Handy auf **Entfernen**. Es sendet sofort nichts mehr. Noch nicht gelesene Daten, die es gesendet hat, werden ebenfalls gelöscht. Bereits übertragene Daten bleiben erhalten. Um es erneut zu verbinden, öffne in der The Machine-App auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange auf der Seite **Warten auf das Handy** steht, kannst du mit **Erneut versuchen** die Einrichtung neu starten.

## Handy nicht verbunden

Öffne die The Machine-App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Ein über die OpenClaw-App gekoppeltes Handy: Öffne darauf die OpenClaw-App. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw-App, wie unter „Verbinden“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw-App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android, **Details** und anschließend **Trennen**. Alle Handys hören auf, Daten zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere den Benachrichtigungszugriff für die The Machine-App in den Android-Einstellungen oder für die OpenClaw-App. Du kannst das Handy auch in der OpenClaw-App entkoppeln. Für Anrufe musst du den Zugriff auf die Anrufliste für die The Machine-App deaktivieren.
