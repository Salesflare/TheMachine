---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App mit The Machine teilen und Meetingnotizen auf Android aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
Die mobile App öffnet dein persönliches Dashboard, und du bist wie im Web angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** ganz oben in den Aufgaben schlägt dir die App vor. Im Browser deines Handys öffnet **Laden** den Store. Wenn dein Handy Desktop-Websites anzeigt, werden beide Store-Links angezeigt. Auf einem Computer erscheint ein QR-Code, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** > **Apps** findest du oben Links zu beiden Stores, auf einem Handy nur zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux. Mehr dazu unter [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffne auf einem Computer **Einstellungen** > **Apps**. Unter den Store-Links zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys. Oder gib die darunter angezeigte Adresse in der App ein. Die App fragt dich, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Unter Android bringt dich **Abmelden** unter **Einstellungen** > **Konto** zurück zum Anmeldebildschirm der App.

Wenn du dich mit einem Dienst unter **Verbindungen** anmeldest, etwa Shortcut, Notion, Slack oder Zoom, öffnet sich das Anmeldefenster deines Handys. Danach kehrst du zur App zurück. Die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreicht, teilt sie dir das mit und versucht es automatisch erneut. Auf einem Mac lädt die App die Seite auch automatisch neu, wenn das Fenster nach dem Ruhezustand wieder leer ist. Eine Nachricht, die du gerade im Chat schreibst, wird ebenfalls wiederhergestellt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder den zugehörigen Chat.

Der Link **In The Machine öffnen** im Text einer TickTick-Kopie öffnet die Aufgabe ebenfalls in der App.

Andere Links zu deinem Dashboard, Links zur Machine einer anderen Person und Links, die nicht mit der App verknüpft sind, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser. Eine App kann nur Adressen für sich beanspruchen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den zugehörigen Inhalt zu öffnen: Eine Aufgabe erscheint hervorgehoben in deiner Liste, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übermittelt. Diese übermitteln nur eine feste Meldung, etwa „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine Machine nach dem Aufgabentitel und dem nächsten Schritt, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag um 10:00 Uhr passt“. Die Morgenübersicht zeigt, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt seine ersten Punkte, eine Aktualisierung aus einer Fleet zeigt, was passiert ist. Wenn die App deine Machine nicht erreicht, bleibt die feste Meldung stehen. Unter Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung bietet **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen**, wenn du eine Aufgabe noch nicht begonnen hast. Diese Optionen funktionieren, sobald du dein Handy entsperrt hast, ohne dass du die App öffnen musst. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Die Benachrichtigung verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal ob hier oder an anderer Stelle.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt dort, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** > **Sicherheit** ausgeschaltet ist, wird weiterhin die feste Meldung angezeigt. Dasselbe gilt, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen verbirgt. Wenn es nichts anzuzeigen gibt, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, solange du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen** > **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** werden die Benachrichtigungen für dieses Handy ausgeschaltet. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

Tippe auf deinem Handy unter **Dieses Gerät** auf **Test senden**. Wenn der Test meldet, dass Benachrichtigungen ausgeschaltet sind, und **Einschalten** erscheint, tippe darauf, um dieses Handy erneut einzurichten.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, wie du es selbst formulieren würdest.
- „Was ist mit jemandem offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“ per E-Mail, Chat oder in einem Dokument: Siri zeigt und liest vor, an wen er geht, den Betreff, den vollständigen Entwurf und seine Anhänge. Dann bittet Siri dich um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du ihn im Chat der Aufgabe noch **Rückgängig** machen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri die neue Version vor und fragt erneut nach. In der Aktivität steht, dass er mit Siri freigegeben wurde.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür brauchst du eine Machine mit der neuesten Version.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App deine Aufgaben erreichen. Die App erklärt das zuerst und öffnet dann die Android-Einstellungen, in denen du den Benachrichtigungszugriff erlauben kannst. Mehr dazu unter [Android-Benachrichtigungen](android.md).

## Meetingnotizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Um die Funktion außerhalb der App zu öffnen, halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst auch die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen oder das Widget zu deinem Startbildschirm hinzufügen.

Die Aufnahme läuft bei ausgeschaltetem Bildschirm und auch dann weiter, wenn du eine andere App verwendest. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen** an. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Die Aufnahme kann bis zu 2 Stunden dauern.

Deine Machine wandelt die Aufnahme in Meetingnotizen und Nachfassaufgaben um, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Meeting in deinem Kalender zu diesem Zeitpunkt stattfindet, werden die Notizen nach diesem Meeting benannt. Jeder 30-sekündige Clip wird vom Handy gelöscht, sobald deine Machine ihn erhalten hat.

Zu Beginn eines persönlichen Meetings in deinem Kalender fragt dein Handy **„<meeting> aufnehmen?“**, wenn eine andere Person daran teilnimmt und es keinen Videolink gibt. Tippe darauf, um **Meeting aufnehmen** mit dem Namen dieses Meetings zu öffnen. Tippe dann auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Du kannst **Persönliche Meetings zur Aufnahme vorschlagen** auf demselben Bildschirm ausschalten.

Ohne Verbindung bleibt die Aufnahme auf deinem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt. Mit **Verwerfen** wird die ausstehende Aufnahme vom Handy und aus der Liste entfernt. Wenn sie nicht entfernt werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn die App während der Aufnahme geschlossen wird, bleibt das bis dahin Aufgenommene erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Liste für deine Aufgaben (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Meetingnotizen. Mehr dazu unter [Wear OS-App für die Uhr](wear-os.md).

## Inhalte mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine. Es öffnet sich eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien. Prüfe die Angaben, füge bei Bedarf ein Datum hinzu und lege die Aufgabe an. Es wird nichts hinzugefügt, bevor du das tust.

Auf einem iPhone oder iPad kannst du mehrere Inhalte nacheinander teilen und danach die App öffnen. Sie sind dann alle dort, in der Reihenfolge, in der du sie geteilt hast. Was nicht in eine Aufgabe passt (5 Dateien), wird beim nächsten Öffnen der App angezeigt.

Auch eine einzelne Datei reicht aus, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, der nächste Schritt und das Datum. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das unter Android als App installierte Dashboard kann Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** bleibt **Konto öffnen**, um dein Konto zu löschen.
