---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben, Inhalte aus jeder App an The Machine weitergeben und auf Android Meeting-Notizen aufnehmen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
Die mobile App öffnet dein persönliches Dashboard. Du bist wie im Web angemeldet. Lade sie im [App Store](https://apps.apple.com/app/id6829875215) für iPhone und iPad oder bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) für Android herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ empfiehlt dir die App. Im Browser auf dem Handy öffnet **Laden** den Store. Wenn dein Handy Desktop-Websites anzeigt, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** > **Apps** findest du oben Links zu beiden Stores oder auf einem Handy nur zum Store für dein Handy. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Die Desktop-App](desktop-app.md).

## Verbinden

Auf einer gehosteten Machine meldest du dich in der App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** > **Apps**. Unter den Store-Links zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys. Du kannst auch die darunter angezeigte Adresse in die App eingeben. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Unter Android bringt dich **Abmelden** in **Einstellungen** > **Konto** zurück zum Anmeldebildschirm der App.

Wenn du dich unter **Verbindungen** bei einem Dienst wie Shortcut, Notion, Slack oder Zoom anmeldest, öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App. Die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreichen kann, teilt sie dir das mit und versucht es automatisch noch einmal. Auf einem Mac öffnet die App die Seite außerdem automatisch erneut, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade geschrieben hast, wird ebenfalls wieder angezeigt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine wird ein Link zu deinem Dashboard auf deinem Handy in der App geöffnet. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die entsprechende Aufgabe oder den dazugehörigen Chat.

Andere Links zu deinem Dashboard, Links zu einer fremden Machine und alle Links, die die App nicht öffnen, werden wie bisher im Browser geöffnet. Links zu einer selbst gehosteten Machine öffnen weiterhin den Browser. Eine App kann nur Adressen übernehmen, für die sie entwickelt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den entsprechenden Inhalt zu öffnen: Eine Aufgabe wird hervorgehoben in deiner Liste angezeigt, der Morgenüberblick öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet „Aufgaben“ und eine Frage zu einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine übermittelt. Diese Dienste übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App deine Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ und „Sam schreiben: Dienstag um 10:00 passt“. Beim Morgenüberblick werden die anstehenden Aufgaben und die Uhrzeit deines ersten Meetings angezeigt, beim Team-Briefing die ersten Punkte und bei einer Fleet-Aktualisierung, was passiert ist. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Unter Android wird angezeigt, wie viele Aufgaben warten, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine noch nicht begonnene Aufgabe. Diese Aktionen funktionieren nach dem Entsperren des Handys, ohne die App zu öffnen. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es eine Benachrichtigung. „Wird vorbereitet“ wird zu „Bereit“. Sobald die Aufgabe erledigt oder zurückgestellt wurde, in der App oder anderswo, verschwindet die Benachrichtigung.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt stehen, bis du unter „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du damit warten, bis du die App das nächste Mal öffnest.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** > **Sicherheit** deaktiviert ist, wird weiterhin der feste Text angezeigt. Das gilt auch, wenn der Sperrbildschirm Benachrichtigungsinhalte ausblendet. Wenn keine Inhalte angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy deine Machine beim Eingang einer Benachrichtigung nicht erreichen, zeigt es die Details an, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die einzelnen Arten unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen** > **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** deaktivierst du die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne in deiner Anfrage den Namen der App, zum Beispiel „Aufgabe in The Machine hinzufügen“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Aufgabe hinzufügen“, in deinen eigenen Worten.
- „Was ist mit jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Aufgabe zurückstellen“ (bis morgen) oder „Aufgabe als erledigt markieren“.
- „Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Anschließend bittet Siri dich um Bestätigung. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du in der Aufgabe im Chat noch **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. Unter Aktivität steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Deine Machine muss auf dem neuesten Stand sein.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch Benachrichtigungen deines Handys an deine Machine weiterleiten, sodass Nachrichten aus jeder App in deinen Aufgaben landen. Die App erklärt das zunächst und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Meeting-Notizen aufnehmen (Android)

Halte das Symbol von The Machine gedrückt und tippe auf **Meeting aufnehmen**. Du kannst auch die Kachel **Meeting aufnehmen** zu den Schnelleinstellungen oder zum Startbildschirm hinzufügen. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass du aufnimmst. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Die Aufnahme läuft weiter, wenn der Bildschirm ausgeschaltet ist oder du eine andere App verwendest. Die Benachrichtigung zeigt die Dauer sowie **Pausieren**, **Fortsetzen** und **Stoppen** an. Bei einem Anruf wird die Aufnahme pausiert und danach fortgesetzt. Die Aufnahme kann bis zu 2 Stunden dauern.

Deine Machine erstellt daraus Meeting-Notizen und Nachfassaufgaben, genau wie bei einer Aufnahme von der [Uhr](wear-os.md#record-meeting-notes). Wenn genau ein Kalendereintrag in diesen Zeitraum fällt, werden die Notizen nach diesem Meeting benannt. Sobald deine Machine die Aufnahme erhalten hat, wird jeder 30-sekündige Clip vom Handy gelöscht.

Zu Beginn eines persönlichen Meetings in deinem Kalender fragt dein Handy **„<meeting> aufnehmen?“**, wenn eine andere Person daran teilnimmt und kein Videolink vorhanden ist. Tippe darauf, um **Meeting aufnehmen** mit dem Namen des Meetings zu öffnen. Tippe anschließend auf **Aufnahme starten**. Die Notizen werden diesem Meeting zugeordnet. Deaktiviere **Persönliche Meetings zum Aufnehmen anbieten** auf demselben Bildschirm, um diese Frage nicht mehr zu sehen.

Ohne Verbindung bleibt die Aufnahme auf dem Handy und wird gesendet, sobald du wieder online bist. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt. Mit **Verwerfen** wird die wartende Aufnahme vom Handy und aus der Liste entfernt. Wenn sie nicht gelöscht werden konnte, bleibt sie in der Liste, damit du es erneut versuchen kannst.

Wenn die App während der Aufnahme geschlossen wird, bleibt der bis dahin aufgenommene Teil erhalten und wird gesendet.

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Du musst dich nicht separat anmelden. Damit kannst du [Live sprechen](talk-live.md#on-your-watch), eine Komplikation und Kachel verwenden und deine Aufgaben auflisten (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) sowie Meeting-Notizen aufnehmen. Siehe [Wear OS-App für deine Uhr](wear-os.md).

## Inhalte an The Machine weitergeben

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Daraufhin öffnet sich **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Prüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Bis dahin wird nichts hinzugefügt.

Auch eine einzelne Datei reicht, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und bis wann. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das unter Android als App installierte Dashboard kann Inhalte entgegennehmen. Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** findest du weiterhin **Konto öffnen**, um dein Konto zu löschen.
