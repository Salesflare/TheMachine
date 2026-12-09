---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät in WhatsApp auf deinem Handy gelesen, ähnlich wie WhatsApp am Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre zurück. Deine Machine speichert alles, und nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer Bezeichnung wie „Foto“ und dem passenden Symbol angezeigt. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji an der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Wenn eine Reaktion geändert wird, ersetzt sie die alte. Wird sie zurückgenommen, verschwindet sie. Auf eine Reaktion muss nie geantwortet werden und sie wird nie zu einer Aufgabe.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest, zum Beispiel eine Quittung, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich nach der Freigabe. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz ist es verschlüsselt und wird gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das zählt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du auslässt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß zu sehen.

Eine Sprachnachricht wird transkribiert. Nur der Text wird gespeichert und wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Dafür wird die bereits in deiner KI-Verbindung verfügbare Spracherkennung verwendet: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Gesendetes Audio“ stehen.

Bis zu 10 Minuten und 3 MB, höchstens 200 pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Einschalten der Funktion eingehen. Wenn du einen der Schalter ausschaltest, werden die dort noch wartenden Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion wieder einschaltest. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift in einen bestehenden Chat, und nur nachdem du die Nachricht in der Aufgabe freigegeben hast. Vor dem Senden wird die Datei in der Aufgabe angezeigt und du kannst sie öffnen. Dateien dürfen bis zu 18 MB groß sein. Wenn eine Aufgabe aus einer WhatsApp-Nachricht stammt, wird diese Nachricht zitiert, wenn danach noch etwas geschrieben wurde oder die Nachricht in einer Gruppe steht. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person auf WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn überprüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird dein Chatverlauf weiter geladen. Auf der zugehörigen Kachel wird angezeigt, wie viele Nachrichten dabei geladen wurden.
   Wenn die Verbindung zu lange dauert, wird das nach einigen Minuten angezeigt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und tippe auf **Verbinden**. Ein Code wird angezeigt. Öffne WhatsApp auf deinem Handy und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird dir angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quelle](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird sie als The Machine angezeigt. Eine zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Kachel **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und anschließend den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung angehalten und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

The Machine fragt WhatsApp über die Synchronisierung, die WhatsApp auf dem aktuellen Stand hält, nach Profilbildern von Personen in deinem Graph, denen noch eins fehlt. Es werden höchstens 50 pro Tag abgefragt. An diese Personen wird nichts gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Bild.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf deiner Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht alle gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann WhatsApp und **Details**, und tippe auf **Trennen**. Hebe die Verknüpfung anschließend auch auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy und gehe zu Einstellungen, Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
