---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten erst nach deiner Freigabe.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## Was gelesen wird

Deine WhatsApp-Chats, als verknüpftes Gerät in WhatsApp auf deinem Handy, ähnlich wie WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine bewahrt alles auf. Nur Nachrichten der letzten 7 Tage werden zu Aufgaben.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was es ist, zum Beispiel als „Foto“ mit dem entsprechenden Symbol. WhatsApps eigene Hinweise, etwa zum Verschlüsseln oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

## Fotos und Sprachnachrichten lesen

Die Funktion ist zunächst ausgeschaltet. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeits-Chats liest: eine Quittung, einen Screenshot, ein Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er beim Teilen erkannt wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es wie einen E-Mail-Anhang auf deiner Machine: Bei aktiviertem Nachrichtenschutz ist es verschlüsselt und wird gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das gilt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos aus Chats, die du ausschließt, werden niemals heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß zu sehen.

Eine Sprachnachricht wird transkribiert, und nur der Text bleibt gespeichert, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Sprache-zu-Text-Funktion verwendet, die bereits mit deiner KI-Verbindung verfügbar ist: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Bis zu 10 Minuten und 3 MB, 200 pro Tag. Es werden nur Sprachnachrichten verarbeitet, die nach dem Aktivieren der Funktion eingehen. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten, die noch darauf warten, verworfen, auch wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift in einen bestehenden Chat, aber erst, nachdem du die Nachricht in der Aufgabe freigegeben hast. Bevor du sie sendest, zeigt die Aufgabe die Datei an, die du öffnen kannst. Eine Datei darf bis zu 18 MB groß sein. Eine Antwort auf die WhatsApp-Nachricht, aus der eine Aufgabe entstanden ist, zitiert diese Nachricht, wenn danach noch etwas geschrieben wurde oder wenn sie in einer Gruppe gesendet wurde. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person auf WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Es wird niemals ein neuer Chat begonnen.

WhatsApp bietet keine offizielle Möglichkeit, das zu tun. Lesen und gelegentlich eine von dir freigegebene Antwort zu senden, führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp die Einstellungen, dann Verknüpfte Geräte und Gerät verknüpfen, und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird dein Chatverlauf weiter übertragen. Auf der zugehörigen Karte wird angezeigt, wie viele Nachrichten noch übertragen werden.
   Wenn die Verbindung zu lange dauert, wird das nach ein paar Minuten angezeigt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang unterbrochen wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne auf deinem Handy in WhatsApp die Einstellungen, dann Verknüpfte Geräte und Gerät verknüpfen. Tippe anschließend auf **Stattdessen mit Telefonnummer verknüpfen** und gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den im Terminal angezeigten Code. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter Verknüpfte Geräte wird sie als The Machine angezeigt. Eine zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter Verknüpfte Geräte und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird an derselben Stelle wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

The Machine fragt WhatsApp über die Synchronisierung, die WhatsApp auf dem neuesten Stand hält, nach den Profilbildern von Personen in deinem Graph, denen noch eins fehlt. Es werden höchstens 50 pro Tag angefragt. An diese Personen wird nichts gesendet. Wer sein Bild vor dir verbirgt, hat weiterhin keines.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf deiner Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und **Details**, dann tippe auf **Trennen**. Hebe anschließend auch die Verknüpfung auf deinem Handy auf.

## WhatsApp-Verknüpfung aufheben

Öffne auf deinem Handy in WhatsApp die Einstellungen, dann Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
