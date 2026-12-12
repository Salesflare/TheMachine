---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 99972ec6f64bcb36
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy musst du zuerst das Menü öffnen. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung erst später angezeigt wird. Aufgaben unter **Wartet auf andere** haben eine eigene Kennzeichnung, ebenso offene Versprechen. Aufgaben unter **Sieht erledigt aus** werden nicht unter der Unterhaltung angezeigt, auch wenn sie abgeschlossen sind.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei internen Unterhaltungen siehst du den Namen der anderen Person. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt die entsprechende Kennzeichnung. Andere Quellen zeigen keine abgeschlossenen Aufgaben an.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du in derselben Zeile. Auf einem schmalen Bildschirm kannst du die Zeile seitwärts wischen, um sie zu öffnen. In der Liste **Zurückgestellt** wird unter der Vorschau angezeigt, wann jede Unterhaltung zurückkehrt. Die, die am frühesten zurückkehrt, steht oben.

**Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Wenn du sie schließt, ohne etwas auszuwählen, wird die Zeile wieder angezeigt. Wische bei einer zurückgestellten oder erledigten Unterhaltung nach links, um sie wieder anzuzeigen.

Bewege am Computer den Mauszeiger über eine Zeile oder navigiere mit der Tastatur dorthin. Wähle dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** kannst du beide Aktionen rückgängig machen. Bei einer erledigten Unterhaltung kannst du **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die verknüpften offenen [Aufgaben](cards.md). Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist.

Wenn du eine Aufgabe **Zurückstellen** wählst, wird auch die zugehörige Unterhaltung zurückgestellt. Wenn alle offenen Aufgaben einer Unterhaltung auf **Später** stehen, wird die Unterhaltung unter **Zurückgestellt** angezeigt und nicht unter **Aufgabe** oder **Wartend**. Wenn du die Aufgabe wieder öffnest oder sie nicht mehr zurückgestellt ist, wird auch die Unterhaltung wieder angezeigt.

Nach Ablauf der Zurückstellung erscheinen die Unterhaltung und ihre zurückgestellte Aufgabe wieder oben in den Listen. Eine neue eingehende Nachricht zeigt die Unterhaltung und alle damit verknüpften zurückgestellten Aufgaben wieder an, ohne auf eine Prüfung zu warten. Eine erledigte Aufgabe bleibt erledigt, außer die neue Nachricht erfordert erneut deine Aufmerksamkeit.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er wieder angezeigt wird. Ohne diese Berechtigung wird die Änderung nur in The Machine vorgenommen.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem großen Bildschirm bleibt die Liste links geöffnet. Auf dem Handy kannst du mit dem Zurück-Pfeil zur Liste zurückkehren. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle im Menü **Im Posteingang öffnen** die Option **„Im Posteingang öffnen“**, sofern sie verfügbar ist.

In Chatnachrichten und E-Mails steht zwischen Absätzen ein Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es etwas dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den zitierten Verlauf zu lesen, wenn er eingeklappt ist.

Wähle in einer E-Mail **„Antworten“** oder **„Allen antworten“**. In einem Chat, in dem du antworten kannst, gib deine Nachricht in das Feld unten ein. Wenn du **„Senden“** drückst, wird die Antwort in derselben Unterhaltung gesendet. Falls Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Die Uhrzeit der Antwort wird angezeigt, sobald der Dienst den Versand bestätigt. Bei manchen Diensten müssen zwischen aufeinanderfolgenden Nachrichten Pausen liegen oder du musst warten.

Wähle neben **Wartet auf Senden** die Option **„Abbrechen“**, um eine Antwort nicht zu senden. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen anderen Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **„Bearbeiten“**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat im Posteingang oder über eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Bewege am Computer den Mauszeiger über den Titel oder Namen, um ihn vollständig zu sehen.

Ein verblasster Rand einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mails und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Ctrl+V (Cmd+V auf dem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Überprüfe die Vorschau des Anhangs, bevor du ihn sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung angezeigt wird. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur kannst du mit der Tabulatortaste zur Schaltfläche zum Entfernen navigieren und Enter drücken.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, und zwei graue Häkchen bedeuten, dass sie zugestellt wurde. Zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) zeigt ein Häkchen für gesendete und zwei Häkchen für gelesene Nachrichten. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** angezeigt. In der Vorschau des Posteingangs wird dasselbe Zeichen angezeigt, wenn es bei der neuesten Nachricht vorhanden ist.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder navigiere mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung lässt sie sich nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, informiert dich eine kurze Zeile darüber, wer reagiert hat. Wenn verfügbar, wird auch ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und zu Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Hier siehst du, wer an der Unterhaltung beteiligt ist, sowie alle zugehörigen Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare wird in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** derselbe Kunde wie im Posteingang angezeigt. Unter **Personen** werden die anderen Beteiligten aufgeführt, einschließlich Teammitgliedern. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung, sofern bekannt, deren Namen und andernfalls ihre Adressen an. Unter **Infos zur Unterhaltung** wird die Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten anzusehen. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
