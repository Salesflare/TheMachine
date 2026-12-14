---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Teilen mit The Machine aus jeder App und auf Android aufgezeichnete Meeting-Notizen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
Die mobile App öffnet dein eigenes Dashboard, mit derselben Anmeldung wie im Web. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ schlägt dir die App vor. Im Browser eines Handys öffnet **Laden** den Store. Auf einem Handy, das Desktop-Websites anzeigt, werden beide Store-Links eingeblendet. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** und **Apps** findest du oben beide Stores oder auf einem Handy nur den Store für dein Handy. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** und **Apps**. Unter den Stores zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys. Du kannst auch die darunter angezeigte Adresse in die App eingeben. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Unter Android bringt dich **Abmelden** in **Einstellungen** und **Konto** zurück zum Anmeldebildschirm der App.

Wenn du unter **Verbindungen** bei einem Dienst wie Shortcut, Notion, Slack oder Zoom auf **Mit anmelden** tippst, öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, weist sie dich darauf hin und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, wird dabei ebenfalls wiederhergestellt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard auf deinem Handy die App. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die jeweilige Aufgabe oder ihren Chat.

Andere Links zu deinem Dashboard, Links zur Machine anderer Personen und Links, für die es keinen App-Link gibt, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser: Eine App kann nur Adressen übernehmen, für die sie entwickelt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den zugehörigen Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine weitergeleitet. Diese Dienste übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe braucht dich“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ mit „Sam schreiben: Dienstag um 10:00 Uhr passt“. Die Morgenübersicht zeigt an, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt seine ersten Punkte, eine Fleet-Aktualisierung zeigt, was passiert ist. Wenn die App deine Machine nicht erreicht, bleibt der feste Text stehen. Unter Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine noch nicht begonnene Aufgabe. Diese Aktionen funktionieren, sobald du dein Handy entsperrt hast, auch ohne die App zu öffnen. Zum Senden und für die letzten Schritte wird immer die App geöffnet. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder hier oder anderswo zurückgestellt wurde, verschwindet die Benachrichtigung.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt stehen, bis du unter „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du damit bis zum nächsten Öffnen der App warten.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** und **Sicherheit** ausgeschaltet ist, bleibt der feste Text stehen. Das gilt auch für einen Sperrbildschirm, der Benachrichtigungsinhalte ausblendet. Wenn keine Details angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen** und **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** schaltest du die Benachrichtigungen für dieses Handy aus. Für Benachrichtigungen auf einer selbst gehosteten Machine ist The Machine Network erforderlich. Die App funktioniert auch ohne sie.

Tippe auf deinem Handy unter **Dieses Gerät** auf **Test senden**. Wenn beim Test angezeigt wird, dass Benachrichtigungen ausgeschaltet sind, und **Einschalten** erscheint, tippe darauf, um dieses Handy erneut einzurichten.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne in deiner Anfrage den App-Namen, zum Beispiel „Eine Aufgabe in The Machine hinzufügen“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Eine Aufgabe hinzufügen“, ganz nach deinen eigenen Worten.
- „Was ist mit einer Person offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Eine Aufgabe zurückstellen“ (bis morgen) oder „Eine Aufgabe als erledigt markieren“.
- „Einen Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge, liest alles vor und bittet dich dann um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du im Chat der Aufgabe noch **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. In der Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Deine Machine muss auf dem neuesten Stand sein.

## Benachrichtigungen auf deinem Handy (Android)

Die Android-App kann auch Benachrichtigungen von deinem Handy an deine Machine weiterleiten, damit Nachrichten aus jeder App deine Aufgaben erreichen. Sie erklärt dir zuerst, was dabei passiert, und öffnet dann die Android-Einstellungen, um den Zugriff auf Benachrichtigungen zu erlauben. Siehe [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Um die Funktion außerhalb der App zu öffnen, halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst auch die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen oder das Widget zum Startbildschirm hinzufügen.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen**. Bei einem Anruf wird die Aufnahme pausiert und nach dem Anruf fortgesetzt. Es können bis zu 2 Stunden Audio aufgenommen werden.

Deine Machine macht daraus Meeting-Notizen und Nachfassaufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Kalendereintrag in die Aufnahmezeit fällt, benennt sie die Notizen nach diesem Meeting. Sobald deine Machine einen 30-Sekunden-Abschnitt erhalten hat, wird er vom Handy gelöscht.

Wenn ein persönliches Meeting mit einer anderen Person in deinem Kalender beginnt und keinen Video-Link hat, fragt dein Handy: **„<meeting> aufnehmen?“**. Tippe darauf, um **Meeting aufnehmen** mit dem Namen des Meetings zu öffnen. Tippe dann auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Auf demselben Bildschirm kannst du **Persönliche Meetings zur Aufnahme vorschlagen** ausschalten.

Ohne Verbindung bleibt die Aufnahme auf deinem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Mit **Verwerfen** entfernst du die wartende Aufnahme vom Handy und aus der Liste. Wenn sie nicht entfernt werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn du die App während der Aufnahme schließt, bleibt das bis dahin Aufgenommene erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher, für die du dich nicht separat anmelden musst. Damit kannst du [Live sprechen](talk-live.md#on-your-watch), eine Komplikation und Kachel verwenden, deine Aufgaben als Liste ansehen (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) und Meeting-Notizen aufnehmen. Siehe [Wear OS-App für deine Uhr](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Es öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Überprüfe alles, füge bei Bedarf ein Datum hinzu und speichere die Aufgabe. Erst dann wird etwas hinzugefügt.

Auch eine einzelne Datei reicht aus, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann geteilte Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** findest du weiterhin unter **Einstellungen**. Dort kannst du dein Konto löschen.
