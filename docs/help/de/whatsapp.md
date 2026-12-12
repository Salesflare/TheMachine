---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät für WhatsApp auf deinem Handy angezeigt, ähnlich wie WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles. Nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Eine neue Nachricht erreicht deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer Bezeichnung wie „Foto“ und dem passenden Symbol angezeigt. WhatsApps eigene Mitteilungen, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die alte. Wird eine Reaktion zurückgenommen, verschwindet sie. Auf eine Reaktion muss nie geantwortet werden, und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein graues Häkchen bedeutet, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen, für die ein Empfangsstatus vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder bei einem von dir getätigten Anruf „Sprachanruf · Keine Antwort“. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen beruflichen Chats liest: etwa einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz wird es verschlüsselt. Wenn die Nachricht gelöscht wird, wird auch das Foto gelöscht. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausgelassen hast, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß zu sehen.

Eine Sprachnachricht wird transkribiert. Nur der Text wird gespeichert und wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung deiner bestehenden KI-Verbindung verwendet: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Es gelten die Grenzen von 10 Minuten und 3 MB sowie 200 Sprachnachrichten pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Aktivieren der Funktion eingehen. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten gelöscht, die noch darauf warten, gelesen zu werden. Das gilt auch, wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit optionaler Bildunterschrift und einer Größe von bis zu 18 MB in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur dann, wenn seitdem jemand anderes in denselben Chat geschrieben hat. Der Entwurf trägt dann die Kennzeichnung **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Antwort wird mit ihrer Uhrzeit angezeigt, sobald WhatsApp sie bestätigt.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit dieser Person und stellt den Entwurf für dich auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir genehmigte Antwort sind sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um von deinem verknüpften WhatsApp aus darauf zu reagieren. Wähle dasselbe Emoji erneut, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## WhatsApp verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte und Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter synchronisiert. Auf der Karte siehst du, wie viele Nachrichten dabei übertragen werden.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang aufgehört hat.

Du richtest die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Landesvorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen angehefteten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine bereits verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf ihrer Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer und dann den Code ein, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird an derselben Stelle wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du deinen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

Deine WhatsApp-Synchronisierung sucht nach Profilbildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt für bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfo“ wird das Gruppenbild angezeigt, wenn WhatsApp es für dich bereitstellt. Andernfalls werden die Anfangsbuchstaben der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

## WhatsApp entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung selbst auf und löscht alles, was sie für WhatsApp gespeichert hat.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**. Drücke anschließend auf **Trennen**. Hebe die Verknüpfung danach auch auf deinem Handy auf.

## WhatsApp-Verknüpfung aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
