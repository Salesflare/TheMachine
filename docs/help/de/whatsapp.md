---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät von WhatsApp auf deinem Handy gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine behält alles, aber nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit einer Bezeichnung und dem passenden Symbol angezeigt, zum Beispiel „Foto“. Automatische Hinweise von WhatsApp, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die vorherige. Wird eine Reaktion zurückgenommen, verschwindet sie. Auf eine Reaktion musst du nie antworten und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Zustellstatus. Ein graues Häkchen bedeutet „gesendet“, zwei graue Häkchen bedeuten „zugestellt“ und zwei hervorgehobene Häkchen bedeuten „gelesen“. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe erwähnt wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, führt der Name zu ihrer Seite. Ohne gespeicherten Namen wird die Nummer angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen mit bekannter Lesebestätigung die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ für einen Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe. Eine Anruftaste gibt es nicht.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter „**Verbindungen**“ WhatsApp und dann „**Details**“. Aktiviere „**Fotos und Sprachnachrichten lesen**“, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: zum Beispiel eine Quittung, einen Screenshot, das Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit „**Auch in privaten Chats**“ werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, hängt davon ab, wie er beim Teilen eingeordnet wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: Bei aktiviertem Nachrichtenschutz wird es verschlüsselt und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist, und den darin enthaltenen Text. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausgeschlossen hast, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert, und nur der Text wird gespeichert. Er ist wie die Nachricht verschlüsselt. Die Audiodatei wird sofort gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits nutzt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht „Gesendete Audiodatei“.

Es werden nur Sprachnachrichten verarbeitet, die nach dem Aktivieren der Funktion eingehen. Sie dürfen bis zu 10 Minuten lang und 3 MB groß sein. Es sind höchstens 200 pro Tag möglich. Wenn du einen der Schalter ausschaltest, werden die Fotos und Sprachnachrichten verworfen, die noch auf Verarbeitung warten, auch wenn du die Funktion später wieder aktivierst. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine Datei mit optionaler Bildunterschrift und einer Größe von bis zu 18 MB in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur dann, wenn seitdem jemand anderes im selben Chat geschrieben hat. In diesem Fall steht im Entwurf „**Als Antwort**“.

Drücke im Posteingang auf „**Senden**“, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Antwort erhält eine Uhrzeit, sobald WhatsApp den Versand bestätigt.

Um jemanden in einer Gruppe zu erwähnen, gib „**@**“ ein und wähle die Person aus der Mitgliederliste der Gruppe aus. Oder tippe weiter, um die Liste einzugrenzen. Verwende die Pfeiltasten und Enter oder Tab, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du die ganze Erwähnung. Beim Senden erhält die Person eine echte Erwähnung wie von deinem Handy. Auch Entwürfe, die The Machine schreibt, erwähnen Gruppenmitglieder auf diese Weise.

Die Liste enthält Gruppenmitglieder, die WhatsApp auf deiner Machine anzeigt. Haben zwei Mitglieder denselben Namen, wird keiner von beiden angezeigt. Eine Erwähnung in der Bildunterschrift einer Datei wird als normaler Text gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet keine offizielle Möglichkeit dafür. Nachrichten zu lesen und gelegentlich eine von dir freigegebene Antwort zu senden, führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard „**Verbindungen**“ und dann „**Chat**“. Wähle WhatsApp aus.
2. Drücke auf „**QR-Code zeigen**“.
3. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“, „Verknüpfte Geräte“ und „Gerät verknüpfen“. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter geladen. Auf der zugehörigen Karte siehst du, wie viele Nachrichten bereits geladen wurden.
   Dauert die Verbindung zu lange, wird das nach einigen Minuten angezeigt. Drücke auf „**Erneut versuchen**“, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne „**Am Handy? Stattdessen mit einem Code verknüpfen**“, gib deine Nummer ein und drücke auf „**Code holen**“. WhatsApp fragt dann nach diesem Code.

Auf deinem eigenen Computer: Öffne „**Verbindungen**“ und dann „**Chat**“. Wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und drücke auf „**Verbinden**“. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“ und „Verknüpfte Geräte“, tippe auf „Gerät verknüpfen“ und dann auf „Stattdessen mit Telefonnummer verknüpfen“. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die du zuvor verknüpft hast, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte „**WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**“. Drücke auf „**Neu verbinden**“ und verknüpfe sie erneut: Gib deine Telefonnummer und den Code ein, der in WhatsApp unter „Verknüpfte Geräte“ und „Stattdessen mit Telefonnummer verknüpfen“ angezeigt wird. Die Verbindung wird am selben Ort wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung angehalten und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf „**Erneut versuchen**“, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern für Personen in deinem Graph und aktive Gruppen. Insgesamt werden bis zu 50 Bilder pro Tag gesucht. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und in den Chat-Infos wird das Gruppenbild angezeigt, wenn WhatsApp es dir zur Verfügung stellt. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, deren Nummer nicht gespeichert ist, werden dessen Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter chattet, wird alle paar Tage erneut nach dem Bild gesucht.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite daneben auf „**Entfernen**“. Deine Machine hebt die Verknüpfung auf und löscht die für WhatsApp gespeicherten Daten.
- Auf deinem eigenen Computer: Öffne „**Verbindungen**“, wähle WhatsApp und dann „**Details**“ und drücke auf „**Trennen**“. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu „Einstellungen“ und „Verknüpfte Geräte“, tippe auf deine Machine und melde sie ab.
