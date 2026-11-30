---
title: Die mobile App
area: getting-started
summary: The Machine als App für iPhone und Android: Benachrichtigungen zu deinen Aufgaben und Teilen von Inhalten aus jeder App mit The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
Die mobile App öffnet dein eigenes Dashboard. Du bist wie im Web angemeldet. Lade sie für iPhone und iPad im [App Store](https://apps.apple.com/app/id6829875215) oder für Android bei [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) herunter.

Die Aufgabe **Hol mehr aus The Machine heraus** oben in „Aufgaben“ empfiehlt dir die App. Im Browser eines Handys öffnet **Laden** den jeweiligen Store. Wenn dein Handy Desktop-Websites anzeigt, siehst du Links zu beiden Stores. Auf einem Computer wird ein QR-Code angezeigt, den du mit deinem Handy scannen kannst, sowie Links zu beiden Stores.

Auf jedem Handy öffnet [themachine.computer/app](https://themachine.computer/app) den passenden Store. Unter „**Einstellungen**“ > „**Apps**“ findest du oben Links zu beiden Stores oder auf einem Handy nur den Link zum Store deines Handys. Auf einem Computer findest du dort auch die Desktop-App für Windows, Mac und Linux. Mehr dazu: [Die Desktop-App](desktop-app.md).

## Verbinden

Bei einer gehosteten Machine meldet sich die App mit deinem Konto an. Bei einer selbst gehosteten Machine öffnest du auf einem Computer „**Einstellungen**“ > „**Apps**“. Unter den Store-Links findest du unter **Nicht im Network?** einen Code. Installiere die App und scanne den Code mit der Kamera deines Handys oder gib die darunter angezeigte Adresse in der App ein. Die App fragt vor dem Verbinden nach. Die Anmeldung bei deiner Machine ist weiterhin erforderlich.

Wenn du dich mit einem Dienst unter „**Verbindungen**“ anmeldest, etwa Shortcut, Notion, Slack oder Zoom, öffnet sich das Anmeldefenster deines Handys. Danach kehrst du zur App zurück und die neue Verbindung wird automatisch unter „**Verbindungen**“ angezeigt.

Wenn die App deine Machine nicht erreichen kann, weist sie dich darauf hin und versucht es automatisch erneut. Auf einem Mac öffnet die App die Seite auch automatisch wieder, wenn ihr Fenster nach dem Ruhezustand leer bleibt. Eine Chat-Nachricht, die du gerade eingegeben hast, wird ebenfalls wiederhergestellt. Auf einem Mac oder iPad mit Tastatur kannst du die Seite mit Cmd+R neu laden.

## Benachrichtigungen

Beim ersten Öffnen fragt die App, ob sie Benachrichtigungen anzeigen darf. Tippe auf eine Benachrichtigung, um den dazugehörigen Inhalt zu öffnen: Eine Aufgabe wird hervorgehoben in deiner Liste angezeigt, der Morgenbericht öffnet „**Kalender**“ mit der heutigen Ansicht, das Team-Briefing öffnet „Aufgaben“ und eine Frage aus einer Fleet öffnet die zugehörige Aufgabe. Der Text einer Aufgabe wird weder an Apple noch an Google oder den Dienst von The Machine weitergegeben. Diese Dienste übermitteln nur einen festen Text, zum Beispiel „Eine Aufgabe braucht deine Aufmerksamkeit“.

Anschließend fragt die App deine eigene Machine nach dem Titel und dem nächsten Schritt der Aufgabe, zum Beispiel „Sam antworten“ mit „Sam schreiben: Dienstag um 10:00 passt“. Der Morgenbericht enthält die anstehenden Aufgaben und die Uhrzeit deines ersten Meetings, das Team-Briefing seine ersten Punkte und ein Fleet-Update die neuesten Ereignisse. Wenn die App deine Machine nicht erreichen kann, bleibt der feste Text stehen. Auf Android wird angezeigt, wie viele Aufgaben anstehen, zum Beispiel „2 Aufgaben brauchen deine Aufmerksamkeit“.

Eine Benachrichtigung enthält die Optionen **Zurückstellen** (bis morgen) und **Als erledigt markieren** sowie **Ausführen** für eine Aufgabe, mit der du noch nicht begonnen hast. Sie funktionieren, sobald du dein Handy entsperrt hast, ohne dass du die App öffnen musst. Zum Senden und für die letzten Schritte musst du immer die App öffnen. Für jede Aufgabe gibt es eine Benachrichtigung: „Wird vorbereitet“ ändert sich zu „Bereit“. Die Benachrichtigung verschwindet, sobald die Aufgabe erledigt oder zurückgestellt wurde, egal ob hier oder anderswo.

Wenn ein von dir bestätigter Schritt ausgeführt wurde, zeigt die Benachrichtigung **Erledigt** und was passiert ist. Sie bleibt bestehen, bis du in „Aufgaben“ auf **Verstanden** tippst. Auf dem iPhone kannst du das bis zum nächsten Öffnen der App aufschieben.

Wenn du „**Einstellungen**“ > „**Sicherheit**“ die Option **Text in Benachrichtigungen** ausschaltest, wird weiterhin nur der feste Text angezeigt. Dasselbe gilt, wenn dein Sperrbildschirm den Inhalt von Benachrichtigungen ausblendet. Wenn keine Inhalte angezeigt werden können, steht dort „Zum Öffnen tippen“. Kann dein Handy beim Eingang einer Benachrichtigung deine Machine nicht erreichen, werden die Details angezeigt, sobald es wieder online ist.

Für sie gelten dieselben Regeln wie für Push-Benachrichtigungen im Web: deine Auswahl für jede Art von Benachrichtigung unter [Benachrichtigungen](notifications.md), deine [Arbeitszeiten](work-hours.md) und keine Benachrichtigungen, solange du ein Dashboard verwendest.

Jedes Handy mit der App wird unter „**Einstellungen**“ > „**Benachrichtigungen**“ als **Handy mit der App** angezeigt. **Entfernen** deaktiviert die Benachrichtigungen für dieses Handy. Eine selbst gehostete Machine benötigt dafür The Machine Network. Die App funktioniert auch ohne Benachrichtigungen.

## Siri

Auf iPhone und iPad funktioniert Siri mit The Machine ganz ohne Einrichtung. Nenne den App-Namen in deiner Anfrage, zum Beispiel „Füge in The Machine eine Aufgabe hinzu“. Dieselben Kurzbefehle findest du in der Kurzbefehle-App.

- „Eine Aufgabe hinzufügen“, in deinen eigenen Worten.
- „Was ist mit jemandem offen?“: deine offenen Aufgaben und Versprechen mit einer Person oder einem Unternehmen.
- „Was habe ich versprochen?“: deine offenen Versprechen, zuerst die mit dem frühesten Fälligkeitsdatum.
- „Eine Aufgabe zurückstellen“ (bis morgen) oder „Eine Aufgabe als erledigt markieren“.
- „Einen Entwurf senden“, per E-Mail, Chat oder in einem Dokument: Siri zeigt dir, an wen der Entwurf geht, den Betreff, den vollständigen Entwurf und seine Anhänge und liest alles vor. Anschließend musst du bestätigen. Der Entwurf wird nach 10 Sekunden gesendet. Bis dahin kannst du ihn im Chat der Aufgabe noch **Rückgängig** machen. Wenn sich der Entwurf inzwischen geändert hat, liest Siri den neuen Entwurf vor und fragt erneut nach. Im Aktivitätsverlauf steht, dass du den Versand mit Siri bestätigt hast.

Siri funktioniert nur, wenn dein Handy entsperrt ist. Außerdem brauchst du eine Machine mit der neuesten Version.

## Mit The Machine teilen

Tippe in einer beliebigen App auf Teilen und wähle The Machine aus. Es öffnet sich eine **Neue Aufgabe** mit dem Text, Link oder den Dateien, die du geteilt hast. Überprüfe sie, füge bei Bedarf ein Datum hinzu und speichere sie. Erst dann wird etwas hinzugefügt.

Auch eine einzelne Datei reicht aus, zum Beispiel eine Rechnung oder ein Brief. Deine Machine liest den Text aus einer PDF-Datei und füllt die Aufgabe aus: worum es geht, was als Nächstes zu tun ist und wann es fällig ist. Die Datei wird direkt an deine Machine gesendet und bleibt dort.

Auch das auf Android als App installierte Dashboard kann Inhalte empfangen, wenn du es wie gewohnt im Teilen-Menü auswählst.

Tarife und Abrechnungsdetails werden in der App nicht angezeigt. Unter „**Einstellungen**“ findest du weiterhin **Konto öffnen**, um dein Konto zu löschen.
