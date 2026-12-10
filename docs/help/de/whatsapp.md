---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät in WhatsApp auf deinem Handy gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles. Nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit ihrem Typ und Symbol angezeigt, zum Beispiel als „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion erfordert nie eine Antwort und wird nie zu einer Aufgabe.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder bei einem Anruf von dir „Sprachanruf · Keine Antwort“. Ein Anruf wird nie zu einer Aufgabe. Es gibt auch keine Anruffunktion.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz ist es verschlüsselt. Wird die Nachricht gelöscht, wird auch das Foto gelöscht. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist, und den darin enthaltenen Text. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Fotos, die bereits gelesen wurden, werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird verschriftlicht. Nur der Text wird gespeichert und wie die Nachricht verschlüsselt. Die Audiodatei wird sofort gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits nutzt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Sprachnachrichten dürfen bis zu 10 Minuten lang und 3 MB groß sein. Es werden höchstens 200 pro Tag verarbeitet, und nur Sprachnachrichten, die nach dem Einschalten der Funktion ankommen. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten verworfen, die noch darauf warten, gelesen zu werden. Das gilt auch, wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift kann an einen bestehenden Chat gesendet werden, aber erst, nachdem du die Nachricht in der Aufgabe freigegeben hast. Vor dem Senden wird die Datei in der Aufgabe angezeigt und du kannst sie öffnen. Dateien dürfen bis zu 18 MB groß sein. Eine Antwort auf die WhatsApp-Nachricht, aus der eine Aufgabe entstanden ist, zitiert diese Nachricht, wenn danach noch weitere Nachrichten gesendet wurden oder wenn es sich um einen Gruppenchat handelt. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp kommunizierst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und wechselt zu WhatsApp, damit du den Entwurf prüfen und senden kannst. The Machine beginnt nie einen neuen Chat.

WhatsApp bietet keine offizielle Möglichkeit, das zu tun. Lesen und gelegentlich eine von dir freigegebene Antwort senden ist sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird weiterhin dein Chatverlauf geladen. Auf der Karte siehst du, wie viele Nachrichten dabei verarbeitet werden.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang unterbrochen wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Landesvorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Bei der WhatsApp-Synchronisierung werden Bilder von Personen in deinem Graph und aktiven Gruppen gesucht, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfos“ wird das Gruppenbild angezeigt, wenn WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle WhatsApp und dann **Details** aus. Tippe anschließend auf **Trennen**. Hebe die Verknüpfung danach auch auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
