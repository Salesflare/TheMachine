---
title: Die mobile App
area: getting-started
summary: The Machine als App auf iPhone und Android: Benachrichtigungen zu deinen Aufgaben und Teilen mit The Machine aus jeder App.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
Die mobile App öffnet dein eigenes Dashboard, angemeldet wie im Web. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** ganz oben unter **Aufgaben** empfiehlt dir die App. Im Browser eines Handys öffnet **Laden** den Store. Auf einem Handy, das Desktop-Websites anzeigt, werden beide Store-Links eingeblendet. Auf einem Computer erscheint ein QR-Code, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen**, **Apps** findest du beide Stores ganz oben oder auf einem Handy nur den Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffne auf einem Computer **Einstellungen**, **Apps**. Unter den Stores findest du unter **Nicht im Network?** einen Code. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine bleibt weiterhin erforderlich.

Wenn du dich über **Mit** einem Dienst unter **Verbindungen** (Shortcut, Notion, Slack, Zoom und andere) anmeldest, öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App, und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, teilt sie dir das mit und versucht es automatisch erneut. Auf einem Mac lädt die App die Seite außerdem automatisch neu, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Dabei wird auch eine Chat-Nachricht wiederhergestellt, die du gerade geschrieben hast. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Auf einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest, zum Beispiel **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder ihren Chat.

Andere Links zu deinem Dashboard, Links zu einer fremden Machine und alle Links, für die die App nicht geöffnet ist, werden wie bisher im Browser geöffnet. Links zu einer selbst gehosteten Machine werden weiterhin im Browser geöffnet: Eine App kann nur Adressen für sich beanspruchen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den dazugehörigen Inhalt zu öffnen: Eine Aufgabe erscheint hervorgehoben in deiner Liste, der Morgenüberblick öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet **Aufgaben** und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übertragen. Diese Dienste übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag, 10:00 Uhr passt“. Für den Morgenüberblick lädt sie, was ansteht, und die Uhrzeit deines ersten Meetings. Für das Team-Briefing lädt sie die ersten Punkte und für eine Fleet-Aktualisierung, was passiert ist. Wenn sie deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung bietet **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine Aufgabe, die noch nicht begonnen wurde. Diese Aktionen funktionieren, nachdem du dein Handy entsperrt hast, auch ohne die App zu öffnen. Zum Senden und für letzte Schritte wird immer die App geöffnet. Pro Aufgabe gibt es nur eine Benachrichtigung: Aus „Wird vorbereitet“ wird „Bereit“. Die Benachrichtigung verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal wo.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt bestehen, bis du unter **Aufgaben** auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn **Text in Benachrichtigungen** unter **Einstellungen**, **Sicherheit** deaktiviert ist, bleibt der feste Text stehen. Dasselbe gilt, wenn dein Sperrbildschirm Benachrichtigungsinhalte verbirgt. Wenn keine weiteren Informationen angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Für sie gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die jeweilige Art unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen**, **Benachrichtigungen** als **Handy mit der App** angezeigt. **Entfernen** deaktiviert die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, sortiert nach dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“ per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Anschließend bittet Siri dich um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du in dem Chat der Aufgabe noch auf **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. In der Aktivität steht, dass du ihn mit Siri freigegeben hast.

Siri funktioniert nur, wenn das Handy entsperrt ist. Dafür muss Machine auf dem neuesten Stand sein.

## Benachrichtigungen auf deinem Handy (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App deine Aufgaben erreichen. Zuerst erklärt sie dir die Funktion und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Damit kannst du [Live sprechen](talk-live.md#on-your-watch), direkt vom Handgelenk aus, sowie eine Komplikation, eine Kachel und eine Liste mit deinen Aufgaben verwenden (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**). Außerdem kannst du Meeting-Notizen aufnehmen. Siehe [Wear OS App für die Uhr](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Daraufhin öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Überprüfe den Inhalt, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Bis dahin wird nichts hinzugefügt.

Auch eine einzelne Datei genügt, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, der nächste Schritt und das Datum. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Du kannst auch über das Dashboard teilen, das auf Android als App installiert ist. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** unter **Einstellungen** bleibt verfügbar, damit du dein Konto löschen kannst.
