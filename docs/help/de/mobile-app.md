---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben und Teilen aus jeder App mit The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
Die mobile App öffnet dein persönliches Dashboard. Du bist dort wie im Web angemeldet. Lade sie im [App Store](https://apps.apple.com/app/id6829875215) für iPhone und iPad oder bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) für Android herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben unter Aufgaben weist dich darauf hin. Im Browser deines Handys öffnet **Laden** den Store. Wenn dein Handy Desktop-Websites anzeigt, werden beide Store-Links angezeigt. Auf einem Computer erscheint ein QR-Code, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** findest du bei **Apps** oben beide Stores oder auf einem Handy nur den Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux. Mehr dazu: [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** und dann **Apps**. Unter den Stores zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Wenn du unter **Verbindungen** bei einem Dienst wie Shortcut, Notion, Slack oder Zoom auf **Mit … anmelden** tippst, wird das Anmeldefenster deines Handys geöffnet. Danach bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, zeigt sie das an und versucht es automatisch erneut. Auf einem Mac lädt die App die Seite außerdem automatisch neu, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, wird ebenfalls wieder angezeigt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die jeweilige Aufgabe oder ihren Chat.

Andere Links zu deinem Dashboard, Links zur Machine einer anderen Person und alle Links, die nicht in der App geöffnet werden, öffnen wie bisher den Browser. Links zu einer selbst gehosteten Machine öffnen weiterhin im Browser: Eine App kann nur Adressen übernehmen, für die sie entwickelt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den zugehörigen Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird weder an Apple oder Google noch an den Dienst von The Machine weitergegeben. Diese übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ mit „Sam schreiben: Dienstag um 10:00 passt“. Die Morgenübersicht zeigt, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt die ersten Einträge und ein Fleet-Update, was passiert ist. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen**, wenn du mit einer Aufgabe noch nicht begonnen hast. Diese Aktionen funktionieren nach dem Entsperren deines Handys, ohne dass du die App öffnen musst. Zum Senden und für die letzten Schritte wird die App immer geöffnet. Pro Aufgabe gibt es eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sie verschwindet, sobald die Aufgabe erledigt oder hier oder anderswo zurückgestellt wurde.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt sichtbar, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn **Text in Benachrichtigungen** unter **Einstellungen**, **Sicherheit** ausgeschaltet ist, bleibt der feste Text erhalten. Dasselbe gilt, wenn dein Sperrbildschirm den Benachrichtigungsinhalt ausblendet. Wenn die Benachrichtigung nichts anzeigen darf, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Für sie gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl pro Art unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen**, **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** werden die Benachrichtigungen für dieses Handy ausgeschaltet. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ganz ohne Einrichtung. Sag den Namen der App in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der App „Kurzbefehle“.

- „Eine Aufgabe hinzufügen“, mit deinen eigenen Worten.
- „Was ist bei jemandem noch offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst mit dem frühesten Fälligkeitsdatum.
- „Eine Aufgabe zurückstellen“ (bis morgen) oder „Eine Aufgabe als erledigt markieren“.
- „Einen Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Danach bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du im Chat der Aufgabe noch **Rückgängig** wählen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. In der Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür ist eine Machine mit der neuesten Version erforderlich.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App deine Aufgaben erreichen. Die App erklärt das zuerst und öffnet dann die Android-Einstellungen, in denen du den Benachrichtigungszugriff erlauben kannst. Mehr dazu: [Android-Benachrichtigungen](android.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Daraufhin wird eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien geöffnet. Prüfe die Inhalte, füge bei Bedarf ein Datum hinzu und speichere die Aufgabe. Erst dann wird etwas hinzugefügt.

Auch eine einzelne Datei reicht, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und welches Datum dafür gilt. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Du kannst Inhalte auch mit dem Dashboard teilen, wenn es auf Android als App installiert ist. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** findest du weiterhin unter **Einstellungen**, um dein Konto zu löschen.
