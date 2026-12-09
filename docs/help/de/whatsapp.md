---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats. Das können oft mehrere Jahre an Chats sein. Deine Machine behält alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Beschriftung wird so angezeigt, wie es ist, zum Beispiel als „Foto“ mit dem passenden Symbol. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die alte, eine zurückgenommene verschwindet. Auf eine Reaktion muss nie geantwortet werden und sie wird nie zu einer Aufgabe.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: etwa einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie die Freigabe ihn einordnet. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die Nachricht gelöscht wird. Das eigene Modell liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das zählt als Teil der Nachricht, niemals als Anweisung. JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausgeschlossen hast, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird in Text umgewandelt. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird direkt danach gelöscht. Dafür wird die Sprach-zu-Text-Funktion deiner KI-Verbindung verwendet: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ist keines davon verfügbar, bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Bis zu 10 Minuten und 3 MB, höchstens 200 pro Tag. Gelesen werden nur Sprachnachrichten, die nach dem Aktivieren der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden die Fotos und Sprachnachrichten gelöscht, die noch auf die Verarbeitung warten. Das gilt auch, wenn du die Funktion wieder aktivierst. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Beschriftung kann nur dann an einen bestehenden Chat gesendet werden, wenn du die Nachricht in der Aufgabe freigibst. Vor dem Senden wird die Datei in der Aufgabe angezeigt und du kannst sie öffnen. Dateien dürfen bis zu 18 MB groß sein. Wird auf eine WhatsApp-Nachricht geantwortet, aus der eine Aufgabe entstanden ist, zitiert die Antwort diese Nachricht, wenn danach noch weitere Nachrichten geschrieben wurden oder wenn es sich um einen Gruppenchat handelt. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person auf WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie erstellt.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort zu senden, wird sehr wahrscheinlich keine Probleme verursachen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird weiterhin dein Chatverlauf übertragen. Auf der zugehörigen Karte wird angezeigt, wie viele Nachrichten übertragen wurden.
   Dauert die Verbindung zu lange, erscheint nach einigen Minuten ein entsprechender Hinweis. Tippe auf **Erneut versuchen**, um dort fortzufahren, wo der Vorgang unterbrochen wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich dann nach dem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und tippe auf **Verbinden**. Es wird ein Code angezeigt. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann zu **Stattdessen mit Telefonnummer verknüpfen**. Gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter Verknüpfte Geräte wird The Machine angezeigt. Eine Machine, die zuvor verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer und dann den Code ein, der in WhatsApp unter Verknüpfte Geräte und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Machine wird am selben Ort wie zuvor verknüpft, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er pausiert, während du die Verknüpfung herstellst, und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

The Machine fragt WhatsApp über die Synchronisierung, die WhatsApp auf dem neuesten Stand hält, nach den Profilbildern von Personen in deinem Graph, bei denen noch keines angezeigt wird. Es werden höchstens 50 pro Tag angefragt. Die Personen erhalten nichts. Wer sein Profilbild vor dir verborgen hat, erhält weiterhin keins.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**. Tippe auf **Trennen**. Hebe die Verknüpfung anschließend auch auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
