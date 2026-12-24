---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App mit The Machine teilen und unter Android Meeting-Notizen aufnehmen.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
Die mobile App öffnet dein eigenes Dashboard. Du bist wie im Web angemeldet. Lade sie im [App Store](https://apps.apple.com/app/id6829875215) für iPhone und iPad oder bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) für Android herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in den Aufgaben empfiehlt dir die App. Öffnest du die Seite im Browser deines Handys, führt **Laden** zum Store. Auf einem Handy, das Desktop-Websites anzeigt, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen**, **Apps** findest du beide Stores ganz oben oder auf einem Handy nur den Store für dein Handy. Auf einem Computer gibt es dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen**, **Apps**. Unter den Stores zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine gilt weiterhin.

Unter Android bringt dich **Abmelden** unter **Einstellungen**, **Konto** zurück zum Anmeldebildschirm der App.

Wenn du dich unter **Verbindungen** bei einem Dienst (**Shortcut**, **Notion**, **Slack**, **Zoom** und anderen) über **Anmelden mit** anmeldest, öffnet sich das Anmeldefenster deines Handys. Wenn du fertig bist, kehrst du zur App zurück. Die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, teilt sie dir das mit und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite außerdem automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer ist. Auch eine Chat-Nachricht, die du gerade geschrieben hast, wird wieder angezeigt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Auf einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy antippst. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder den zugehörigen Chat.

Der Link **In The Machine öffnen** im Text einer TickTick-Kopie öffnet die Aufgabe ebenfalls in der App.

Andere Links zu deinem Dashboard, Links zur Machine einer anderen Person und Links, die nicht in der App geöffnet werden, öffnen sich weiterhin wie bisher im Browser. Links zu einer selbst gehosteten Machine werden weiterhin im Browser geöffnet. Eine App kann nur Adressen öffnen, für die sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den entsprechenden Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet die Aufgaben und eine Frage zu einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine weitergeleitet. Diese übertragen nur einen festen Text, zum Beispiel „Eine Aufgabe braucht dich“.

Die App fragt dann deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag, 10:00 Uhr passt“. Die Morgenübersicht zeigt an, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt die ersten Punkte und eine Fleet-Aktualisierung, was passiert ist. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Unter Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen dich“.

Eine Benachrichtigung bietet **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine noch nicht begonnene Aufgabe. Diese Aktionen funktionieren, sobald du dein Handy entsperrt hast, auch ohne die App zu öffnen. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sie verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal ob hier oder an anderer Stelle.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist, bis du unter Aufgaben auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn **Text in Benachrichtigungen** unter **Einstellungen**, **Sicherheit** ausgeschaltet ist, wird weiterhin der feste Text angezeigt. Dasselbe gilt, wenn dein Sperrbildschirm Benachrichtigungsinhalte ausblendet. Wenn die App nichts anzeigen kann, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App erscheint unter **Einstellungen**, **Benachrichtigungen** als **Handy mit der App**. Mit **Entfernen** werden die Benachrichtigungen für dieses Handy deaktiviert. Eine selbst gehostete Machine braucht dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

Tippe auf deinem Handy unter **Dieses Gerät** auf **Test senden**. Wenn im Test steht, dass Benachrichtigungen deaktiviert sind, und **Einschalten** angezeigt wird, tippe darauf, um dieses Handy erneut einzurichten.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Sag den Namen der App in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, mit deinen eigenen Worten.
- „Was ist mit jemandem noch offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“, per E-Mail, Chat oder in einem Dokument: Siri zeigt und liest vor, an wen der Entwurf geht, den Betreff, den gesamten Entwurf und seine Anhänge. Dann bittet Siri dich um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du in der Aufgabe im Chat noch auf **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. In der Aktivität steht, dass er mit Siri freigegeben wurde.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Du brauchst eine Machine mit der neuesten Version.

## Benachrichtigungen auf deinem Handy (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus jeder App in deinen Aufgaben landen. Zuerst wird erklärt, wie das funktioniert. Danach öffnet sich die Android-Einstellung, in der du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Um die Funktion außerhalb der App zu öffnen, halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst auch die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen hinzufügen oder das Widget auf deinem Startbildschirm ablegen.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen** an. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Es können bis zu 2 Stunden Audio aufgenommen werden.

Deine Machine erstellt daraus Meeting-Notizen und Nachfass-Aufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Meeting in deinem Kalender zu dieser Zeit stattfindet, werden die Notizen danach benannt. Sobald deine Machine die jeweilige 30-Sekunden-Aufnahme erhalten hat, wird sie vom Handy gelöscht.

Zu Beginn eines persönlichen Meetings in deinem Kalender, an dem eine andere Person teilnimmt und das keinen Videolink hat, fragt dein Handy **<meeting> aufnehmen?**. Tippe darauf, um **Meeting aufnehmen** mit dem Namen des Meetings zu öffnen. Tippe dann auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Deaktiviere **Persönliche Meetings zur Aufnahme anbieten** auf demselben Bildschirm.

Ohne Verbindung bleibt die Aufnahme auf deinem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Mit **Verwerfen** wird die wartende Aufnahme vom Handy und aus der Liste entfernt. Wenn sie nicht gelöscht werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn die App während der Aufnahme geschlossen wird, bleibt das bis dahin Aufgenommene erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher, für die du dich nicht extra anmelden musst. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Liste deiner Aufgaben (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Meeting-Notizen. Siehe [Wear OS-Uhren-App](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine. Es öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Prüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Es wird nichts hinzugefügt, bevor du das bestätigst.

Teilst du auf einem iPhone oder iPad mehrere Inhalte nacheinander und öffnest anschließend die App, sind sie alle dort, und zwar in der Reihenfolge, in der du sie geteilt hast. Was nicht in eine Aufgabe passt (5 Dateien), wird beim nächsten Öffnen der App angezeigt.

Auch eine einzelne Datei reicht, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Das auf Android als App installierte Dashboard kann ebenfalls geteilte Inhalte empfangen: Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** unter **Einstellungen** bleibt verfügbar, damit du dein Konto löschen kannst.
