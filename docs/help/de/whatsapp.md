---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats als verknüpftes Gerät lesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem Computer als verknüpftes Gerät deiner WhatsApp auf dem Handy gelesen. Wenn du WhatsApp verbindest, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine speichert alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten sind nach etwa 15 Sekunden auf deiner Machine.

Am Anfang ist **Privat** ausgewählt. Wähle **Arbeit** und dein Unternehmen aus, wenn du ein Handy für die Arbeit nutzt. Weitere Infos findest du unter [Beruflich oder privat](connections.md#work-or-personal).

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird mit ihrem Typ und Symbol angezeigt, zum Beispiel als „Foto“. WhatsApp-eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Ein Foto oder Video, das in HD gesendet wird, ist eine Nachricht, wie in WhatsApp. Fotos werden in der scharfen Version angezeigt. Ein älteres HD-Foto kann trotzdem zweimal angezeigt werden. Sobald beide Versionen auf dem Bildschirm waren, werden sie beim nächsten Öffnen des Chats zusammengeführt.

Ein Chat wird unter seinem Namen angezeigt. Wenn WhatsApp den Namen einer Gruppe erst später erkennt, wird er auch bei älteren Nachrichten angezeigt. Eine Gruppe ohne Namen wird als „WhatsApp-Gruppe“ mit einigen ihrer Mitglieder angezeigt. Eine Person, die du nicht gespeichert hast, wird mit ihrer Nummer angezeigt.

Eine Abstimmung in einer Umfrage wird mit der Auswahl und der Frage als „Abgestimmt:“ angezeigt. Wenn deine Machine die Auswahl nicht lesen kann, wird die Abstimmung nicht in deinen Listen angezeigt. Für eine Abstimmung ist keine Antwort nötig und sie wird nie zu einer Aufgabe.

Eine Reaktion wird wie in WhatsApp als kleines Emoji an der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die vorherige. Eine zurückgenommene Reaktion verschwindet. Für eine Reaktion ist keine Antwort nötig und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten ihren Status. Ein graues Häkchen bedeutet „gesendet“, zwei graue Häkchen bedeuten „zugestellt“ und zwei hervorgehobene Häkchen bedeuten „gelesen“. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe erwähnt wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, führt der Name zu ihrer Seite. Ohne gespeicherten Namen wird ihre Nummer angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen mit bekannter Lesebestätigung die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist ausgeschaltet, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Schalte **Fotos und Sprachnachrichten lesen** ein, damit The Machine Fotos und Sprachnachrichten in deinen beruflichen Chats liest, zum Beispiel einen Beleg, einen Screenshot, ein Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie er beim Teilen behandelt wird. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz eingeschaltet ist, und gelöscht, sobald die Nachricht gelöscht wird. Das Modell der Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Das zählt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß zu sehen.

Eine Sprachnachricht wird transkribiert: Die Nachricht zeigt ihre Länge, **Transkript** und den gesprochenen Inhalt. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort gelöscht. Dafür wird die Spracherkennung genutzt, die deine KI-Verbindung bereits bereitstellt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Möglichkeiten bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Wenn The Machine OpenClaw nicht mehr nutzt, übernimmt ein von dir eingerichtetes Spracherkennungsmodell die Transkription. Wenn es keines gibt, transkribiert deine Machine die Nachricht selbst und die Aufnahme verlässt sie nicht.

Bei Included AI werden deine Sprachnachrichten zum Transkribieren an Microsoft Azure OpenAI gesendet, genau wie der Text deiner Nachrichten. Sie werden auf deinen monatlichen Verbrauch angerechnet, bis zu einem Viertel davon. Anfragen können auch außerhalb der EU verarbeitet werden.

Sprachnachrichten dürfen bis zu 10 Minuten lang und 3 MB groß sein. Pro Tag sind 200 möglich. Berücksichtigt werden nur Sprachnachrichten, die nach dem Einschalten der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden die Fotos und Sprachnachrichten, die noch ausstehen, verworfen, auch wenn du die Funktion wieder einschaltest. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei mit bis zu 18 MB und optionaler Bildunterschrift in einen bestehenden Chat. Bevor du eine Datei aus einer Aufgabe sendest, kannst du sie im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Der Entwurf einer Aufgabe zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Der Entwurf trägt dann den Hinweis **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu starten. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Antwort wird mit ihrer Uhrzeit angezeigt, sobald WhatsApp sie bestätigt.

Um jemanden in einer Gruppe zu erwähnen, gib **@** ein und wähle die Person aus der Mitgliederliste der Gruppe aus. Oder tippe weiter, um die Liste einzugrenzen. Verwende die Pfeiltasten und die Eingabetaste oder Tabulatortaste, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du die gesamte Erwähnung. Beim Senden erhält die Person eine echte Erwähnung, wie von deinem Handy aus. Entwürfe, die The Machine schreibt, erwähnen Mitglieder genauso.

Die Liste zeigt die Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Wenn zwei Mitglieder denselben Namen haben, wird keines von beiden angezeigt. Eine Erwähnung in der Bildunterschrift einer Datei wird als normaler Text gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person auf WhatsApp schreibst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Antworten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp darauf zu reagieren. Wähle dasselbe Emoji noch einmal, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## WhatsApp verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“ und „Gerät verknüpfen“. Scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach werden weiterhin Chatverläufe geladen. Auf der dazugehörigen Karte wird angezeigt, wie viele Nachrichten gerade geladen werden.
   Wenn das Verbinden zu lange dauert, erscheint nach einigen Minuten ein Hinweis. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang aufgehört hat.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach dem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“ und „Gerät verknüpfen“. Tippe anschließend auf „Stattdessen mit Telefonnummer verknüpfen“ und gib den Code ein.

Du kannst auch `assistant connect whatsapp` ausführen und den im Terminal angezeigten Code scannen. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, der anhand seiner Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die schon einmal verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und „Stattdessen mit Telefonnummer verknüpfen“ angezeigt wird. Die Machine wird wieder am selben Ort verknüpft, sodass deine Chats erhalten bleiben. Wenn du deinen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung angehalten und danach fortgesetzt.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das während der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Chat-Info“ wird das Gruppenbild angezeigt, wenn WhatsApp es für dich bereitstellt. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, die nicht in den Kontakten gespeichert sind, werden die Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter miteinander schreibt, wird alle paar Tage erneut nach dem Bild gesucht.

## WhatsApp entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht alle für WhatsApp gespeicherten Daten.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle WhatsApp und dann **Details** und **Trennen**. Die Chats, die deine Machine gespeichert hat, bleiben erhalten, bis du **Verbindung trennen und Daten löschen** auswählst oder [Daten löschen](connections.md#remove-one). Hebe die Verknüpfung anschließend auch auf deinem Handy auf.

## WhatsApp-Verknüpfung aufheben

Öffne auf deinem Handy in WhatsApp „Einstellungen“ und dann „Verknüpfte Geräte“. Tippe auf deine Machine und melde sie ab.
