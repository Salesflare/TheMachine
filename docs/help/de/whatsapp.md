---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 8549be5d91b5a0dc
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie bei WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine bewahrt alles auf. Nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was es ist, zum Beispiel als „Foto“ mit dem entsprechenden Symbol. WhatsApp-eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

Ein Foto oder Video, das in HD gesendet wird, ist wie in WhatsApp eine Nachricht. Fotos werden in ihrer scharfen Version angezeigt. Ein älteres HD-Foto kann trotzdem zweimal erscheinen. Sobald beide auf dem Bildschirm angezeigt wurden, werden sie beim nächsten Öffnen des Chats zusammengeführt.

Eine Reaktion wird wie in WhatsApp als kleines Emoji in der Ecke der Nachricht angezeigt, auf die sie sich bezieht. Tippe darauf, um zu sehen, wer wie reagiert hat. Eine geänderte Reaktion ersetzt die alte. Wird eine Reaktion zurückgenommen, verschwindet sie. Auf eine Reaktion muss nie geantwortet werden und sie wird nie zu einer Aufgabe.

Im Posteingang und im Antwortfenster siehst du neben der Uhrzeit den Status deiner Nachrichten. Ein grauer Haken bedeutet, dass die Nachricht gesendet wurde, zwei graue Haken bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Haken bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt.

Wenn jemand in einer Gruppe markiert wird, zeigt die Nachricht wie in WhatsApp „@“ und den Namen der Person. Wenn The Machine die Person kennt, wird der Name mit ihrer Seite verknüpft. Gibt es keinen gespeicherten Namen, wird die Nummer angezeigt.

In einer Gruppe werden die Haken hervorgehoben, sobald alle Personen mit bekanntem Lesestatus die Nachricht gelesen haben. Wenn du die Unterhaltung hier öffnest, wird keine Lesebestätigung gesendet.

Anrufe werden wie in WhatsApp in dem Chat angezeigt, in dem sie stattgefunden haben: „Sprachanruf · 19 Sek.“, „Verpasster Sprachanruf“ in Orange oder „Sprachanruf · Keine Antwort“ bei einem von dir getätigten Anruf. Ein Anruf wird nie zu einer Aufgabe, und es gibt keine Anruftaste.

## Fotos und Sprachnachrichten lesen

Diese Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen beruflichen Chats liest: einen Beleg, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat beruflich oder privat ist, richtet sich danach, wie die Freigabe ihn einordnet. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die zugehörige Nachricht gelöscht wird. Das eigene Modell von The Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das zählt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein einmaliger Code auf einem Foto wird ausgelassen.

Fotos in Chats, die du ausschließt, werden nie heruntergeladen oder gelesen. Bereits gelesene Fotos werden zusammen mit ihren Nachrichten gelöscht.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert: Die Nachricht zeigt ihre Länge, **Transkript** und den gesprochenen Text. Gespeichert wird nur der Text, verschlüsselt wie die Nachricht. Die Audiodatei wird direkt danach gelöscht. Dafür wird die Spracherkennung verwendet, die deine KI-Verbindung bereits nutzt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt eine Sprachnachricht „Gesendete Audiodatei“.

Wenn The Machine OpenClaw nicht mehr verwendet, übernimmt ein von dir eingerichtetes Spracherkennungsmodell die Transkription. Ohne ein solches Modell transkribiert deine Machine die Nachricht selbst, und die Aufnahme verlässt sie nie.

Bei Included AI werden deine Sprachnachrichten zur Transkription an Microsoft Azure OpenAI gesendet, genau wie der Text deiner Nachrichten. Sie zählen zu deinem monatlichen Kontingent, bis zu einem Viertel davon. Anfragen können auch außerhalb der EU verarbeitet werden.

Es gelten folgende Limits: bis zu 10 Minuten und 3 MB, 200 pro Tag. Berücksichtigt werden nur Sprachnachrichten, die nach dem Einschalten eingehen. Wenn du einen der beiden Schalter ausschaltest, werden die noch ausstehenden Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion danach wieder einschaltest. Ein einmaliger Code darin wird ausgelassen.

## Was gesendet werden kann

Sende einen Text oder eine einzelne Datei bis zu 18 MB mit optionaler Bildunterschrift in einen bestehenden Chat. Bevor du eine Datei aus einer Aufgabe sendest, kannst du sie im Entwurf öffnen.

Wenn du in der Unterhaltung eine Nachricht eingibst, wird sie ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. In diesem Fall steht im Entwurf **Als Antwort**.

Drücke im Posteingang auf **Senden**, um die Antwort zu beginnen. WhatsApp kann Nachrichten senden, während deine Machine neue Nachrichten liest. Die Uhrzeit der Antwort wird angezeigt, sobald WhatsApp sie bestätigt.

Um jemanden in einer Gruppe zu markieren, gib **@** ein und wähle die Person aus der Mitgliederliste der Gruppe aus. Du kannst auch weitertippen, um die Liste einzugrenzen. Verwende die Pfeiltasten und Enter oder Tab, oder tippe auf einen Namen. Der Name wird in deiner Nachricht hervorgehoben. Mit der Rücktaste entfernst du ihn vollständig. Wenn du die Nachricht sendest, erhält die Person eine echte Markierung wie bei einer Nachricht von deinem Handy. Auch ein von The Machine verfasster Entwurf markiert Mitglieder auf diese Weise.

Die Liste zeigt die Gruppenmitglieder, die WhatsApp auf deiner Machine aufführt. Haben zwei Mitglieder denselben Namen, wird keines von beiden angezeigt. Eine Markierung in der Bildunterschrift einer Datei wird als normaler Text gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der betreffenden Person über WhatsApp kommunizierst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit dieser Person und stellt den Entwurf für dich auf WhatsApp um, damit du ihn prüfen und senden kannst. The Machine beginnt nie einen neuen Chat.

WhatsApp bietet dafür keine offizielle Möglichkeit. Nachrichten zu lesen und gelegentlich eine von dir freigegebene Antwort zu senden, führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften WhatsApp zu reagieren. Wähle dasselbe Emoji erneut aus, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Drücke auf **QR-Code zeigen**.
3. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte und Gerät verknüpfen. Scanne dann den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Dein Chatverlauf wird danach weiter geladen. Auf der zugehörigen Karte wird angezeigt, wie viele Nachrichten noch eingehen.
   Dauert das Verbinden zu lange, wird das nach einigen Minuten angezeigt. Drücke auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang angehalten wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und drücke auf **Code holen**. WhatsApp fordert dich dann zur Eingabe des Codes auf.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Landesvorwahl ein und drücke auf **Verbinden**. Ein Code wird angezeigt. Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen und dann **Stattdessen mit Telefonnummer verknüpfen**. Gib anschließend den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren. Dabei handelt es sich um einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die schon einmal verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der zugehörigen Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Drücke auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verknüpfung wird am selben Ort wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, um WhatsApp synchron zu halten, wird er während der Verknüpfung angehalten und danach wieder gestartet.

Wenn WhatsApp zu lange für eine Antwort braucht, wird das bei der Einrichtung angezeigt. Drücke eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

Deine WhatsApp-Synchronisierung sucht nach Profilbildern von Personen in deinem Graph und aktiven Gruppen, insgesamt bis zu 50 pro Tag. Die Bilder bleiben auf deiner Machine. Im Posteingang, in der Kopfzeile der Unterhaltung und in den Unterhaltungsinfos wird das Gruppenbild angezeigt, wenn WhatsApp es für dich verfügbar macht. Andernfalls werden die Initialen der Gruppe angezeigt. An die Person oder Gruppe wird nichts gesendet.

Wenn jemand sein Bild vor Personen verbirgt, die nicht in seinen Kontakten gespeichert sind, werden die Initialen angezeigt, bis die Person deine Nummer speichert. Solange ihr weiter chattet, wird alle paar Tage erneut nach dem Bild gesucht.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf der Einrichtungsseite neben WhatsApp auf **Entfernen**. Deine Machine hebt die Verknüpfung selbst auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp und dann **Details**. Drücke anschließend auf **Trennen**. Hebe danach auch auf deinem Handy die Verknüpfung auf.

## Verknüpfung in WhatsApp aufheben

Öffne WhatsApp auf deinem Handy, gehe zu Einstellungen und dann zu Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
