---
title: Android-Benachrichtigungen
area: connections
summary: Benachrichtigungen und Anrufe auf deinem Android-Handy über die The Machine App. Sie liest nur mit.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## Was sie liest

Benachrichtigungen auf deinem Android-Handy über die The Machine App. Einmalcodes bleiben außen vor, ebenso laufende Benachrichtigungen wie Musik. Auch neue E-Mail- und Chat-Benachrichtigungen von Apps, die deine Machine bereits über eine eigene Verbindung liest, kommen nicht durch. Dazu gehören zum Beispiel Gmail, Slack oder Signal, solange die Verbindung funktioniert. Anrufe, Erinnerungen und Termine aus diesen Apps kommen weiterhin durch.

Bei Apps mit mehreren Konten, wie Gmail oder Slack, bleiben nur Benachrichtigungen des verbundenen Kontos außen vor, wenn in der Kontenzeile der Benachrichtigung genau die Adresse oder der Workspace dieses Kontos steht. Ohne Verbindung oder bei einem Problem mit der Verbindung kommen sie durch. Benachrichtigungen, die bereits angekommen sind, bleiben erhalten.

Benachrichtigungen von anderen Apps kommen immer durch, zum Beispiel von WhatsApp, Teams, LinkedIn, X, Salesflare und Google Calendar. Ihre Verbindungen lesen nur einen Teil der Inhalte aus, zu denen sie Benachrichtigungen senden, oder können nicht erkennen, zu welchem Konto eine Benachrichtigung gehört. Über die OpenClaw App bleiben Benachrichtigungen von WhatsApp, Telegram, Signal und Discord außen vor.

Neue Nachrichtenbenachrichtigungen von LinkedIn, X, Teams und Intercom können deine Machine bitten, die verbundene App früher zu prüfen. Wenn sie eine Vorschau einem LinkedIn-, X- oder Teams-Chat zuordnen kann, zeigt sie sie im [Posteingang](inbox.md) an, bis die vollständige Nachricht eintrifft.

### Anrufe

Die The Machine App kann auch deine Anrufe erfassen: eingehende, ausgehende, verpasste und abgelehnte Anrufe. Dabei werden die Nummer und das Land, ob der Anrufer seine Nummer verborgen hat, der vom Handy angezeigte Kontaktname, die Uhrzeit, die Dauer und die Anruf-App erfasst, sofern es nicht die Telefon-App des Handys ist.

Anrufe sind eine eigene Verbindung, getrennt von Benachrichtigungen. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Anrufe und tippe auf **Anruflisten-Zugriff erlauben**. Die App erklärt, was wohin übertragen wird. Anschließend fragt Android nach dem Zugriff auf die Anrufliste. Bei einem Handy, das nur Anrufe sendet, werden Benachrichtigungen als deaktiviert angezeigt. Deine Machine fordert dich nicht auf, sie zu aktivieren.

Zuerst werden Anrufe der letzten 30 Tage übertragen, danach neue Anrufe im Hintergrund. Anrufe werden in der Zeitleiste angezeigt und über ihre Nummer mit Personen verknüpft. Sie gehen nur an deine Machine, niemals an das Network.

Anrufe werden auf der Karte deines Handys unter **Verbindungen** angezeigt und getrennt von den Benachrichtigungen gezählt. Während das Handy Anrufe sendet, steht bei Android-Anrufen „Verbunden“ und der Name des Handys. Mit **Aufgabe öffnen** öffnest du diese Karte. Wenn du den Zugriff auf die Anrufliste deaktivierst, wird der Status „Verbunden“ entfernt, sobald sich das Handy das nächste Mal meldet.

Um das zu beenden, deaktiviere in den Android-Einstellungen den Zugriff der The Machine App auf die Anrufliste oder entferne das Handy. Bereits übertragene Anrufe bleiben erhalten.

## Was sie tun kann

Nichts auf deinem Handy. Sie liest nur Benachrichtigungen und, wenn du zustimmst, deine Anrufe.

## Verbindung herstellen

1. Installiere die The Machine App über Google Play und melde dich an.
2. Öffne in der App **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen und tippe auf **Benachrichtigungszugriff erlauben**.
3. Aktiviere The Machine auf dem Android-Bildschirm für den Benachrichtigungszugriff und kehre dann zur App zurück. Auf der Seite steht anschließend „Verbunden“.

Benachrichtigungen werden dann empfangen, sobald sie eintreffen. Wenn das Handy offline ist, speichert die App sie und sendet sie später. Die Karte trägt den Modellnamen des Handys und zeigt **Warten auf das Handy** an, bis das Handy zum ersten Mal Daten sendet.

Wenn eine Wear OS-Uhr mit demselben Android-Handy gekoppelt ist, installiere The Machine auch auf der Uhr, um Spracheingaben, deine Aufgaben und Besprechungsnotizen zu erfassen. Weitere Infos findest du unter [Wear OS-App für deine Uhr](wear-os.md).

### Oder über die OpenClaw App

Auf einer gehosteten Machine:

1. Installiere OpenClaw über Google Play auf deinem Handy.
2. Öffne im Dashboard **Verbindungen**, dann **Andere**, wähle Android-Benachrichtigungen, tippe auf **Verwende stattdessen die OpenClaw App** und dann auf **Einrichtungscode zeigen**.
3. Füge in der OpenClaw App ein Gateway hinzu und scanne den Code. Kehre zum Dashboard zurück und tippe auf **Freigeben**.
4. Erlaube den Benachrichtigungszugriff, wenn die App danach fragt. Aktiviere anschließend in den App-Einstellungen „Benachrichtigungsereignisse weiterleiten“, damit Benachrichtigungen direkt beim Eintreffen übertragen werden und nicht erst bei der Prüfung alle 10 Minuten.

Auf deinem eigenen Computer koppelst du das Handy in der OpenClaw App und führst dann `assistant connect android` aus.

## Handy entfernen

Im Dashboard: Öffne **Verbindungen**, dann Android, und tippe neben dem Handy auf **Entfernen**. Es sendet sofort nichts mehr. Noch nicht gelesene übertragene Inhalte werden ebenfalls entfernt. Bereits empfangene Inhalte bleiben erhalten. Um das Handy erneut zu verbinden, öffne in der The Machine App auf dem Handy unter **Weitere hinzufügen** den Eintrag **Android-Benachrichtigungen**. Solange die Seite **Warten auf das Handy** anzeigt, kannst du mit **Erneut versuchen** die Einrichtung neu starten.

## Handy nicht verbunden

Öffne die The Machine App auf dem Handy. Wenn auf der Karte steht, dass der Benachrichtigungszugriff deaktiviert ist, tippe in der App erneut auf **Benachrichtigungszugriff erlauben**.

Ein Handy, das über die OpenClaw App gekoppelt ist: Öffne die OpenClaw App darauf. Ein neues Handy muss zuerst gekoppelt werden:

- Auf einer gehosteten Machine: Tippe auf **Einrichtungscode zeigen** und scanne ihn in der OpenClaw App, wie unter „Verbindung herstellen“ beschrieben.
- Auf deinem eigenen Computer: Führe in einem Terminal `openclaw qr` aus und scanne dann den Code in der OpenClaw App.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann Android, **Details** und tippe auf **Trennen**. Alle Handys hören auf zu senden.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben dem Handy auf **Entfernen** tippen.

## Auf dem Handy entfernen

Deaktiviere in den Android-Einstellungen den Benachrichtigungszugriff für die The Machine App oder die OpenClaw App, oder entkopple das Handy in der OpenClaw App. Für Anrufe deaktivierst du den Zugriff der The Machine App auf die Anrufliste.
