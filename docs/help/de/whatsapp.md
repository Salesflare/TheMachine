---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f578507aefb6efc7
---
## Was gelesen wird

Deine WhatsApp-Chats, wie WhatsApp auf deinem Handy, als verknüpftes Gerät deines WhatsApp-Kontos. Wenn du die Verbindung herstellst, sendet WhatsApp auch ältere Chats, oft mehrere Jahre zurück. Deine Machine behält alles, aber nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine in etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer passenden Bezeichnung und einem Symbol angezeigt, zum Beispiel „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji an der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion erfordert nie eine Antwort und wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Zustellstatus. Ein grauer Haken bedeutet gesendet, zwei graue Haken bedeuten zugestellt und zwei farbige Haken bedeuten gelesen. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

In einer Gruppe werden die Haken farbig, sobald alle Personen mit bekanntem Lesestatus die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im jeweiligen Chat angezeigt: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem von dir getätigten Anruf. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeits-Chats liest: etwa einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine, wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die Nachricht gelöscht wird. Das eigene Modell liest, was auf dem Foto zu sehen ist, und den darin enthaltenen Text. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es in voller Größe anzusehen.

Eine Sprachnachricht wird transkribiert. Nur der Text bleibt gespeichert und wird wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Verwendet wird die Spracherkennung, die deine KI-Verbindung bereits bietet: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Es gelten die Grenzen von 10 Minuten und 3 MB sowie 200 pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Aktivieren der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden alle Fotos und Sprachnachrichten verworfen, die noch auf die Verarbeitung warten, auch wenn du die Funktion erneut aktivierst. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift kann an einen bestehenden Chat gesendet werden, aber erst, nachdem du die Aufgabe freigegeben hast. Vor dem Senden zeigt die Aufgabe die Datei an, die du öffnen kannst. Dateien dürfen bis zu 18 MB groß sein. Bei einer Antwort auf die WhatsApp-Nachricht, aus der eine Aufgabe entstanden ist, wird diese Nachricht zitiert, wenn danach weitere Nachrichten gesendet wurden oder es sich um eine Gruppe handelt. Im Entwurf steht **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Sobald WhatsApp den Versand bestätigt, wird die Uhrzeit der Antwort angezeigt.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um. Du kannst ihn dann prüfen und senden. Es wird nie ein neuer Chat begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort zu senden, ist sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter geladen. Auf der dazugehörigen Karte wird angezeigt, wie viele Nachrichten dabei geladen wurden.
   Wenn die Verbindung zu lange dauert, erscheint nach einigen Minuten ein Hinweis. Drücke auf **Erneut versuchen**, um an der Stelle weiterzumachen, an der der Vorgang abgebrochen wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Rechner: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Handynummer mit Ländervorwahl ein und drücke auf **Verbinden**. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quelle](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine Machine, die schon einmal verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der dazugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Handynummer und den Code ein, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du deinen eigenen Dienst eingerichtet hast, damit WhatsApp synchron bleibt, wird er während der Verknüpfung pausiert und danach fortgesetzt.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfos“ wird das Gruppenbild angezeigt, sofern WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung selbst auf und löscht alle gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Rechner: Öffne **Verbindungen**, dann WhatsApp und **Details**, und drücke auf **Trennen**. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
