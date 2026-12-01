---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben und Teilen aus jeder App an The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
Die mobile App öffnet dein persönliches Dashboard. Du bist wie im Web mit deinem Konto angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in den Aufgaben weist dich darauf hin. Im Browser eines Handys öffnet **Laden** den Store. Auf einem Handy, das Desktop-Websites anzeigt, erscheinen Links zu beiden Stores. Am Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** findest du bei **Apps** oben Links zu beiden Stores oder auf einem Handy nur zum Store deines Handys. Am Computer gibt es dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du am Computer **Einstellungen** und **Apps**. Unter den Store-Links zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys. Du kannst auch die darunter angezeigte Adresse in die App eingeben. Die App fragt dich, bevor sie die Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Wenn du dich über **Mit** einem Dienst unter **Verbindungen** (Shortcut, Notion, Slack, Zoom und andere) anmeldest, öffnet sich das Anmeldefenster deines Handys. Danach kehrst du zur App zurück. Die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, teilt sie dir das mit und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, erscheint ebenfalls wieder. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob Benachrichtigungen erlaubt sind. Tippe auf eine Benachrichtigung, um den zugehörigen Inhalt zu öffnen: Eine Aufgabe erscheint hervorgehoben in deiner Liste, die Morgenübersicht öffnet den **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird weder an Apple noch an Google oder den Dienst von The Machine übermittelt. Sie übermitteln nur eine feste Zeile, zum Beispiel „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App deine Machine nach dem Aufgabentitel und dem nächsten Schritt, zum Beispiel „Sam antworten“ mit „Sam schreiben: Dienstag um 10:00 passt“. Die Morgenübersicht zeigt, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt die ersten Punkte und ein Fleet-Update, was passiert ist. Wenn die App deine Machine nicht erreichen kann, bleibt die feste Zeile stehen. Auf Android steht dort, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung bietet **Zurückstellen** (bis morgen), **Als erledigt markieren** und bei noch nicht begonnenen Aufgaben **Ausführen**. Diese Aktionen funktionieren, nachdem du dein Handy entsperrt hast, ohne dass du die App öffnen musst. Zum Senden und für abschließende Schritte wird die App immer geöffnet. Pro Aufgabe gibt es eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder zurückgestellt ist, verschwindet die Benachrichtigung, egal wo du die Aktion ausführst.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt bestehen, bis du in den Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn du **Text in Benachrichtigungen** unter **Einstellungen** und **Sicherheit** deaktivierst, bleibt die feste Zeile sichtbar. Dasselbe gilt, wenn dein Sperrbildschirm den Benachrichtigungsinhalt ausblendet. Wenn keine weiteren Informationen angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eintreffen einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl pro Art unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard nutzt.

Jedes Handy mit der App wird unter **Einstellungen** und **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** werden die Benachrichtigungen für dieses Handy deaktiviert. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne in deiner Anfrage den Namen der App, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, mit deinen eigenen Worten.
- „Was ist mit jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den gesamten Entwurf und seine Anhänge und liest alles vor. Danach bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du in der Aufgabe im Chat noch auf **Rückgängig** tippen. Wenn der Entwurf inzwischen geändert wurde, liest Siri die neue Fassung vor und fragt erneut nach. In der Aktivität wird angezeigt, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür muss Machine auf dem neuesten Stand sein.

## Benachrichtigungen auf deinem Handy (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App in deinen Aufgaben landen. Sie erklärt dir zuerst, worum es geht, und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Weitere Informationen findest du unter [Android-Benachrichtigungen](android.md).

## An The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Es öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Überprüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Hinzugefügt wird erst etwas, wenn du das bestätigst.

Du kannst auch nur eine Datei teilen, zum Beispiel eine Rechnung oder einen Brief. Deine Machine liest den Text einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte entgegennehmen: Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** findest du weiterhin unter **Einstellungen**, um dein Konto zu löschen.
