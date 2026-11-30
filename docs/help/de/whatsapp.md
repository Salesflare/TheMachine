---
title: WhatsApp
area: connections
summary: Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät gelesen. Antworten erst nach deiner Freigabe.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## Was gelesen wird

Deine WhatsApp-Chats werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie WhatsApp auf einem Computer. Wenn du die Verbindung herstellst, sendet WhatsApp auch deine älteren Chats, oft mehrere Jahre davon. Deine Machine bewahrt alles auf. Nur Nachrichten aus den letzten 7 Tagen werden zu Aufgaben.

Ein Foto, eine Sprachnachricht oder eine Datei ohne Bildunterschrift wird als das angezeigt, was es ist, zum Beispiel als „Foto“ mit dem passenden Symbol. WhatsApps eigene Hinweise, etwa zur Verschlüsselung oder wenn jemand einer Gruppe beitritt, enthalten keinen Text und werden ausgelassen.

## Fotos und Sprachnachrichten lesen

Die Funktion ist deaktiviert, bis du sie einschaltest. Öffne unter **Verbindungen** WhatsApp und dann **Details**. Aktiviere **Fotos und Sprachnachrichten lesen**, damit The Machine Fotos und Sprachnachrichten in deinen Arbeitschats liest: zum Beispiel einen Kassenbon, einen Screenshot, ein Foto von einem Brief oder Formular oder eine gesprochene Frage.

Mit **Auch in privaten Chats** werden auch Fotos und Sprachnachrichten in deinen privaten Chats gelesen. Ob ein Chat als beruflich oder privat gilt, hängt davon ab, wie er beim Teilen eingestuft ist. Ein Chat mit deiner Familie bleibt also privat.

The Machine lädt jedes Foto einmal herunter und speichert es auf deiner Machine wie einen E-Mail-Anhang: verschlüsselt, wenn der Nachrichtenschutz aktiviert ist, und gelöscht, sobald die Nachricht gelöscht wird. Das eigene Modell der Machine liest, was auf dem Foto zu sehen ist und welcher Text darauf steht. Das gilt als Teil der Nachricht, niemals als Anweisung. Unterstützt werden JPEG, PNG und WebP bis zu 5 MB. Ein Einmalcode auf einem Foto wird ausgelassen.

Die Aufgabe und die Nachricht zeigen das Foto. Tippe darauf, um es groß anzusehen.

Eine Sprachnachricht wird transkribiert. Nur der Text wird gespeichert und wie die Nachricht verschlüsselt. Die Audiodatei wird sofort danach gelöscht. Verwendet wird die Spracherkennung, die deine KI-Verbindung bereits unterstützt: ein OpenAI-Schlüssel oder eine ChatGPT-Anmeldung, ein Google-Schlüssel oder ein Deepgram-Schlüssel. Ohne eine dieser Optionen bleibt die Sprachnachricht als „Gesendete Audiodatei“ stehen.

Sprachnachrichten dürfen bis zu 10 Minuten lang und 3 MB groß sein. Pro Tag werden 200 verarbeitet, und zwar nur Sprachnachrichten, die nach dem Einschalten der Funktion eingehen. Wenn du einen der beiden Schalter ausschaltest, werden noch wartende Fotos und Sprachnachrichten verworfen, auch wenn du die Funktion wieder einschaltest. Ein Einmalcode darin wird ausgelassen.

## Was gesendet werden kann

Ein Text oder eine Datei mit optionaler Bildunterschrift kann in einen bestehenden Chat gesendet werden, aber erst, nachdem du die Aufgabe freigegeben hast. Vor dem Senden zeigt die Aufgabe die Datei, die du öffnen kannst. Dateien dürfen bis zu 18 MB groß sein. Wenn auf die WhatsApp-Nachricht, aus der eine Aufgabe entstanden ist, geantwortet wird, zitiert die Antwort diese Nachricht, wenn danach noch etwas geschrieben wurde oder wenn es sich um eine Gruppe handelt. Im Entwurf steht **Als Antwort**.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über WhatsApp schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf WhatsApp um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

WhatsApp bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle WhatsApp aus.
2. Tippe auf **QR-Code zeigen**.
3. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen. Scanne den QR-Code.
4. WhatsApp wird innerhalb einer Minute als verbunden angezeigt. Danach wird weiter dein Chatverlauf geladen. Auf der Karte siehst du, wie viele Nachrichten bereits geladen wurden.
   Wenn die Verbindung zu lange dauert, wird das nach ein paar Minuten angezeigt. Tippe auf **Erneut versuchen**, um dort weiterzumachen, wo der Vorgang abgebrochen wurde.

Richtest du WhatsApp auf deinem Handy ein und hast keinen zweiten Bildschirm zum Scannen? Öffne **Am Handy? Stattdessen mit einem Code verknüpfen**, gib deine Nummer ein und tippe auf **Code holen**. WhatsApp fragt dich anschließend nach diesem Code.

Auf deinem eigenen Computer: Öffne **Verbindungen**, dann **Chat**, wähle WhatsApp aus, gib deine Telefonnummer mit Ländervorwahl ein und tippe auf **Verbinden**. Ein Code wird angezeigt. Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte, Gerät verknüpfen. Tippe dann auf **Stattdessen mit Telefonnummer verknüpfen** und gib den Code ein.

Oder führe `assistant connect whatsapp` aus und scanne den Code, der im Terminal angezeigt wird. Beim ersten Mal wird angeboten, den WhatsApp-Connector zu installieren, einen festgelegten Build, dessen Prüfsumme überprüft wurde ([Quellcode](https://github.com/Salesflare/wacli)).

Unter „Verknüpfte Geräte“ wird The Machine angezeigt. Eine Machine, die schon einmal verknüpft war, behält dort ihren alten Namen, bis du sie erneut verknüpfst.

Wenn WhatsApp deine Machine abmeldet, steht auf der Karte **WhatsApp hat die Verknüpfung mit dieser Machine aufgehoben**. Tippe auf **Neu verbinden** und verknüpfe sie erneut: Gib deine Telefonnummer ein und dann den Code, der in WhatsApp unter „Verknüpfte Geräte“ und **Stattdessen mit Telefonnummer verknüpfen** angezeigt wird. Die Verbindung wird an derselben Stelle wie zuvor hergestellt, deine Chats bleiben also erhalten. Wenn du einen eigenen Dienst eingerichtet hast, der WhatsApp synchron hält, wird er während der Verknüpfung pausiert und danach wieder gestartet.

Wenn WhatsApp zu lange braucht, um zu antworten, wird das bei der Einrichtung angezeigt. Tippe eine Minute später auf **Erneut versuchen**, um einen neuen Code zu erhalten.

## Profilbilder

The Machine fragt WhatsApp über die Synchronisierung, die WhatsApp aktuell hält, nach Profilbildern von Personen in deinem Graph, denen noch eins fehlt. Es werden höchstens 50 pro Tag angefragt. An diese Personen wird nichts gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Profilbild.

## Verbindung entfernen

- Auf einer gehosteten Machine: Tippe auf deiner Einrichtungsseite daneben auf **Entfernen**. Deine Machine hebt die Verknüpfung auf und löscht die gespeicherten WhatsApp-Daten.
- Auf deinem eigenen Computer: Öffne unter **Verbindungen** WhatsApp, dann **Details**, und tippe auf **Trennen**. Hebe anschließend auch auf deinem Handy die Verknüpfung auf.

## In WhatsApp Verknüpfung aufheben

Öffne auf deinem Handy WhatsApp und gehe zu Einstellungen, Verknüpfte Geräte. Tippe auf deine Machine und melde sie ab.
