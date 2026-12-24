---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2f3cdf02f348a5c3
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine behält alles, aber nur Nachrichten der letzten 7 Tage werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was sie ist, zum Beispiel als „Foto“ mit dem entsprechenden Symbol. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die vorherige, eine zurückgenommene verschwindet. Auf eine Reaktion muss nie geantwortet werden, und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit deiner Nachrichten den Status. Ein grauer Haken bedeutet, dass die Nachricht gesendet wurde, zwei graue Haken bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Haken bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe markiert wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, führt der Name zu ihrer Seite. Ohne gespeicherten Namen wird die Nummer angezeigt.

In einer Gruppe werden die Haken hervorgehoben, sobald alle Personen, für die ein Lesestatus vorliegt, die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp im Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem Anruf, den du getätigt hast. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere anschließend **Fotos und Sprachnachrichten lesen**. The Machine liest dann Fotos und Sprachnachrichten in deinen Arbeitschats, zum Beispiel einen Beleg, einen Screenshot, ein Foto eines Briefs oder Formulars oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, richtet sich danach, wie er beim Teilen eingestuft wird. Ein Chat mit der Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es wie einen E-Mail-Anhang auf deiner Machine: Bei aktiviertem Nachrichtenschutz wird es verschlüsselt, und sobald die Nachricht gelöscht wird, wird auch das Foto gelöscht. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist, und den darin enthaltenen Text. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos aus Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert: Die Nachricht zeigt ihre Länge, **Transkript** und den gesprochenen Inhalt. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird direkt danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits bereitstellt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Wenn keine dieser Möglichkeiten verfügbar ist, bleibt eine Sprachnachricht als „Gesendete Audiodatei“ stehen.

Bei Included AI werden deine Sprachnachrichten zur Transkription an Microsoft Azure OpenAI gesendet, wie der Text deiner Nachrichten. Sie zählen zu deinem monatlichen Verbrauch, bis zu einem Viertel davon. Anfragen können auch außerhalb der EU verarbeitet werden.

Maximal 10 Minuten und 3 MB, 200 pro Tag, und nur Sprachnachrichten, die nach dem Einschalten eintreffen. Wenn du einen der beiden Schalter ausschaltest, werden die Fotos und Sprachnachrichten gelöscht, die noch auf die Verarbeitung warten, auch wenn du die Funktion wieder einschaltest. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei bis zu 18 MB, optional mit Bildunterschrift, in einen bestehenden Chat. Bevor du etwas aus einer Aufgabe sendest, kannst du die Datei im Entwurf öffnen.

Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Der Entwurf zeigt dann **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann die Nachricht senden, während deine Machine neue Nachrichten liest. Die Antwort zeigt ihre Sendezeit, sobald WhatsApp sie bestätigt.

Um jemanden in einer Gruppe zu markieren, tippe **@** und wähle die Person aus der Mitgliederliste der Gruppe aus oder tippe weiter, um die Liste einzugrenzen. Verwende die Pfeiltasten und Enter oder Tab, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du die gesamte Markierung. Beim Senden erhält die Person eine echte Markierung, wie von deinem Handy aus. Wenn The Machine einen Entwurf schreibt, markiert sie Mitglieder auf dieselbe Weise.

Die Liste zeigt Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Haben zwei Mitglieder denselben Namen, wird keiner von beiden angezeigt. Eine Markierung in der Bildunterschrift einer Datei wird als einfacher Text gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über WhatsApp sprichst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Antwort führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Zeiger über eine Nachricht oder halte sie gedrückt, um über dein verknüpftes WhatsApp darauf zu reagieren. Wähle dasselbe Emoji erneut, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach werden weiterhin deine Chatverläufe geladen. Auf der zugehörigen Karte wird währenddessen die Anzahl der Nachrichten angezeigt.
   Dauert die Verbindung zu lange, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du die Verbindung auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fragt dich dann nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer samt Ländervorwahl ein und drücke auf **Verbinden**. Es wird ein Code angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen, dann **Stattdessen mit Telefonnummer verknüpfen**, und gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine zuvor verknüpfte Machine behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird an derselben Stelle wie zuvor hergestellt, sodass deine Chats erhalten bleiben. Wenn du deinen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung angehalten und danach wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Bilder

Deine WhatsApp-Synchronisierung sucht nach Bildern von Personen in deinem Graph und in aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und unter „Unterhaltungsinfo“ wird das Gruppenbild angezeigt, wenn WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, die nicht in den Kontakten gespeichert sind, werden zunächst die Initialen angezeigt. Das Bild wird sichtbar, sobald die Person deine Nummer speichert. Solange ihr weiter chattet, wird das Bild alle paar Tage erneut abgerufen.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**, anschließend **Trennen**. Hebe danach auch die Verknüpfung auf deinem Handy auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, tippe auf deine Machine und melde sie ab.
