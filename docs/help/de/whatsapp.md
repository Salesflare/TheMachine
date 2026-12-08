---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## Was sie liest

Deine WhatsApp-Chats, wie auf einem mit dem WhatsApp-Konto deines Handys verknüpften Gerät, zum Beispiel WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine behält alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit dem passenden Symbol als das angezeigt, was sie ist, zum Beispiel „Foto“. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: etwa einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten aus deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell liest, was auf dem Foto zu sehen ist, und den Text darauf. Beides gilt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos aus Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzuzeigen.

Eine Sprachnachricht wird transkribiert, und nur der Text wird gespeichert, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung verwendet, die bereits über deine KI-Verbindung verfügbar ist: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Audio gesendet“ erhalten.

Bis zu 10 Minuten und 3 MB, 200 pro Tag, und nur Sprachnachrichten, die nach dem Einschalten eintreffen. Wenn du einen der Schalter ausschaltest, werden noch ausstehende Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion wieder einschaltest. Ein einmaliger Code darin wird ausgelassen.

## Was sie senden kann

Einen Text oder eine Datei mit optionaler Bildunterschrift in einen bestehenden Chat, aber erst, nachdem du die Nachricht in der Aufgabe freigegeben hast. Vor dem Senden zeigt die Aufgabe die Datei an, die du öffnen kannst. Eine Datei darf bis zu 18 MB groß sein. Eine Antwort auf die WhatsApp-Nachricht, aus der eine Aufgabe entstanden ist, zitiert diese Nachricht, wenn danach noch etwas geschrieben wurde oder wenn sie in einer Gruppe gesendet wurde. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber auf WhatsApp mit der Person schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und wechselt zum WhatsApp-Entwurf, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

WhatsApp bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Antwort führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte und Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird dein Chatverlauf weiter synchronisiert. Auf der zugehörigen Karte wird angezeigt, wie viele Nachrichten dabei eingehen.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du alles auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dann nach dem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, eine festgelegte Version, deren Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine bereits zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach fortgesetzt.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

The Machine fragt WhatsApp nach den Profilbildern von Personen in deinem Graph, bei denen noch keines vorhanden ist. Das passiert über die Synchronisierung, die WhatsApp auf dem neuesten Stand hält, und höchstens 50-mal am Tag. An diese Personen wird nichts gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Bild.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann WhatsApp und **Details**. Tippe auf **Trennen**. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und Verknüpfte Geräte, tippe auf deine Machine und melde sie ab.
