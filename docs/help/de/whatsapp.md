---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 879c96712559122b
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem Computer als verknüpftes Gerät deines Handys gelesen. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine behält alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine in etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was es ist, zum Beispiel als „Foto“ mit dem entsprechenden Symbol. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die reagiert wurde. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion erfordert nie eine Antwort und wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein grauer Haken bedeutet „gesendet“, zwei graue Haken „zugestellt“ und zwei hervorgehobene Haken „gelesen“. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

In einer Gruppe werden die Haken hervorgehoben, sobald alle Personen mit bekannter Lesebestätigung die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ für einen Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe. Eine Anruftaste gibt es nicht.

## Fotos und Sprachnachrichten lesen

Die Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: einen Beleg, einen Screenshot, das Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP mit einer Größe von bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausgeschlossen hast, werden nie heruntergeladen oder gelesen. Fotos, die bereits gelesen wurden, werden zusammen mit den zugehörigen Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert. Nur der Text wird gespeichert, verschlüsselt wie die Nachricht. Die Audiodatei wird direkt danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits nutzt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Unterstützt werden Sprachnachrichten mit einer Länge von bis zu 10 Minuten und einer Größe von bis zu 3 MB, maximal 200 pro Tag. Berücksichtigt werden nur Sprachnachrichten, die nach dem Einschalten der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden noch ausstehende Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion danach wieder einschaltest. Ein einmaliger Code in einer Sprachnachricht wird ausgelassen.

## Was gesendet werden kann

Du kannst einen Text oder eine einzelne Datei mit einer Größe von bis zu 18 MB und optionaler Bildunterschrift in einen bestehenden Chat senden. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei aus dem Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. In diesem Fall ist der Entwurf mit **Als Antwort** gekennzeichnet.

Drücke im Posteingang auf **Senden**, um deine Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Sobald WhatsApp den Versand bestätigt, wird die Uhrzeit deiner Antwort angezeigt.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp schreibst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp darauf zu reagieren. Wähle dein Emoji erneut aus, um die Reaktion zu entfernen, oder ein anderes Emoji, um sie zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter übertragen. Auf der zugehörigen Karte siehst du die Anzahl der Nachrichten, während sie eingehen.
   Dauert die Verbindung zu lange, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann auf **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Du kannst auch `assistant connect whatsapp` ausführen und den Code scannen, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine Machine, die bereits verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Machine wird an derselben Stelle wie zuvor verknüpft, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er pausiert, während du die Verknüpfung herstellst, und danach wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das während der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern für Personen in deinem Graph und für aktive Gruppen. Insgesamt sind es höchstens 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfos“ wird das Gruppenbild angezeigt, sofern WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, deren Nummer nicht gespeichert ist, werden so lange die Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter chattet, wird alle paar Tage erneut nach dem Bild gesucht.

## Entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**. Drücke auf **Trennen**. Hebe anschließend auch die Verknüpfung auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
