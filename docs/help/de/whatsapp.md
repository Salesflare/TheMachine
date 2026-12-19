---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät auf deinem Handy gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch ältere Chats, oft von mehreren Jahren. Deine Machine speichert alles, aber nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine in etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer Bezeichnung und einem Symbol angezeigt, zum Beispiel „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Aus einer Reaktion wird nie eine Antwort benötigt oder eine Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein grauer Haken bedeutet gesendet, zwei graue Haken bedeuten zugestellt und zwei farbige Haken bedeuten gelesen. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe markiert wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, führt der Name zu ihrer Seite. Gibt es keinen gespeicherten Namen, wird die Nummer angezeigt.

In einer Gruppe werden die Haken farbig, sobald alle Personen, für die eine Lesebestätigung vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im jeweiligen Chat angezeigt: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ für einen Anruf, den du getätigt hast. Aus einem Anruf wird nie eine Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp, dann **Details**, und aktiviere **Fotos und Sprachnachrichten lesen**. The Machine liest dann Fotos und Sprachnachrichten in deinen Arbeitschats: einen Beleg, einen Screenshot, ein Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es wie einen E-Mail-Anhang auf deiner Machine: Bei aktivem Nachrichtenschutz ist es verschlüsselt. Wird die Nachricht gelöscht, wird auch das Foto gelöscht. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Fotos, die bereits gelesen wurden, werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert. Nur der Text bleibt gespeichert und wird wie die Nachricht verschlüsselt. Die Audiodatei wird sofort gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits bereitstellt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Es gelten die Grenzen von 10 Minuten und 3 MB sowie 200 Sprachnachrichten pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Einschalten der Funktion eingehen. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten, die noch darauf warten, verworfen, auch wenn du die Funktion wieder einschaltest. Ein Einmalcode in einer Sprachnachricht wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit bis zu 18 MB und optionaler Bildunterschrift in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur dann, wenn seitdem jemand anderes im selben Chat geschrieben hat. Der Entwurf ist dann mit **Als Antwort** gekennzeichnet.

Drücke im Posteingang auf **Senden**, um mit der Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Uhrzeit der Antwort wird angezeigt, sobald WhatsApp den Versand bestätigt.

Um jemanden in einer Gruppe zu markieren, tippe **@** und wähle die Person aus der Mitgliederliste der Gruppe aus. Du kannst auch weitertippen, um die Liste einzugrenzen. Verwende die Pfeiltasten und die Eingabetaste oder die Tabulatortaste, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du ihn vollständig. Beim Senden wird die Person wie beim Markieren auf deinem Handy tatsächlich markiert. Auch ein von The Machine verfasster Entwurf markiert Mitglieder auf dieselbe Weise.

Die Liste zeigt die Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Wenn zwei Mitglieder denselben Namen haben, wird keines von beiden angezeigt. Eine Markierung in der Bildunterschrift einer Datei wird als einfacher Text gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine sucht deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. The Machine beginnt nie einen neuen Chat.

WhatsApp bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Antwort verursacht sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um über dein verknüpftes WhatsApp darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“, „Verknüpfte Geräte“ und „Gerät verknüpfen“, und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter übertragen. Auf der zugehörigen Karte wird angezeigt, wie viele Nachrichten dabei eingehen.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach dem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Handynummer mit der Landesvorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“, „Verknüpfte Geräte“ und „Gerät verknüpfen“, tippe dann auf **Stattdessen mit Telefonnummer verknüpfen** und gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die zuvor verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, wird auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben** angezeigt. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Handynummer und anschließend den Code ein, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung pausiert und anschließend wieder gestartet.

Wenn WhatsApp zu lange zum Antworten braucht, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern für Personen in deinem Graph und für aktive Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, im Unterhaltungsheader und unter „Unterhaltungsinfo“ wird das Gruppenbild angezeigt, sofern WhatsApp es für dich bereitstellt. Andernfalls werden die Initialen der Gruppe angezeigt. Es wird nichts an die Person oder Gruppe gesendet.

Wenn jemand sein Bild vor Personen verbirgt, deren Nummer nicht gespeichert ist, werden dessen Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter miteinander schreibt, wird alle paar Tage erneut nach dem Bild gesucht.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp, dann **Details** und anschließend **Trennen**. Hebe danach auch die Verknüpfung auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“ und „Verknüpfte Geräte“, tippe auf deine Machine und melde sie ab.
