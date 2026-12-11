---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles. Nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Eine neue Nachricht erreicht deine Machine in etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit ihrem Typ und einem Symbol angezeigt, zum Beispiel als „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion erscheint wie in WhatsApp als kleines Emoji in der Ecke der Nachricht, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die alte, eine zurückgenommene verschwindet. Auf eine Reaktion muss nie geantwortet werden, und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein graues Häkchen bedeutet „Gesendet“, zwei graue Häkchen „Zugestellt“ und zwei farbige Häkchen „Gelesen“. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt.

In einer Gruppe werden die Häkchen farbig, sobald alle Personen mit bekanntem Empfangsstatus die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe erscheinen wie in WhatsApp im Chat, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe. Eine Anruftaste gibt es nicht.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist zunächst ausgeschaltet. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen beruflichen Chats liest: zum Beispiel einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich nach der Freigabe. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz wird es verschlüsselt und gelöscht, sobald die Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist, und den Text darin. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Das Foto wird in der Aufgabe und in der Nachricht angezeigt. Tippe darauf, um es in voller Größe zu sehen.

Eine Sprachnachricht wird transkribiert. Nur der Text wird gespeichert und wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Verwendet wird die Spracherkennung, die deine KI-Verbindung bereits unterstützt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Unterstützt werden Sprachnachrichten mit bis zu 10 Minuten und 3 MB, höchstens 200 pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Einschalten eingehen. Wenn du einen der Schalter ausschaltest, werden alle Fotos und Sprachnachrichten verworfen, die noch auf die Verarbeitung warten. Das gilt auch, wenn du die Funktion wieder einschaltest. Ein Einmalcode in einem Foto oder einer Sprachnachricht wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift in einen bestehenden Chat, und zwar erst, nachdem du die Nachricht in der Aufgabe freigegeben hast. Vor dem Senden wird die Datei in der Aufgabe angezeigt und du kannst sie öffnen. Dateien dürfen bis zu 18 MB groß sein. Wenn auf die WhatsApp-Nachricht geantwortet wird, aus der eine Aufgabe entstanden ist, zitiert die Antwort diese Nachricht, sofern danach weitere Nachrichten gesendet wurden oder es sich um einen Gruppenchat handelt. Im Entwurf steht dann **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über WhatsApp schreibst, erwähne das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenversand oder automatisiertes Senden kann zur Sperrung eines Kontos führen.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“, „Verknüpfte Geräte“ und „Gerät hinzufügen“, und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird dein Chatverlauf weiter übertragen. Auf der zugehörigen Karte wird die Anzahl der Nachrichten während der Übertragung angezeigt.
   Wenn die Verbindung zu lange dauert, erscheint nach einigen Minuten ein Hinweis. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich anschließend nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Handynummer mit Ländervorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“, „Verknüpfte Geräte“, „Gerät hinzufügen“ und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, eine festgelegte Version, deren Prüfsumme überprüft wurde ([Quelle](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die bereits verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Handynummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird an derselben Stelle wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und anschließend wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt bis zu 50 pro Tag. Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und in den Unterhaltungsinfos wird das Gruppenbild angezeigt, sofern WhatsApp es dir zur Verfügung stellt. Andernfalls werden die Gruppeninitialen angezeigt. Es wird nichts an die Person oder Gruppe gesendet.

## Entfernen

- Auf einer gehosteten Machine: Tippe auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht alle für WhatsApp gespeicherten Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann WhatsApp und **Details**, und tippe auf **Trennen**. Hebe die Verknüpfung anschließend auch auf deinem Handy auf.

## WhatsApp-Verknüpfung aufheben

Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“ und „Verknüpfte Geräte“, tippe auf deine Machine und melde sie ab.
