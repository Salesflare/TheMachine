---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben und Inhalte aus jeder App mit The Machine teilen.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
Die mobile App öffnet dein eigenes Dashboard, und du bist wie im Web angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ empfiehlt dir die App. Im Browser auf dem Handy öffnet **Laden** den App Store. Wenn auf deinem Handy die Desktopversionen von Websites angezeigt werden, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter **Einstellungen** > **Apps** findest du oben Links zu beiden Stores, auf einem Handy nur zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux: siehe [Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer **Einstellungen** > **Apps**. Unter den Links zu den Stores zeigt **Nicht im Network?** einen Code an. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt nach, bevor sie eine Verbindung herstellt. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Wenn du unter **Verbindungen** bei einem Dienst (Shortcut, Notion, Slack, Zoom und anderen) auf **Mit ... anmelden** tippst, öffnet sich das Anmeldefenster deines Handys. Danach bist du wieder in der App und die neue Verbindung erscheint automatisch unter **Verbindungen**.

Wenn die App deine Machine nicht erreicht, sagt sie dir Bescheid und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Nachricht, die du gerade im Chat geschrieben hast, wird ebenfalls wieder angezeigt. Auf einem Mac oder iPad mit Tastatur lädt Cmd+R die Seite neu.

## Links öffnen die App

Bei einer gehosteten Machine öffnet ein Link zu deinem Dashboard die App, wenn du ihn auf deinem Handy antippst. Das gilt zum Beispiel für **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks. Der Link öffnet die Aufgabe oder den zugehörigen Chat.

Andere Links zu deinem Dashboard, Links zur Machine einer anderen Person und alle Links, die nicht mit der App geöffnet werden, öffnen wie bisher den Browser. Links zu einer selbst gehosteten Machine werden weiterhin im Browser geöffnet: Eine App kann nur Adressen für sich beanspruchen, mit denen sie erstellt wurde.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen senden darf. Tippe auf eine Benachrichtigung, um den entsprechenden Inhalt zu öffnen: Eine Aufgabe wird in deiner Liste hervorgehoben, der Morgenbericht öffnet den heutigen Tag im **Kalender**, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird nicht über Apple, Google oder den Dienst von The Machine weitergeleitet. Diese übertragen nur eine festgelegte Meldung wie „Eine Aufgabe wartet auf dich“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ und „Sam schreiben: Dienstag um 10:00 passt“. Der Morgenbericht enthält offene Aufgaben und den Zeitpunkt deines ersten Meetings, das Team-Briefing die ersten Punkte und eine Fleet-Aktualisierung die neuesten Ereignisse. Wenn die App deine Machine nicht erreicht, wird weiterhin die festgelegte Meldung angezeigt. Auf Android steht dort, wie viele Aufgaben warten, zum Beispiel „2 Aufgaben warten auf dich“.

Eine Benachrichtigung enthält **Zurückstellen** (bis morgen) und **Als erledigt markieren**. Bei einer noch nicht begonnenen Aufgabe gibt es außerdem **Ausführen**. Diese Aktionen funktionieren, nachdem du dein Handy entsperrt hast, ohne dass du die App öffnen musst. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Pro Aufgabe gibt es nur eine Benachrichtigung: „Wird vorbereitet“ wird zu „Bereit“. Sie verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal ob hier oder anderswo.

Wenn ein von dir bestätigter Schritt ausgeführt wird, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt so lange bestehen, bis du unter „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du damit bis zum nächsten Öffnen der App warten.

Wenn **Text in Benachrichtigungen** unter **Einstellungen** > **Sicherheit** ausgeschaltet ist, bleibt nur die festgelegte Meldung sichtbar. Dasselbe gilt, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen ausblendet. Wenn nichts angezeigt werden kann, steht dort „Zum Öffnen tippen“. Kann dein Handy die Machine beim Eingang einer Benachrichtigung nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Es gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für die jeweilige Art unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, während du ein Dashboard verwendest.

Jedes Handy mit der App wird unter **Einstellungen** > **Benachrichtigungen** als **Handy mit der App** angezeigt. Mit **Entfernen** schaltest du die Benachrichtigungen für dieses Handy aus. Für Benachrichtigungen auf einer selbst gehosteten Machine ist The Machine Network erforderlich. Die App funktioniert auch ohne sie.

## Siri

Auf iPhone und iPad funktioniert Siri ohne Einrichtung mit The Machine. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge eine Aufgabe in The Machine hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Füge eine Aufgabe hinzu“, in deinen eigenen Worten.
- „Was ist mit jemandem offen“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Stelle eine Aufgabe zurück“ (bis morgen) oder „Markiere eine Aufgabe als erledigt“.
- „Sende einen Entwurf“ per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen er geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Dann bittet Siri dich um Bestätigung. Nach 10 Sekunden wird er gesendet. Bis dahin kannst du im Chat der Aufgabe noch auf **Rückgängig** tippen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. In der Aktivität steht, dass du ihn mit Siri freigegeben hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Dafür ist eine Machine mit der neuesten Version erforderlich.

## Benachrichtigungen deines Handys (Android)

Die Android-App kann auch die Benachrichtigungen deines Handys an deine Machine weiterleiten, damit Nachrichten aus allen Apps in deinen Aufgaben landen. Zuerst erklärt sie dir die Funktion und öffnet dann die Android-Einstellungen, damit du den Zugriff auf Benachrichtigungen erlauben kannst. Siehe [Android-Benachrichtigungen](android.md).

## Wear OS-Uhr

Die Android-App enthält eine Begleit-App für Wear OS 4 und höher. Eine separate Anmeldung ist nicht nötig. Damit kannst du [Live sprechen](talk-live.md#on-your-watch), eine Komplikation und Kachel für deine wichtigsten Aufgaben verwenden (**Sprechen**, **Als erledigt markieren** und **Zurückstellen**) und Meeting-Notizen aufnehmen. Siehe [Wear OS-App für Smartwatches](wear-os.md).

## Mit The Machine teilen

Tippe in einer beliebigen App auf „Teilen“ und wähle The Machine aus. Es öffnet sich eine **Neue Aufgabe** mit dem geteilten Text, Link oder den geteilten Dateien. Prüfe die Angaben, füge bei Bedarf ein Datum hinzu und erstelle die Aufgabe. Bis dahin wird nichts hinzugefügt.

Du kannst auch nur eine Datei teilen, zum Beispiel eine Rechnung oder einen Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und welches Datum gilt. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen: Wähle es wie gewohnt im Teilen-Menü aus.

Tarife und Abrechnung werden in der App nicht angezeigt. Unter **Einstellungen** bleibt **Konto öffnen** verfügbar, um dein Konto zu löschen.
