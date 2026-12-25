---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem Computer als verknüpftes Gerät von WhatsApp auf deinem Handy gelesen. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine behält alles, aber nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine nach etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer passenden Bezeichnung und dem zugehörigen Symbol angezeigt, zum Beispiel „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion erscheint wie in WhatsApp als kleines Emoji in der Ecke der Nachricht, auf die reagiert wurde. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion braucht nie eine Antwort und wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Zustellstatus. Ein graues Häkchen bedeutet „Gesendet“, zwei graue Häkchen „Zugestellt“ und zwei farbige Häkchen „Gelesen“. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wird jemand in einer Gruppe markiert, zeigt die Nachricht wie in WhatsApp „@“ und den Namen. Wenn The Machine die Person kennt, führt der Name zu ihrer Seite. Ist kein Name gespeichert, wird die Telefonnummer angezeigt.

In einer Gruppe werden die Häkchen farbig, sobald alle Personen, für die eine Lesebestätigung vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ für einen Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: zum Beispiel einen Beleg, einen Screenshot, ein Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie er bei der Freigabe eingestuft wird. Ein Chat mit der Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz ist es verschlüsselt und wird gelöscht, sobald die Nachricht gelöscht wird. Ein eigenes Modell liest, was auf dem Foto zu sehen ist, und den darin enthaltenen Text. Beides gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß zu sehen.

Eine Sprachnachricht wird transkribiert: Die Nachricht zeigt ihre Länge, **Transkript** und den gesprochenen Text. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits unterstützt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ist keine dieser Möglichkeiten verfügbar, bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Wenn The Machine OpenClaw nicht mehr nutzt, übernimmt ein von dir eingerichtetes Speech-to-Text-Modell die Transkription. Ist keines eingerichtet, transkribiert deine Machine die Nachricht selbst, und die Aufnahme verlässt sie nie.

Bei Included AI werden deine Sprachnachrichten zur Transkription an Microsoft Azure OpenAI gesendet, genau wie der Text deiner Nachrichten. Sie zählen zu deinem monatlichen Verbrauch, bis zu einem Viertel davon. Die Anfragen können auch außerhalb der EU verarbeitet werden.

Unterstützt werden Sprachnachrichten mit einer Länge von bis zu 10 Minuten und einer Größe von bis zu 3 MB, höchstens 200 pro Tag. Berücksichtigt werden nur Sprachnachrichten, die nach dem Aktivieren eintreffen. Wenn du einen der beiden Schalter ausschaltest, werden noch ausstehende Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion später wieder aktivierst. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit einer Größe von bis zu 18 MB und optionaler Bildunterschrift in einen bestehenden Chat. Bevor du eine Datei aus einer Aufgabe sendest, kannst du sie im Entwurf öffnen.

Wenn du direkt in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. Der Entwurf zeigt dann **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Sobald WhatsApp den Versand bestätigt, wird die Uhrzeit der Antwort angezeigt.

Um jemanden in einer Gruppe zu markieren, gib **@** ein und wähle die Person aus der Mitgliederliste der Gruppe aus. Du kannst auch weiterschreiben, um die Liste einzugrenzen. Verwende die Pfeiltasten und Enter oder Tab, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du die gesamte Markierung. Beim Senden wird die Person wie bei einer Markierung von deinem Handy tatsächlich markiert. Entwürfe, die The Machine schreibt, markieren Mitglieder auf dieselbe Weise.

Die Liste zeigt die Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Haben zwei Mitglieder denselben Namen, wird keines von beiden angezeigt. Eine Markierung in der Bildunterschrift einer Datei wird als normaler Text gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie gestartet.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Antworten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp-Konto darauf zu reagieren. Wähle dasselbe Emoji erneut, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp die Einstellungen und dann „Verknüpfte Geräte“ und „Gerät verknüpfen“. Scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Der Chatverlauf wird danach weiter geladen. Währenddessen zeigt die Karte die Anzahl der Nachrichten an.
   Dauert das Verbinden zu lange, wird das nach ein paar Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang unterbrochen wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Telefonnummer ein und drücke auf **Code holen**. WhatsApp fragt dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und drücke auf **Verbinden**. Es wird ein Code angezeigt. Öffne auf deinem Handy in WhatsApp die Einstellungen und dann „Verknüpfte Geräte“, „Gerät verknüpfen“ und „Stattdessen mit Telefonnummer verknüpfen“. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den im Terminal angezeigten Code. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird es als The Machine angezeigt. Eine bereits verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und „Stattdessen mit Telefonnummer verknüpfen“ angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor eingerichtet, sodass deine Chats erhalten bleiben. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code anzufordern.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfos“ wird das Gruppenbild angezeigt, sofern WhatsApp es für dich bereitstellt. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wer sein Bild vor Personen verbirgt, die nicht als Kontakte gespeichert sind, wird so lange mit Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter miteinander schreibt, wird alle paar Tage erneut nach dem Bild gesucht.

## Entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die für WhatsApp gespeicherten Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle WhatsApp und dann **Details** und drücke auf **Trennen**. Hebe anschließend auch die Verknüpfung auf deinem Handy auf.

## WhatsApp-Verknüpfung aufheben

Öffne auf deinem Handy in WhatsApp die Einstellungen, dann „Verknüpfte Geräte“, tippe auf deine Machine und melde sie ab.
