---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten kommen innerhalb von etwa 15 Sekunden bei deiner Machine an.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit ihrer Art und ihrem Symbol angezeigt, zum Beispiel als „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie reagiert. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die alte. Wird sie zurückgenommen, verschwindet sie. Auf eine Reaktion muss nie geantwortet werden, und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein graues Häkchen bedeutet „gesendet“, zwei graue Häkchen bedeuten „zugestellt“ und zwei hervorgehobene Häkchen bedeuten „gelesen“. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen, für die eine Empfangsbestätigung vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als geschäftlich oder privat gilt, richtet sich danach, wie er beim Teilen behandelt wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es wie einen E-Mail-Anhang auf deiner Machine: Bei aktiviertem Nachrichtenschutz ist es verschlüsselt. Wird die Nachricht gelöscht, wird auch das Foto gelöscht. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das gilt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Fotos, die bereits gelesen wurden, werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird in Text umgewandelt. Nur der Text bleibt gespeichert und wird wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits nutzt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Die Funktion verarbeitet Sprachnachrichten mit einer Länge von bis zu 10 Minuten und einer Größe von bis zu 3 MB, maximal 200 pro Tag. Sie gilt nur für Sprachnachrichten, die nach dem Einschalten eingehen. Wenn du einen der beiden Schalter ausschaltest, werden die Fotos und Sprachnachrichten gelöscht, die noch darauf warten, gelesen zu werden. Das gilt auch, wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit optionaler Bildunterschrift und einer Größe von bis zu 18 MB in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. In diesem Fall steht im Entwurf **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Sobald WhatsApp den Versand bestätigt, wird die Uhrzeit der Antwort angezeigt.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über WhatsApp sprechen möchtest, sag das im Chat der Aufgabe. Die Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Antworten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“ und „Gerät verknüpfen“. Scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird weiterhin dein Chatverlauf geladen. Auf der Karte siehst du, wie viele Nachrichten dabei noch geladen werden.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang unterbrochen wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Handynummer mit Ländervorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“, „Gerät verknüpfen“ und **Stattdessen mit Telefonnummer verknüpfen**. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quelle](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die bereits verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Handynummer und den Code ein, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Machine wird am selben Ort wie zuvor verknüpft, sodass deine Chats erhalten bleiben. Wenn du deinen eigenen Dienst eingerichtet hast, damit WhatsApp synchron bleibt, wird er während der Verknüpfung angehalten und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht Bilder für Personen in deinem Graph und für aktive Gruppen. Insgesamt werden bis zu 50 Bilder pro Tag gesucht. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfo“ wird das Gruppenbild angezeigt, wenn WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. Es wird nichts an die Person oder Gruppe gesendet.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann WhatsApp und **Details**, und drücke auf **Trennen**. Hebe die Verknüpfung anschließend auch auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“. Tippe auf deine Machine und melde sie ab.
