---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus beliebigen Apps mit The Machine teilen und Meeting-Notizen auf Android aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
Die mobile App öffnet dein persönliches Dashboard. Du bist wie im Web angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ empfiehlt dir die App. Im Browser deines Handys öffnet **Laden** den Store. Wenn dein Handy Desktop-Websites anzeigt, werden dir beide Store-Links angezeigt. Auf einem Computer erscheint ein QR-Code, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** > **Apps** findest du oben beide Stores oder auf einem Handy nur den Store für dein Gerät. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** > **Apps**. Unter den Stores findest du unter **Nicht im Network?** einen Code. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt dich, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Unter Android bringt dich **Abmelden** in **Einstellungen** > **Konto** zurück zum Anmeldebildschirm der App.

Wenn du unter **Verbindungen** bei einem Dienst auf **Mit … anmelden** tippst (Shortcut, Notion, Slack, Zoom und andere), öffnet sich das Anmeldefenster auf deinem Handy. Danach bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreicht, zeigt sie das an und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, wird dabei wiederhergestellt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet sich ein Link zu deinem Dashboard in der App, wenn du ihn auf deinem Handy antippst. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die betreffende Aufgabe oder ihren Chat.

Auch der Link **In The Machine öffnen** im Text einer TickTick-Kopie öffnet die Aufgabe in der App.

Andere Links zu deinem Dashboard, Links zu einer Machine von jemand anderem und Links, die nicht in der App geöffnet werden, öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine werden weiterhin im Browser geöffnet: Eine App kann nur Adressen für sich beanspruchen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den zugehörigen Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird weder an Apple noch an Google oder den Dienst von The Machine übermittelt. Diese übertragen nur einen festen Text, zum Beispiel „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App deine Machine nach dem Titel der Aufgabe und dem nächsten Schritt, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag, 10:00 Uhr passt“. Die Morgenübersicht zeigt anstehende Aufgaben und die Uhrzeit deines ersten Meetings, das Team-Briefing seine ersten Punkte und ein Fleet-Update, was passiert ist. Wenn die App deine Machine nicht erreicht, bleibt der feste Text erhalten. Unter Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen**, wenn du mit der Aufgabe noch nicht begonnen hast. Du kannst diese Aktionen nach dem Entsperren deines Handys ausführen, ohne die App zu öffnen. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder zurückgestellt ist, verschwindet die Benachrichtigung, egal ob du das hier oder anderswo erledigst.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt bestehen, bis du unter „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du damit bis zum nächsten Öffnen der App warten.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** > **Sicherheit** deaktiviert ist, wird weiterhin der feste Text angezeigt. Das gilt auch, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen ausblendet. Wenn nichts angezeigt werden kann, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, zeigt es die Details an, sobald es wieder online ist.

Für sie gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, solange du ein Dashboard verwendest.

Jedes Handy mit der App erscheint unter **Einstellungen** > **Benachrichtigungen** als **Handy mit der App**. Mit **Entfernen** deaktivierst du die Benachrichtigungen für dieses Handy. Für Benachrichtigungen auf einer selbst gehosteten Machine ist The Machine Network erforderlich. Die App funktioniert auch ohne sie.

Tippe auf deinem Handy unter **Dieses Gerät** auf **Test senden**. Wenn beim Test angezeigt wird, dass Benachrichtigungen deaktiviert sind, und **Einschalten** erscheint, tippe darauf, um das Handy erneut einzurichten.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ganz ohne Einrichtung. Nenne in deiner Anfrage den Namen der App, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen?“: Deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: Deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“, per E-Mail, Chat oder in einem Dokument: Siri zeigt und liest vor, an wen er geht, den Betreff, den vollständigen Entwurf und seine Anhänge. Anschließend bittet Siri dich um eine Bestätigung. Nach 10 Sekunden wird er gesendet. Du kannst ihn also noch im Chat der Aufgabe **Rückgängig** machen. Wenn der Entwurf inzwischen geändert wurde, liest Siri den neuen Entwurf vor und fragt noch einmal nach. In der Aktivität steht, dass du ihn mit Siri freigegeben hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür muss deine Machine auf dem neuesten Stand sein.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus beliebigen Apps deine Aufgaben erreichen. Die App erklärt zuerst, was dabei passiert, und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Weitere Informationen findest du unter [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme startet erst, wenn du auf **Aufnahme starten** tippst.

Um die Aufnahme außerhalb der App zu starten, halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst auch die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen hinzufügen oder das Widget auf deinem Startbildschirm ablegen.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen** an. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Die Aufnahme kann bis zu 2 Stunden dauern.

Deine Machine erstellt daraus Meeting-Notizen und Nachfassaufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Kalendereintrag zur selben Zeit stattfindet, werden die Notizen nach diesem Meeting benannt. Jeder 30-Sekunden-Clip wird vom Handy gelöscht, sobald deine Machine ihn erhalten hat.

Wenn in deinem Kalender ein persönliches Meeting mit einer anderen Person und ohne Videolink beginnt, fragt dein Handy **„Meeting <meeting> aufnehmen?“**. Tippe darauf, um **Meeting aufnehmen** mit dem Namen des Meetings zu öffnen, und dann auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Deaktiviere **Aufnahme persönlicher Meetings anbieten** auf demselben Bildschirm.

Ohne Verbindung bleibt die Aufnahme auf deinem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt. Mit **Verwerfen** löschst du die wartende Aufnahme vom Handy und aus der Liste. Wenn sie nicht gelöscht werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn die App während der Aufnahme geschlossen wird, bleibt der bis dahin aufgenommene Inhalt erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Sie bietet [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Liste für deine Aufgaben (**Talk**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Meeting-Notizen. Weitere Informationen findest du unter [Wear OS-App für deine Uhr](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Daraufhin öffnet sich eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien. Überprüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Es wird nichts hinzugefügt, bevor du das tust.

Auch eine einzelne Datei reicht aus, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. **Konto öffnen** findest du weiterhin unter **Einstellungen**, um dein Konto zu löschen.
