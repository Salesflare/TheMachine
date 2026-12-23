---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät für WhatsApp auf deinem Handy gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch ältere Chats, oft mehrere Jahre davon. Deine Machine speichert alles. Nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Begleittext wird als das angezeigt, was sie ist, zum Beispiel als „Foto“ mit dem passenden Symbol. WhatsApp-eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie reagiert. Tippe darauf, um zu sehen, wer wie reagiert hat. Wird eine Reaktion geändert, ersetzt sie die vorherige. Wird sie zurückgenommen, verschwindet sie. Eine Reaktion braucht nie eine Antwort und wird nie zu einer Aufgabe.

Sieh in deinem Posteingang und im Antwortfenster neben der Uhrzeit deiner Nachrichten nach. Ein graues Häkchen bedeutet, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe markiert wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, ist der Name mit ihrer Seite verknüpft. Gibt es keinen gespeicherten Namen, wird die Nummer angezeigt.

In einer Gruppe werden die Häkchen hervorgehoben, sobald alle Personen mit bekanntem Lesestatus die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Aus einem Anruf wird nie eine Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Die Funktion ist ausgeschaltet, bis du sie aktivierst. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeits-Chats liest: einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie die Freigabe ihn einordnet. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist, und den Text darauf. Beides gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert: Die Nachricht zeigt ihre Länge, **Transkript** und den gesprochenen Text. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird sofort danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits unterstützt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ist nichts davon verfügbar, bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Bei Included AI werden deine Sprachnachrichten über Microsoft Azure OpenAI transkribiert, genau wie der Text deiner Nachrichten. Sie werden auf deine monatliche Nutzung angerechnet, bis zu einem Viertel davon. Anfragen können auch außerhalb der EU verarbeitet werden.

Unterstützt werden Sprachnachrichten mit einer Länge von bis zu 10 Minuten und einer Größe von bis zu 3 MB, höchstens 200 pro Tag. Erfasst werden nur Sprachnachrichten, die nach dem Aktivieren der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden die Fotos und Sprachnachrichten, die noch darauf warten, verworfen. Das gilt auch, wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine Datei mit einer Größe von bis zu 18 MB und optionalem Begleittext in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. In diesem Fall steht im Entwurf **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Antwort wird mit ihrer Uhrzeit angezeigt, sobald WhatsApp den Versand bestätigt.

Um jemanden in einer Gruppe zu markieren, gib **@** ein und wähle die Person aus der Mitgliederliste der Gruppe aus. Du kannst auch weiterschreiben, um die Liste einzugrenzen. Verwende die Pfeiltasten und Enter oder Tab, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du ihn vollständig. Beim Senden wird die Person wie bei einer Markierung von deinem Handy aus richtig markiert. Ein von The Machine verfasster Entwurf markiert Mitglieder genauso.

Die Liste zeigt die Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Haben zwei Mitglieder denselben Namen, wird keines von beiden angezeigt. Eine Markierung im Begleittext einer Datei wird als normaler Text gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie gestartet.

WhatsApp bietet keine offizielle Möglichkeit, das zu tun. Nachrichten zu lesen und gelegentlich eine von dir freigegebene Antwort zu senden, führt sehr wahrscheinlich zu keinen Problemen. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat** und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte und Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird weiter dein Chatverlauf geladen. Auf der Karte siehst du, wie viele Nachrichten dabei geladen wurden.
   Dauert die Verbindung zu lange, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang aufgehört hat.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Landesvorwahl ein und drücke auf **Verbinden**. Es wird ein Code angezeigt. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Du kannst auch `assistant connect whatsapp` ausführen und den im Terminal angezeigten Code scannen. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen angehefteten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die schon vorher verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und anschließend den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird am selben Ort wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code anzufordern.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern für Personen in deinem Graph und aktive Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Wenn WhatsApp dir das Gruppenbild zur Verfügung stellt, wird es im Posteingang, im Kopf der Unterhaltung und unter „Unterhaltungsinfo“ angezeigt. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, die nicht im Adressbuch gespeichert sind, werden die Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter chattet, wird alle paar Tage erneut nach ihrem Bild gesucht.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**. Drücke anschließend auf **Trennen**. Hebe danach die Verknüpfung auch auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
