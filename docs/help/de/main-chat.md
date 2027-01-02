---
title: Chat
area: cards
summary: Ein fortlaufender Chat mit The Machine, in dem du alles fragen oder Aufgaben übergeben kannst, für alle deine Aufgaben.
covers: main-chat
code: dashboard/main-chat.js, dashboard/main-chat-rows.js, machine/app/ask_connect.py, machine/app/answer_shown.py, machine/app/main_chat.py, machine/app/answer_parts.py, machine/app/chat_reactions.py, machine/app/main_chat_voice.py, machine/app/owner_turn.py, machine/store/main_chat.py
order: 4
translated: e45df4197fc0f9f5
---
## Öffnen

Wähle im Menü **Chat** aus. Der Chat öffnet sich dort, wo du zuletzt aufgehört hast, auf deinem Handy und Computer. Wenn du nur über eine Aufgabe sprechen möchtest, nutze [ihren eigenen Chat](card-chat.md).

## Was du fragen kannst

Tippe deine Frage ein oder tippe auf das Mikrofon und sprich. Du kannst Fotos und Dateien hinzufügen: siehe [Dateien hinzufügen](card-chat.md#add-files). Ein Foto, das du während eines Sprachchats sendest, wird schriftlich beantwortet, und der Sprachchat geht weiter.

- Auf „Was soll ich als Nächstes tun?“ oder „Wer wartet noch auf mich?“ bekommst du eine Antwort auf Grundlage deiner Aufgaben, Nachrichten und deines Kalenders.
- „Wann ist die Heizungswartung?“ findet auch Aufgaben, CRM-Deals, Kommentare zu Dokumenten und Termine in deinem Kalender. „Was hat Kim mir in Teams geschrieben?“ sucht in Teams. Bei iMessage funktioniert es genauso.
- „Bis Freitag zurückstellen“ oder „Die zweite als Erledigt markieren“ wird sofort umgesetzt. Darunter erscheint **Rückgängig**.
- Aus „Schreib Sam, dass Freitag passt“ wird eine Aufgabe, und The Machine beginnt damit. Das Ergebnis erscheint im Chat.

Während The Machine an einer Antwort arbeitet, siehst du, was sie gerade tut, zum Beispiel „Aufgaben werden geprüft“ oder „14 Nachrichten werden gelesen“, und wie lange sie schon daran arbeitet.

Sende nur ein Emoji, zum Beispiel ❤️, 😂 oder 🎉, und der Roboter schickt dir einen Sticker zurück. Wenn er auf eine Antwort wartet oder ein Entwurf bereit ist, gilt dein Emoji als Antwort, als hättest du es in Worten geschrieben. Du kannst auch fragen: „Schick mir einen Sticker“, „noch einen“ oder „einen für eine Party“.

The Machine erinnert sich daran, was du zuvor gesagt hast, damit du einfach weitermachen kannst. Wenn zwei Aufgaben infrage kommen, fragt The Machine, welche du meinst.

## Eine Antwort ändern

Während der Testphase ist das für einige Personen verfügbar. Frag „Wann kann ich mich nächste Woche mit Sam treffen?“, „Was sollte ich heute zuerst erledigen?“ oder „Vergleiche diese drei Angebote“. Die Antwort enthält dann eine kurze Liste mit Zeilen.

- Sag oder schreib, was geändert werden soll: „entferne die zweite Zeile“, „nur vormittags“, „setz die letzte Zeile an den Anfang“ oder „setz sie zurück“. Oder tippe über den Zeilen auf **Bearbeiten** und nutze den Pfeil und **×**.
- Jede Zeile behält ihre Nummer, auch wenn andere wegfallen.
- Tippe auf **Auswählen** oder sag „nimm die erste“. The Machine legt dafür eine Aufgabe an. Nichts wird gebucht, verschickt oder bestellt, bis du dort zustimmst. Bei einem Meeting sagt sie dir, ob die andere Person eine Einladung per E-Mail erhält, oder fragt, ob sie ihr schreiben soll.
- Mit **Rückgängig** machst du die letzte Änderung rückgängig. Auch eine Auswahl kannst du so rückgängig machen, solange mit der dazugehörigen Aufgabe noch nichts passiert ist.

Frag „Wie haben sich unsere Hostingkosten dieses Jahr entwickelt?“ und du bekommst ein Diagramm. Ändere den Zeitraum über dem Diagramm oder mit „die letzten sechs Monate“. Tippe auf einen Balken, um den genauen Betrag zu sehen. Mit „Zeig sie als Diagramm“, „mach daraus eine Tabelle“ und „in Euro“ knüpfst du an das gerade Gesagte an. Frag „Wo hat Sam das gesagt?“, um die Nachricht mit markierten Wörtern zu sehen, oder „Was hat sich im Mietvertrag geändert?“, um zu sehen, was entfernt wurde und was neu ist.

Freie Zeiten stammen aus deinem eigenen Kalender und richten sich nach deiner Zeitzone. Dabei sieht The Machine nicht, wann die andere Person Zeit hat. In Telegram und Slack werden dir die Zeilen als Text angezeigt, und du kannst sie mit Worten ändern.

## Quellen für Antworten verbinden

Während der Testphase ist das für einige Personen verfügbar. Frag „Wann treffe ich Pieter das nächste Mal?“ ohne verbundenen Kalender. Die Antwort besteht dann aus einem Satz mit einer Schaltfläche, zum Beispiel **Google Kalender verbinden**. Sobald der Kalender verbunden ist, wird deine Frage automatisch beantwortet. Du musst nicht noch einmal fragen.

- Dasselbe gilt, wenn du bei einer Quelle abgemeldet bist (**Erneut anmelden**) oder sie ausgeschaltet ist (**Einschalten**).
- Für eine App, die The Machine noch nicht kennt, kann eine gehostete Machine anbieten, die Verbindung einzurichten.
- Der erste Abruf kann ein paar Minuten dauern. The Machine weist dich darauf hin und antwortet mit den Informationen, die ihr bereits vorliegen.
- Tippe auf **Nicht jetzt**, dann wird dir diese Möglichkeit einen Monat lang nicht mehr angeboten. Unter der Antwort bleibt ein kleiner Link.
- Eine Aufgabe oder Routine, für die eine Quelle fehlt, zeigt dieselbe Schaltfläche und wird danach automatisch fortgesetzt.
- In Telegram und Slack erhältst du einen Link zur App. Die Antwort kommt dort zurück, wo du gefragt hast.

Durch das Verbinden kann The Machine die Quelle nur lesen oder nutzen. Alles, was nach außen geht, wartet weiterhin auf dein Okay.

## Mit einem Emoji reagieren

Während der Testphase ist das für einige Personen verfügbar. Klicke auf eine Nachricht von The Machine oder tippe sie auf deinem Handy an und wähle ein Emoji. Um die Reaktion zurückzunehmen, tippe auf das Emoji unter der Nachricht und dann auf **Reaktion entfernen**. Wenn die Nachricht eine Frage an dich enthält, gilt deine Reaktion einmal als Antwort. Wenn du sie später änderst, wird dadurch nichts rückgängig gemacht. Es wird dadurch nie etwas gesendet.

The Machine reagiert auch auf deine Nachrichten, manchmal statt zu antworten, zum Beispiel mit einem Herz, wenn du dich bedankst. Während du sprichst, reagiert sie nicht.

## Sprechen

Tippe auf die Welle im Eingabefeld und erlaube den Zugriff aufs Mikrofon, falls du dazu aufgefordert wirst. Wenn neben dem Eingabefeld das Mikrofonsymbol und **×** angezeigt werden, sprich wie bei einem Anruf. Sprich einfach dazwischen, um sie zu unterbrechen. Was ihr beide sagt, erscheint im Chat. Unter [Live sprechen](talk-live.md) erfährst du, was alles möglich ist.

- Sie knüpft an deinen bisherigen Text an, und du kannst weitertippen: Deine Machine antwortet per Sprache.
- Die Aufgabe, an der sie gerade arbeitet, erscheint mit ihrem Entwurf im Chat. Um den Entwurf per Sprache zu senden, hör ihn dir an und sag laut Ja.
- Auf deiner Uhr oder mit [Überall in Apps sprechen](mobile-app.md#talk-from-any-app-android) auf Android ist es derselbe Chat.
- Was du zuvor in **Sprechen** gesagt hast, steht ganz oben.
- Du kannst währenddessen andere Seiten öffnen: Unten bleibt eine kleine Leiste eingeblendet, und über **Chat** kommst du zurück. Mit **×** beendest du das Sprechen, nicht den Chat.

Auf deinem eigenen Computer kannst du zum Sprechen dein ChatGPT-Abo nutzen: siehe [Mit deinem ChatGPT-Abo sprechen](talk-live.md#talk-on-your-chatgpt-plan).

Keine Welle? Deine Machine kann noch nicht sprechen. Tippen und Mikrofon funktionieren genauso, auch wenn die Minuten für **Sprechen** in diesem Monat aufgebraucht sind.

## Auch in Telegram und Slack

Wenn du The Machine in [Telegram](telegram.md) nutzt oder ihr direkt in [Slack](slack.md#the-machine-in-slack) schreibst, ist es derselbe Chat. Frag an einem Ort und mach am anderen weiter. In der App siehst du alles. Eine kleine Markierung zeigt, was du an einem anderen Ort geschrieben hast. Telegram und Slack zeigen nur, was du dort gesagt hast. Antworten erscheinen dort, wo du gefragt hast. Was du in einem Slack-Kanal fragst, wird nicht in diesen Chat übernommen.

Die Slack-Admins deines Unternehmens können möglicherweise Direktnachrichten exportieren.

## Entwürfe

Eine Aufgabe, die im Chat aufkommt, erscheint als Karte mit ihrem Entwurf und einer eigenen Schaltfläche. Lies den Entwurf und drücke dann auf die Schaltfläche oder antworte „Sende es“. Eine Bestätigung zählt nur für einen Entwurf, der schon auf deinem Bildschirm zu sehen war, bevor du sie geschrieben hast. Wenn sich der Entwurf inzwischen geändert hat, zeigt The Machine zuerst den neuen.

Im Chat der Aufgabe erscheint eine kurze Zeile, zum Beispiel „Auf deine Bitte im Chat gekürzt“. Was du besprochen hast, bleibt hier: Tippe in der Aufgabe auf **Im Chat darüber gesprochen**, um es zu sehen.

## Was gespeichert wird

Dein Chat bleibt gespeichert, bis du ihn löschst. Er wird verschlüsselt auf deiner Machine gespeichert und ist Teil eines [Exports](knowledge-export.md).

- Tippe oder klicke auf eine Nachricht und dann auf **Kopieren**.
- Tippe oder klicke auf eine Nachricht und dann auf **Löschen**. Das gilt auch für das, was du laut gesagt hast.
- Um alles zu löschen, tippe oben im Chat auf **Diesen Chat löschen**. Was sich an deinen Aufgaben geändert hat, bleibt erhalten. Auch die Nachrichten in Telegram und Slack selbst bleiben bestehen.
