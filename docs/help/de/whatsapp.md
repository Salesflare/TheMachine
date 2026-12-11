---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät von WhatsApp auf deinem Handy gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch ältere Chats, oft mehrere Jahre davon. Deine Machine speichert alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten kommen innerhalb von etwa 15 Sekunden auf deiner Machine an.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einem passenden Symbol als das angezeigt, was es ist, zum Beispiel als „Foto“. Whatsapps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji an der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die alte. Wird sie zurückgenommen, verschwindet sie. Auf eine Reaktion muss nie geantwortet werden, und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Zustellstatus. Ein graues Häkchen bedeutet „Gesendet“, zwei graue Häkchen bedeuten „Zugestellt“ und zwei hervorgehobene Häkchen bedeuten „Gelesen“.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen mit bekannter Lesebestätigung die Nachricht gelesen haben. Ohne Lesebestätigung bleiben die Häkchen grau. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im jeweiligen Chat angezeigt: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Schalte **Fotos und Sprachnachrichten lesen** ein, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: zum Beispiel einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er geteilt wird. Ein Chat mit der Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, wenn die Nachricht gelöscht wird. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es vergrößert anzusehen.

Eine Sprachnachricht wird transkribiert, und nur der Text wird gespeichert, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits eingerichtet hat: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Unterstützt werden Sprachnachrichten mit einer Länge von bis zu 10 Minuten und einer Größe von bis zu 3 MB, höchstens 200 pro Tag. Gelesen werden nur Sprachnachrichten, die eingehen, nachdem du die Funktion eingeschaltet hast. Wenn du einen der Schalter ausschaltest, werden noch ausstehende Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was sie senden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift kann an einen bereits bestehenden Chat gesendet werden, aber erst, nachdem du die Nachricht in der Aufgabe freigegeben hast. Vor dem Senden zeigt die Aufgabe die Datei an, und du kannst sie öffnen. Dateien dürfen bis zu 18 MB groß sein. Wenn eine Aufgabe auf einer WhatsApp-Nachricht basiert, wird diese Nachricht zitiert, sofern danach noch weitere Nachrichten gesendet wurden oder der Chat eine Gruppe ist. Im Entwurf steht dann **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingeht, du aber auf WhatsApp mit der Person schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Antworten führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp „Einstellungen“, „Verknüpfte Geräte“ und „Gerät verknüpfen“. Scanne dann den QR-Code.
4. Innerhalb einer Minute wird WhatsApp als verbunden angezeigt. Dein Chatverlauf wird danach weiter synchronisiert. Auf der Karte siehst du, wie viele Nachrichten dabei eingehen.
   Wenn die Verbindung zu lange dauert, wird dir das nach einigen Minuten mitgeteilt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Handynummer mit Ländervorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne auf deinem Handy in WhatsApp „Einstellungen“, „Verknüpfte Geräte“ und „Gerät verknüpfen“. Tippe dann auf „Stattdessen mit Telefonnummer verknüpfen“ und gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen angehefteten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Bei einer Machine, die schon einmal verknüpft war, bleibt dort der alte Name stehen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Handynummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und „Stattdessen mit Telefonnummer verknüpfen“ angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du deinen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird dir das bei der Einrichtung mitgeteilt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfos“ wird das Gruppenbild angezeigt, sofern WhatsApp es dir zur Verfügung stellt. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung selbst auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann WhatsApp und **Details**, und tippe auf **Trennen**. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## Verknüpfung in WhatsApp aufheben

Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“. Tippe auf deine Machine und melde sie ab.
