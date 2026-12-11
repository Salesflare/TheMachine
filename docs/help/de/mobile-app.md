---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App mit The Machine teilen und Meeting-Notizen auf Android aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
Die mobile App öffnet dein persönliches Dashboard. Du bist dort wie im Web angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** ganz oben in „Aufgaben“ empfiehlt dir die App. Im Browser deines Handys öffnet **Laden** den Store. Ist dein Handy so eingestellt, dass es Desktop-Websites anzeigt, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter „**Einstellungen**“ > „**Apps**“ findest du oben Links zu beiden Stores oder auf einem Handy nur den Link zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux. Mehr dazu unter [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du am Computer „**Einstellungen**“ > „**Apps**“. Unter den Stores findest du unter „**Nicht im Network?**“ einen Code. Installiere die App und scanne den Code mit der Kamera deines Handys. Oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine gilt weiterhin.

Unter Android bringt dich „**Abmelden**“ unter „**Einstellungen**“ > „**Konto**“ zurück zum Anmeldebildschirm der App.

Wenn du dich unter „Verbindungen“ mit einem Dienst verbindest (Shortcut, Notion, Slack, Zoom und andere), öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App. Die neue Verbindung wird automatisch unter „Verbindungen“ angezeigt.

Wenn die App deine Machine nicht erreicht, zeigt sie das an und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, erscheint dann ebenfalls wieder. Auf einem Mac oder iPad mit Tastatur kannst du die Seite mit Cmd+R neu laden.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für „In The Machine öffnen“ oder „**Chat**“ bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die entsprechende Aufgabe oder ihren Chat.

Andere Links zu deinem Dashboard, Links zu einer fremden Machine und alle Links, die nicht in der App geöffnet werden können, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser. Eine App kann nur Adressen übernehmen, für die sie entwickelt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den passenden Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, die Morgenübersicht öffnet den heutigen Tag im „Kalender“, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine weitergegeben. Diese übertragen nur einen festen Text, zum Beispiel „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine Machine nach dem Titel der Aufgabe und dem nächsten Schritt, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag um 10:00 Uhr passt“. Die Morgenübersicht zeigt, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt seine ersten Punkte, eine Fleet-Aktualisierung zeigt, was passiert ist. Wenn die App deine Machine nicht erreicht, bleibt der feste Text stehen. Unter Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung enthält „Zurückstellen“ (bis morgen) und „Als erledigt markieren“. Bei einer noch nicht begonnenen Aufgabe gibt es außerdem „**Ausführen**“. Die Aktionen funktionieren, sobald du dein Handy entsperrt hast, auch ohne die App zu öffnen. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Für jede Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Die Benachrichtigung verschwindet, sobald die Aufgabe erledigt oder zurückgestellt ist, egal wo du das tust.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung „**Erledigt**“ und was passiert ist. Sie bleibt bestehen, bis du unter „Aufgaben“ auf „**Verstanden**“ tippst. Auf dem iPhone kannst du damit bis zum nächsten Öffnen der App warten.

Wenn „**Text in Benachrichtigungen**“ unter „**Einstellungen**“ > „**Sicherheit**“ deaktiviert ist, bleibt nur der feste Text sichtbar. Das gilt auch, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen ausblendet. Wenn keine Inhalte angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy beim Eingang einer Benachrichtigung deine Machine nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter „**Einstellungen**“ > „**Benachrichtigungen**“ als „**Handy mit der App**“ angezeigt. Mit „**Entfernen**“ deaktivierst du die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine braucht dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne in deiner Anfrage den Namen der App, zum Beispiel „Aufgabe in The Machine hinzufügen“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Aufgabe hinzufügen“, in deinen eigenen Worten.
- „Was ist bei jemandem offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Aufgabe zurückstellen“ (bis morgen) oder „Aufgabe als erledigt markieren“.
- „Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und die Anhänge und liest alles vor. Dann bittet Siri dich um Bestätigung. Nach 10 Sekunden wird der Entwurf gesendet. Inzwischen kannst du in der Aufgabe unter „Chat“ noch „**Rückgängig**“ wählen. Wurde der Entwurf zwischenzeitlich geändert, liest Siri die neue Fassung vor und fragt erneut nach. In der Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Deine Machine muss die aktuelle Version verwenden.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App deine Aufgaben erreichen. Die App erklärt dir zuerst, was dabei passiert, und öffnet dann die Android-Einstellungen, in denen du den Zugriff auf Benachrichtigungen erlauben kannst. Mehr dazu unter [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle „**Meeting aufnehmen**“. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf „Aufnahme starten“ tippst.

Um die Funktion außerhalb der App zu öffnen, halte das Symbol von The Machine gedrückt und tippe auf „**Meeting aufnehmen**“. Du kannst auch die Kachel „**Meeting aufnehmen**“ zu den Schnelleinstellungen oder als Widget zum Startbildschirm hinzufügen.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. In der Benachrichtigung siehst du die Dauer sowie „**Pausieren**“ oder „**Fortsetzen**“ und „**Stoppen**“. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Die Aufnahme kann bis zu 2 Stunden lang sein.

Deine Machine erstellt daraus Meeting-Notizen und Nachfassaufgaben, wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Meeting im Kalender zur Aufnahmezeit stattfindet, werden die Notizen danach benannt. Sobald deine Machine die Aufnahme hat, wird jeder 30-Sekunden-Clip vom Handy gelöscht.

Zu Beginn eines persönlichen Meetings in deinem Kalender fragt dein Handy „**<meeting> aufnehmen?**“, wenn eine andere Person am Meeting teilnimmt und kein Videolink eingetragen ist. Tippe darauf, um „**Meeting aufnehmen**“ mit dem Namen des Meetings zu öffnen, und dann auf „Aufnahme starten“. Die Notizen werden diesem Meeting zugeordnet. Deaktiviere „Persönliche Meetings zur Aufnahme vorschlagen“ auf demselben Bildschirm, um diese Vorschläge auszuschalten.

Ohne Verbindung bleibt die Aufnahme auf dem Handy, bis du wieder online bist. Unter „**Meeting aufnehmen**“ wird sie mit „**Jetzt senden**“ und „**Verwerfen**“ aufgeführt. Mit „**Verwerfen**“ entfernst du die ausstehende Aufnahme vom Handy und aus der Liste. Wenn sie nicht entfernt werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn du die App während einer Aufnahme schließt, wird alles, was bis dahin aufgenommen wurde, gespeichert und gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Aufgabenliste („Sprechen“, „Als erledigt markieren“ und „Zurückstellen“) sowie die Aufnahme von Meeting-Notizen. Mehr dazu unter [Wear OS-App für deine Uhr](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine. Es öffnet sich eine „Neue Aufgabe“ mit dem Text, Link oder den Dateien, die du geteilt hast. Prüfe die Inhalte, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Erst dann wird etwas hinzugefügt.

Auch eine einzelne Datei reicht, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einem PDF und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und das Fälligkeitsdatum. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das als App installierte Dashboard unter Android kann Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter „**Einstellungen**“ findest du weiterhin „**Konto öffnen**“, um dein Konto zu löschen.
