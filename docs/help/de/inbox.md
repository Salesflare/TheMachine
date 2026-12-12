---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats, antworte darauf und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 41059f2b9651a951
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffne zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung erst später fällig ist. Eine Aufgabe unter **Wartet auf andere** ist entsprechend gekennzeichnet, ebenso ein offenes Versprechen. Aufgaben mit dem Status **Sieht erledigt aus** werden nicht unter der Unterhaltung angezeigt, auch dann nicht, wenn sie geschlossen werden.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt, der Betreff wird wie bei Gmail angezeigt. Bei internen Unterhaltungen siehst du den Namen der anderen Person. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt den entsprechenden Status. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, bei denen dir jemand noch eine Antwort oder einen nächsten Schritt schuldet.
- Öffne **…**, um **Zurückgestellt**, **Erledigt** und **Alle** aufzurufen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkehrt. Die Unterhaltung, die als Nächstes zurückkehrt, steht oben.

Die Ansichten **Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne eine Zeit auszuwählen, kommt die Zeile zurück. Wische bei einer zurückgestellten oder erledigten Unterhaltung nach links, um sie wiederherzustellen.

Bewege am Computer den Mauszeiger über eine Zeile oder fokussiere sie und wähle **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** kannst du eine der beiden Aktionen rückgängig machen. Bei einer erledigten Unterhaltung kannst du auch **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). Wird eine Aufgabe **Zurückstellen**, wird auch die zugehörige Unterhaltung zurückgestellt. Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist. Wenn du die Aufgabe wieder öffnest oder ihre Zurückstellung aufhebst, wird auch die Unterhaltung wieder geöffnet.

Wenn die Zurückstellung endet, erscheinen die Unterhaltung und die zurückgestellte Aufgabe wieder oben in ihren Listen. Bei einer neuen eingehenden Nachricht werden die Unterhaltung und alle verknüpften zurückgestellten Aufgaben sofort wieder angezeigt, ohne dass eine Überprüfung abgewartet wird. Eine erledigte Aufgabe bleibt erledigt, es sei denn, die neue Nachricht erfordert wieder eine Aktion von dir.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort mit **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er zurückkehrt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem großen Bildschirm bleibt die Liste links geöffnet. Auf dem Handy kommst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle in ihrem Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Chatnachrichten und E-Mails lassen zwischen Absätzen etwas Platz. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es eine Weile dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den zitierten Verlauf zu lesen, wenn er eingeklappt ist.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet. Falls du nicht antworten kannst, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst. Die nächste Synchronisierung des Posteingangs wird nicht abgewartet. Sobald der Dienst den Versand bestätigt, wird die Uhrzeit der Antwort angezeigt. Manche Dienste senden Nachrichten mit zeitlichem Abstand oder bitten dich zu warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort abzubrechen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat im Posteingang oder über eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Bewege am Computer den Mauszeiger darüber, um den vollständigen Text zu sehen.

Ein verblasster Rand in einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen, füge mit Strg+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Überprüfe die Vorschau der Anhänge, bevor du sie sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung angezeigt wird. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur kannst du mit der Tabulatortaste zur Schaltfläche zum Entfernen wechseln und die Eingabetaste drücken.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die bei gelesenen Nachrichten ausgefüllt sind. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** angezeigt. In der Vorschau des Posteingangs wird dasselbe Symbol angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder navigiere mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke die Eingabetaste. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke die Esc-Taste, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, erfährst du in einer kurzen Zeile, wer reagiert hat. Wenn verfügbar, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt die Ansicht rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare werden in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** dieselben Kunden angezeigt wie im Posteingang. Unter **Personen** stehen die anderen Beteiligten, einschließlich Teammitgliedern. Du selbst und die Person, die bereits oben angezeigt wird, sind davon ausgenommen. Sieh im Empfängerfeld der Antwort nach, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung deren Namen, sofern bekannt, andernfalls die E-Mail-Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Geh zurück, um an der Stelle weiterzulesen.
