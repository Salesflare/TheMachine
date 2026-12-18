---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät in WhatsApp auf deinem Handy gelesen, ähnlich wie WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles. Nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine in etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was es ist, zum Beispiel als „Foto“ mit dem passenden Symbol. WhatsApp-eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer mit welchem Emoji reagiert hat. Wenn eine Reaktion geändert wird, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion braucht nie eine Antwort und wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein graues Häkchen bedeutet gesendet, zwei graue Häkchen bedeuten zugestellt und zwei hervorgehobene Häkchen bedeuten gelesen. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wird jemand in einer Gruppe markiert, zeigt die Nachricht „@“ und den Namen der Person, wie in WhatsApp. Wenn The Machine die Person kennt, ist der Name mit ihrer Seite verknüpft. Gibt es keinen gespeicherten Namen, wird die Nummer angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen, für die ein Lesestatus vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie die Freigabe ihn einordnet. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Das gilt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du auslässt, werden nie heruntergeladen oder gelesen. Fotos, die bereits gelesen wurden, werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert, und nur der Text wird wie die Nachricht verschlüsselt gespeichert. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits hat: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt eine Sprachnachricht als „Gesendete Audiodatei“ erhalten.

Bis zu 10 Minuten und 3 MB, maximal 200 pro Tag. Berücksichtigt werden nur Sprachnachrichten, die nach dem Aktivieren eintreffen. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten, die noch darauf warten, verworfen, auch wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit bis zu 18 MB und optionaler Bildunterschrift in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Der Entwurf trägt dann den Hinweis **Als Antwort**.

Drücke im Posteingang auf **Senden**, um mit der Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Sobald WhatsApp den Versand bestätigt, wird die Uhrzeit der Antwort angezeigt.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp sprichst, erwähne das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie gestartet.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Fahre mit der Maus über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp darauf zu reagieren. Wähle dasselbe Emoji noch einmal, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## WhatsApp verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp **Einstellungen**, **Verknüpfte Geräte** und **Gerät verknüpfen**. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird anschließend weiter geladen. Die Karte zeigt dabei die Anzahl der Nachrichten an.
   Dauert die Verbindung zu lange, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne auf deinem Handy in WhatsApp **Einstellungen**, **Verknüpfte Geräte**, **Gerät verknüpfen** und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter **Verknüpfte Geräte** wird The Machine angezeigt. Eine zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter **Verknüpfte Geräte** und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird am selben Ort wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

Deine WhatsApp-Synchronisierung sucht nach Profilbildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter den Chat-Infos wird das Gruppenbild angezeigt, wenn WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wer das eigene Profilbild vor Personen verbirgt, die nicht in den Kontakten gespeichert sind, wird so lange mit Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter chattet, wird alle paar Tage erneut nach dem Profilbild gesucht.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**, und drücke auf **Trennen**. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## WhatsApp-Verknüpfung aufheben

Öffne auf deinem Handy in WhatsApp **Einstellungen** und **Verknüpfte Geräte**, tippe auf deine Machine und melde sie ab.
