---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App mit The Machine teilen und Besprechungsnotizen auf Android aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
Die mobile App öffnet dein eigenes Dashboard, mit derselben Anmeldung wie im Web. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in den Aufgaben schlägt dir die App vor. Im Browser eines Handys öffnet **Laden** den Store. Auf einem Handy, das Desktop-Websites anzeigt, siehst du beide Store-Links. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen**, **Apps** findest du oben beide Stores oder auf einem Handy nur den Store für dein Gerät. Auf einem Computer gibt es dort außerdem die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen**, **Apps**. Unter den Stores findest du unter **Nicht im Network?** einen Code. Installiere die App und scanne den Code mit der Kamera deines Handys. Du kannst auch die darunter angezeigte Adresse in die App eingeben. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine gilt weiterhin.

Wenn du dich über **Anmelden mit** bei einem Dienst unter **Verbindungen** anmeldest (Shortcut, Notion, Slack, Zoom und andere), öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, weist sie dich darauf hin und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Nachricht, die du gerade im Chat geschrieben hast, ist dann ebenfalls wieder da. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder den zugehörigen Chat.

Andere Links zu deinem Dashboard, Links zu einer Machine von jemand anderem und Links, die nicht mit der App verknüpft sind, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser: Eine App kann nur Adressen für sich beanspruchen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den passenden Inhalt zu öffnen: Eine Aufgabe erscheint hervorgehoben in deiner Liste, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übermittelt. Diese Dienste senden nur einen festen Text, zum Beispiel „Eine Aufgabe braucht deine Aufmerksamkeit“.

Dann fragt die App deine Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ und „Sam schreiben: Dienstag um 10:00 passt“. Die Morgenübersicht enthält die anstehenden Aufgaben und die Uhrzeit deines ersten Meetings, das Team-Briefing die ersten Punkte und ein Fleet-Update die Neuigkeiten. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben auf dich warten, zum Beispiel „2 Aufgaben brauchen deine Aufmerksamkeit“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen**, wenn du die Aufgabe noch nicht begonnen hast. Diese Aktionen funktionieren, nachdem du dein Handy entsperrt hast, ohne dass du die App öffnen musst. Zum Senden und für letzte Schritte wird immer die App geöffnet. Pro Aufgabe gibt es eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder zurückgestellt ist, verschwindet die Benachrichtigung, egal ob du das hier oder an anderer Stelle machst.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt so lange bestehen, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du damit bis zum nächsten Öffnen der App warten.

Wenn **Text in Benachrichtigungen** unter **Einstellungen**, **Sicherheit** deaktiviert ist, bleibt der feste Text stehen. Dasselbe gilt, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen ausblendet. Wenn keine weiteren Details angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Für Push-Benachrichtigungen gelten dieselben Regeln wie im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen**, **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** stoppst du die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine braucht dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der App Kurzbefehle.

- „Eine Aufgabe hinzufügen“, in deinen eigenen Worten.
- „Was ist bei jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst nach Fälligkeit.
- „Eine Aufgabe zurückstellen“ (bis morgen) oder „Eine Aufgabe als erledigt markieren“.
- „Einen Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Danach bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du in der Aufgabe im Chat noch **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri die neue Version vor und fragt noch einmal nach. In der Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn das Handy entsperrt ist. Deine Machine muss auf dem neuesten Stand sein.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App in deinen Aufgaben landen. Die App erklärt zuerst, worum es geht, und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Besprechungsnotizen aufnehmen (Android)

Halte das Symbol von The Machine gedrückt und tippe auf **Besprechung aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen in der Besprechung mitzuteilen, dass du aufnimmst. Die Aufnahme startet erst, wenn du auf **Aufnahme starten** tippst.

Die Aufnahme läuft auch weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. In der Benachrichtigung siehst du die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen**. Bei einem Anruf wird die Aufnahme angehalten und nach dem Anruf fortgesetzt. Du kannst bis zu 2 Stunden Audio aufnehmen.

Deine Machine macht daraus Besprechungsnotizen und Nachfassaufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau eine Kalenderbesprechung zur Aufnahmezeit stattfindet, übernimmt sie deren Namen für die Notizen. Sobald deine Machine jeden 30-Sekunden-Clip erhalten hat, wird er vom Handy gelöscht.

Ohne Verbindung bleibt die Aufnahme auf dem Handy und wird gesendet, sobald du wieder online bist. Unter **Besprechung aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Wenn du die App während der Aufnahme schließt, bleibt das bis dahin Aufgenommene erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt vom Handgelenk aus, eine Komplikation, eine Kachel und eine Liste deiner Aufgaben (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Besprechungsnotizen. Siehe [Wear OS-App](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Es öffnet sich eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien. Überprüfe sie, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Bis dahin wird nichts hinzugefügt.

Auch eine einzelne Datei, etwa eine Rechnung oder ein Brief, reicht aus. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, der nächste Schritt und das Fälligkeitsdatum. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** bleibt **Konto öffnen**, damit du dein Konto löschen kannst.
