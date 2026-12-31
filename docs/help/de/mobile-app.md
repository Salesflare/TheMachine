---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus beliebigen Apps an The Machine weitergeben und Besprechungsnotizen auf Android aufnehmen.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
Die mobile App öffnet dein persönliches Dashboard. Du bist wie im Web angemeldet. Lade sie im [App Store](https://apps.apple.com/app/id6829875215) für iPhone und iPad oder bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) für Android herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ empfiehlt dir die App. Öffnest du die Seite im Browser deines Handys, führt **Laden** zum jeweiligen Store. Auf einem Handy, auf dem Desktopwebsites angezeigt werden, erscheinen Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** und **Apps** findest du oben Links zu beiden Stores oder auf einem Handy nur den Link zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux. Weitere Informationen: [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** und **Apps**. Unter den Store-Links zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Unter **Einstellungen** und **Konto** führt **Abmelden** auf Android zurück zum Anmeldebildschirm der App.

Wenn du dich unter **Verbindungen** bei einem Dienst anmeldest, zum Beispiel Shortcut, Notion, Slack oder Zoom, öffnet sich das Anmeldefenster auf deinem Handy. Danach kehrst du zur App zurück und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, weist sie dich darauf hin und versucht es automatisch noch einmal. Auf einem Mac öffnet die App die Seite auch automatisch erneut, wenn ihr Fenster nach dem Ruhezustand leer ist. Eine Chatnachricht, die du gerade geschrieben hast, wird ebenfalls wiederhergestellt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Auf einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy öffnest. Das gilt zum Beispiel für **Open in The Machine** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die entsprechende Aufgabe oder den zugehörigen Chat.

Der Link **Open in The Machine** im Text einer TickTick-Kopie öffnet die Aufgabe ebenfalls in der App.

Andere Links zu deinem Dashboard, Links zu einer Machine anderer Personen und Links ohne die App öffnen sich wie bisher im Browser. Links zu einer selbst gehosteten Machine öffnen sich weiterhin im Browser: Eine App kann nur Adressen öffnen, für die sie eingerichtet wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den entsprechenden Inhalt zu öffnen: Eine Aufgabe erscheint markiert in deiner Liste, die Morgenübersicht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übertragen. Diese Dienste übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App bei deiner Machine den Titel und den nächsten Schritt der Aufgabe ab, zum Beispiel „Sam antworten“ mit „An Sam senden: Dienstag um 10:00 passt“. In der Morgenübersicht siehst du, was ansteht, und die Uhrzeit deines ersten Meetings. Das Team-Briefing zeigt seine ersten Punkte, ein Update aus einer Fleet, was passiert ist. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben warten, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung bietet **Zurückstellen** (für 2 Stunden oder bei einer Erinnerung bis morgen), **Als erledigt markieren** und bei noch nicht begonnenen Aufgaben **Ausführen**. Diese Aktionen funktionieren, sobald du dein Handy entsperrt hast, ohne die App zu öffnen. Zum Senden und für letzte Schritte öffnet sich immer die App. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sie verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, hier oder anderswo.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt stehen, bis du in „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du das auch beim nächsten Öffnen der App erledigen.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** und **Sicherheit** deaktiviert ist, wird weiterhin der feste Text angezeigt. Dasselbe gilt, wenn dein Sperrbildschirm Benachrichtigungsinhalte ausblendet. Wenn nichts angezeigt werden kann, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für jede Art unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App erscheint unter **Einstellungen** und **Benachrichtigungen** als **Handy mit der App**. Mit **Entfernen** werden die Benachrichtigungen für dieses Handy ausgeschaltet. Für Benachrichtigungen auf einer selbst gehosteten Machine ist The Machine Network erforderlich. Die App funktioniert auch ohne sie.

Tippe auf deinem Handy unter **Dieses Gerät** auf **Test senden**. Wenn der Test meldet, dass Benachrichtigungen deaktiviert sind, und **Einschalten** erscheint, tippe darauf, um dieses Handy erneut einzurichten.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ohne Einrichtung. Nenne in deiner Anfrage den App-Namen, zum Beispiel „Füge in The Machine eine Aufgabe hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stell eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“ per E-Mail, Chat oder in einem Dokument: Siri zeigt und liest vor, an wen er geht, den Betreff, den vollständigen Entwurf und seine Anhänge. Danach bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du in „Chat“ der Aufgabe noch **Rückgängig** wählen. Wenn der Entwurf inzwischen geändert wurde, liest Siri die neue Fassung vor und fragt erneut nach. Unter „Aktivität“ steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Deine Machine muss auf dem neuesten Stand sein.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus beliebigen Apps in deinen Aufgaben ankommen. Zuerst erklärt sie dir die Funktion und öffnet dann die Android-Einstellungen, in denen du den Zugriff auf Benachrichtigungen erlauben kannst. Weitere Informationen: [Android-Benachrichtigungen](android.md).

## In jeder App sprechen (Android)

Ab Android 10 kann The Machine die digitale Assistentin deines Handys sein: Mit der Assistenten-Geste öffnest du dann in jeder App [Sprechen](talk-live.md).

1. Öffne in der App **Einstellungen** und **Allgemein**. Tippe unter **Dieses Gerät** neben **In jeder App sprechen** auf **Auswählen**. Die Android-Einstellungen werden geöffnet.
2. Tippe auf „App für digitalen Assistenten“ oder „Standard-App für digitalen Assistenten“ und wähle The Machine aus. Android warnt dich, dass eine Assistentin lesen kann, was auf deinem Bildschirm zu sehen ist. Diese Warnung gilt für alle Assistentinnen-Apps, The Machine tut das nicht.

Wische dann von einer unteren Bildschirmecke nach innen oder halte die Ein-/Aus-Taste gedrückt. Welche Geste funktioniert, hängt von deinem Handy ab. Für die Ein-/Aus-Taste musst du in den Handy-Einstellungen möglicherweise „Digitaler Assistent“ für diese Taste auswählen. Bei drei Tasten am unteren Bildschirmrand hältst du die mittlere gedrückt.

- Entsperre ein gesperrtes Handy zuerst. Danach startet Sprechen.
- Mit „Zurück“ beendest du Sprechen und kehrst zur vorherigen App zurück.
- Wenn Sprechen auf deiner Machine noch nicht bereit ist, öffnet sich „Neue Aufgabe“ und hört zu.
- Wenn du abgemeldet bist, öffnet sich die App auf dem Anmeldebildschirm.

Für diese Geste ersetzt The Machine deine bisherige Assistentin, zum Beispiel Gemini. Wähle in derselben Liste wieder die bisherige Assistentin aus, um zurückzuwechseln.

Ohne die Geste hältst du das Symbol von The Machine gedrückt und tippst auf **Sprechen**.

## Besprechungsnotizen aufnehmen (Android)

Tippe in der Android-App oben auf **+** und wähle **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Teilnehmenden mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Um die Funktion außerhalb der App zu öffnen, halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst **Meeting aufnehmen** auch den Schnelleinstellungen oder als Widget zum Startbildschirm hinzufügen.

Die Aufnahme läuft bei ausgeschaltetem Bildschirm und auch in einer anderen App weiter. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen**. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Es können bis zu 2 Stunden Audio aufgenommen werden.

Deine Machine erstellt daraus Besprechungsnotizen und Nachfassaufgaben, genauso wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Kalendereintrag zeitlich mit der Aufnahme übereinstimmt, werden die Notizen nach diesem Meeting benannt. Jeder 30-Sekunden-Clip wird vom Handy gelöscht, sobald deine Machine ihn erhalten hat.

Zu Beginn eines persönlichen Meetings in deinem Kalender fragt dein Handy **„<meeting> aufnehmen?“**, wenn eine weitere Person teilnimmt und kein Videolink eingetragen ist. Tippe darauf, um **Meeting aufnehmen** mit dem Namen des Meetings zu öffnen, und dann auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Auf demselben Bildschirm kannst du **Zum Aufnehmen persönlicher Meetings auffordern** deaktivieren.

Ohne Verbindung bleibt die Aufnahme auf deinem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt. **Verwerfen** löscht die wartende Aufnahme vom Handy und aus der Liste. Wenn sie nicht gelöscht werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn die App während der Aufnahme geschlossen wird, bleibt der bis dahin aufgenommene Teil erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht erforderlich. Sie bietet vollständiges [Live sprechen](talk-live.md#on-your-watch) direkt am Handgelenk, eine Komplikation, eine Kachel und eine Liste für deine Aufgaben (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie die Aufnahme von Besprechungsnotizen. Weitere Informationen: [Wear OS-App](wear-os.md).

## An The Machine weitergeben

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine. Es öffnet sich eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien. Prüfe den Inhalt, füge bei Bedarf ein Datum hinzu und speichere die Aufgabe. Erst dann wird etwas hinzugefügt.

Teilst du auf einem iPhone oder iPad nacheinander mehrere Inhalte und öffnest danach die App, findest du alle Inhalte in der Reihenfolge, in der du sie geteilt hast. Was nicht in eine Aufgabe passt (5 Dateien), wird beim nächsten Öffnen der App angezeigt.

Auch eine einzelne Datei reicht, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen: Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** bleibt **Konto öffnen**, um dein Konto zu löschen.
