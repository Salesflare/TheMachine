---
title: Die mobile App
area: getting-started
summary: The Machine als App auf iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Teilen mit The Machine aus jeder App und auf Android aufgezeichnete Meeting-Notizen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
Die mobile App öffnet dein eigenes Dashboard, in dem du wie im Web mit deinem Konto angemeldet bist. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben unter Aufgaben empfiehlt dir die App. Im Browser eines Handys öffnet **Laden** den Store. Wenn dein Handy Desktop-Websites anzeigt, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** > **Apps** findest du oben Links zu beiden Stores oder auf einem Handy nur den Link zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldet dich die App mit deinem Konto an. Auf einer selbst gehosteten Machine öffnest du am Computer **Einstellungen** > **Apps**. Unter den Stores findest du **Nicht im Network?** mit einem Code. Installiere die App und scanne den Code mit der Kamera deines Handys. Oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach deiner Zustimmung, bevor sie sich verbindet. Die Anmeldung bei deiner Machine gilt weiterhin.

Wenn du unter **Verbindungen** bei einem Dienst wie Shortcut, Notion, Slack oder Zoom auf **Mit ... anmelden** tippst, öffnet sich das Anmeldefenster deines Handys. Danach kommst du zur App zurück und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, zeigt sie das an und versucht es automatisch noch einmal. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer ist. Eine Chat-Nachricht, die du gerade geschrieben hast, wird ebenfalls wieder angezeigt. Auf einem Mac oder einem iPad mit Tastatur lädt Cmd+R die Seite erneut.

## Links öffnen die App

Auf einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy antippst. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder ihren Chat.

Andere Links zu deinem Dashboard, Links zu einer Machine von jemand anderem und alle Links, die nicht mit der App geöffnet werden können, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser: Eine App kann nur Adressen übernehmen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den entsprechenden Inhalt zu öffnen: Eine Aufgabe erscheint hervorgehoben in deiner Liste, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet Aufgaben und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine weitergegeben. Übertragen wird nur ein fester Text wie „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine eigene Machine nach dem Aufgabentitel und dem nächsten Schritt, zum Beispiel „Sam antworten“ mit „Sam schreiben: Dienstag um 10:00 passt“. Für die Morgenübersicht werden offene Aufgaben und die Uhrzeit deines ersten Meetings abgerufen, für das Team-Briefing die ersten Punkte und für ein Fleet-Update die Neuigkeiten. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben warten, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung bietet **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine Aufgabe, mit der du noch nicht begonnen hast. Diese Aktionen funktionieren, sobald du dein Handy entsperrt hast, auch ohne die App zu öffnen. Zum Senden und für letzte Schritte wird immer die App geöffnet. Für jede Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder zurückgestellt ist, verschwindet die Benachrichtigung, egal wo du das getan hast.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt stehen, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** > **Sicherheit** ausgeschaltet ist, wird weiterhin nur der feste Text angezeigt. Dasselbe gilt für einen Sperrbildschirm, auf dem Benachrichtigungsinhalte ausgeblendet sind. Wenn nichts angezeigt werden darf, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eintreffen einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Für Benachrichtigungen gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen** > **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** schaltest du die Benachrichtigungen für dieses Handy aus. Für Benachrichtigungen auf einer selbst gehosteten Machine ist The Machine Network erforderlich. Die App funktioniert auch ohne sie.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Nenne in deiner Anfrage den Namen der App, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen er geht, den Betreff, den gesamten Entwurf und seine Anhänge und liest alles vor. Danach bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. In der Aufgabe kannst du im Chat noch auf **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri dir die neue Version vor und fragt erneut nach. In der Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Deine Machine muss auf dem neuesten Stand sein.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch Benachrichtigungen von deinem Handy an deine Machine weiterleiten, damit Nachrichten aus jeder App in deinen Aufgaben landen. Zuerst erklärt die App die Funktion und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Oder füge die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen oder das Widget zum Startbildschirm hinzu. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting zu sagen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. In der Benachrichtigung siehst du die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen**. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Die Aufnahme kann bis zu 2 Stunden dauern.

Deine Machine wandelt die Aufnahme wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes) in Meeting-Notizen und Nachfassaufgaben um. Wenn genau ein Kalendereintrag zur Aufnahmezeit passt, verwendet sie dessen Namen für die Notizen. Jeder 30-Sekunden-Clip wird vom Handy gelöscht, sobald deine Machine ihn erhalten hat.

Ohne Verbindung bleibt die Aufnahme auf dem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Wenn du die App während der Aufnahme schließt, wird das bis dahin Aufgenommene gespeichert und gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Du musst dich nicht separat anmelden. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Liste deiner Aufgaben (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Meeting-Notizen. Siehe [Wear OS-App](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Es öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Überprüfe alles, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Hinzugefügt wird erst etwas, wenn du das bestätigst.

Auch eine einzelne Datei reicht aus, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text eines PDFs und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Das auf Android als App installierte Dashboard kann ebenfalls Inhalte empfangen, die du teilst. Wähle es einfach wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** findest du weiterhin **Konto öffnen**, um dein Konto zu löschen.
