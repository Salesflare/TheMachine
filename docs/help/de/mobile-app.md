---
title: Die mobile App
area: getting-started
summary: The Machine als App auf iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App mit The Machine teilen und Besprechungsnotizen auf Android aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
Die mobile App öffnet dein eigenes Dashboard, angemeldet mit demselben Konto wie im Web. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in den Aufgaben schlägt dir die App vor. Im Browser eines Handys öffnet **Laden** den Store. Wenn auf einem Handy Desktop-Websites angezeigt werden, erscheinen beide Store-Links. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen**, **Apps** findest du beide Stores ganz oben, oder auf einem Handy nur den Store für dein Handy. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldet sich die App mit deinem Konto an. Öffne bei einer selbst gehosteten Machine auf einem Computer **Einstellungen**, **Apps**: Unter den Stores zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine gilt weiterhin.

Wenn du unter **Verbindungen** bei einem Dienst (Shortcut, Notion, Slack, Zoom und anderen) **Mit … anmelden** auswählst, öffnet sich auf deinem Handy die Anmeldeseite des Dienstes. Sobald du dort fertig bist, bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreicht, zeigt sie das an und versucht es von selbst erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Nachricht, die du gerade im Chat geschrieben hast, ist dann ebenfalls wieder da. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die entsprechende Aufgabe oder den dazugehörigen Chat.

Andere Links zu deinem Dashboard, Links zu der Machine einer anderen Person und alle Links, wenn die App nicht installiert ist, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser: Eine App kann nur Adressen öffnen, für die sie eingerichtet wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den passenden Inhalt zu öffnen: Eine Aufgabe wird hervorgehoben in deiner Liste angezeigt, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage aus einer Fleet öffnet die dazugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übertragen. Diese übertragen nur einen festen Text, zum Beispiel „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ und „Sam schreiben: Dienstag um 10:00 passt“. Die Morgenübersicht zeigt, was ansteht, und die Uhrzeit deines ersten Termins. Das Team-Briefing zeigt die ersten Punkte und ein Fleet-Update, was passiert ist. Wenn die App deine Machine nicht erreicht, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine Aufgabe, mit der noch nicht begonnen wurde. Diese Aktionen funktionieren, sobald du dein Handy entsperrst, ohne dass du die App öffnen musst. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es eine Benachrichtigung: „Wird vorbereitet“ wechselt zu „Bereit“. Die Benachrichtigung verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal wo.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt so lange stehen, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das auch beim nächsten Öffnen der App erledigen.

Wenn **Text in Benachrichtigungen** unter **Einstellungen**, **Sicherheit** deaktiviert ist, wird weiterhin nur der feste Text angezeigt. Dasselbe gilt für einen Sperrbildschirm, der den Inhalt von Benachrichtigungen ausblendet. Wenn keine Details angezeigt werden können, steht dort „Zum Öffnen tippen“. Wenn dein Handy beim Eingang einer Benachrichtigung deine Machine nicht erreicht, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen**, **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** deaktivierst du die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine braucht dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Dann bittet Siri dich um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du ihn im Chat der Aufgabe noch **Rückgängig** machen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri die neue Version vor und fragt erneut nach. Unter Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür brauchst du eine Machine mit der neuesten Version.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch Benachrichtigungen von deinem Handy an deine Machine weiterleiten, damit Nachrichten aus jeder App in deinen Aufgaben landen. Die App erklärt die Funktion zuerst und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Besprechungsnotizen aufnehmen (Android)

Halte das Symbol von The Machine gedrückt und tippe auf **Besprechung aufnehmen**. Du kannst auch die Kachel **Besprechung aufnehmen** zu den Schnelleinstellungen oder das Widget zum Startbildschirm hinzufügen. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen in der Besprechung zu sagen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. In der Benachrichtigung siehst du die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen**. Bei einem Anruf wird die Aufnahme pausiert und nach Ende des Anrufs fortgesetzt. Es können bis zu 2 Stunden Audio aufgenommen werden.

Deine Machine erstellt daraus Besprechungsnotizen und Nachfassaufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn zu diesem Zeitpunkt genau ein Kalendereintrag stattfindet, benennt sie die Notizen nach dieser Besprechung. Sobald deine Machine jeden 30-Sekunden-Clip erhalten hat, wird er vom Handy gelöscht.

Zu Beginn einer persönlichen Besprechung in deinem Kalender fragt das Handy **„<meeting> aufnehmen?“**, wenn noch jemand dabei ist und es keinen Videolink gibt. Tippe darauf, um **Besprechung aufnehmen** mit dem Namen der Besprechung zu öffnen. Tippe dann auf **Aufnahme starten**. Die Notizen werden dieser Besprechung zugeordnet. Deaktiviere auf demselben Bildschirm **Aufnahme persönlicher Besprechungen anbieten**, um diese Option auszuschalten.

Ohne Verbindung bleibt die Aufnahme auf dem Handy und wird gesendet, sobald du wieder online bist. Unter **Besprechung aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Wenn die App während der Aufnahme geschlossen wird, bleibt das bis dahin Aufgenommene erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt vom Handgelenk aus, eine Komplikation, eine Kachel und eine Liste deiner Aufgaben (**Talk**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Besprechungsnotizen. Siehe [Wear OS-App für deine Uhr](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Daraufhin öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Prüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Bis dahin wird nichts hinzugefügt.

Du kannst auch nur eine Datei teilen, zum Beispiel eine Rechnung oder einen Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes ansteht und wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** bleibt **Konto öffnen** verfügbar, um dein Konto zu löschen.
