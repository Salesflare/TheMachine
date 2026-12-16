---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats, antworte darauf und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: abe194e7b469125f
---
## Was der Posteingang zeigt

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung dafür erst später geplant ist. Eine Aufgabe unter **Wartet auf andere** hat eine eigene Kennzeichnung. Sie wird weggelassen, wenn der Titel der Aufgabe bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Außerdem gibt es einen Link zum Versprechen. Aufgaben unter **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch nachdem sie geschlossen wurden.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung wird der Name der anderen Person angezeigt. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt die entsprechende Kennzeichnung. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du eine Ansicht ausgewählt hast, zeigt die Schaltfläche ihren Namen. Auf schmalen Bildschirmen kann auch **Wartend** dort erscheinen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkommt. Die früheste steht oben.

Bei **Aufgabe** und **Wartend** zählt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne eine Zeit auszuwählen, kommt die Zeile zurück. Wischst du bei einer zurückgestellten oder erledigten Unterhaltung nach links, kommt sie zurück.

Bewege am Computer den Mauszeiger über eine Zeile oder fokussiere sie und wähle **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** kannst du eine der beiden Aktionen rückgängig machen. Bei einer erledigten Unterhaltung kannst du auch **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die verknüpften offenen [Aufgaben](cards.md). Wird die letzte verknüpfte Aufgabe erledigt, wird auch eine E-Mail-Unterhaltung als erledigt markiert. Ein Chat, etwa über WhatsApp, Signal, Telegram oder Slack, bleibt im Posteingang, bis du den Chat selbst als erledigt markierst.

Wenn du eine Aufgabe zurückstellst, wird nur diese Aufgabe zurückgestellt, egal, wo du es tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo ihre Nachrichten sie einordnen. Darunter steht dann zum Beispiel „Aufgabe zurückgestellt bis Mo. 09:00 · Deck senden“. Zurückgestellte Aufgaben zählen erst wieder für **Aufgabe** oder **Wartend**, wenn sie zurück sind.

Wenn die Zurückstellung einer Unterhaltung endet, erscheint sie wieder nahe oben im Posteingang. Sie wird nach dem Zeitpunkt ihrer Rückkehr einsortiert und zeigt diesen Zeitpunkt an. Bis du sie öffnest, fällt sie als neu auf und zeigt, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in eine zurückgestellte Unterhaltung schreibt, kommt sie sofort zurück: nach oben, einsortiert nach dem Zeitpunkt der Nachricht und als neu markiert, bis du sie öffnest. Zugehörige zurückgestellte Aufgaben bleiben bis zu ihrem jeweiligen Zeitpunkt zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Benachrichtigungen holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung siehst du zwischen den Nachrichten, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi. 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben der Unterhaltung, unabhängig davon, wo du die Auswahl getroffen hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo. 09:00“). Wenn deine Aufgaben-App eine Änderung erneut meldet, wird sie nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, es sei denn, eine neue Nachricht bedeutet, dass du dich wieder darum kümmern musst.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, archiviert **Als erledigt markieren** den E-Mail-Verlauf in Gmail. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er zurückkommt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem großen Bildschirm bleibt die Liste links sichtbar. Auf dem Handy kannst du mit dem Zurück-Pfeil zur Liste zurückkehren. Wenn du eine Unterhaltung von einer anderen Stelle geöffnet hast, wähle in ihrem Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Wenn eine Nachricht von LinkedIn, X oder Teams zuerst über [Android-Benachrichtigungen](android.md) eingegangen ist, kann unten in der Unterhaltung eine gekennzeichnete Vorschau erscheinen. Deine Machine zeigt sie nur an, wenn sie den zugehörigen Chat erkennen kann. Sobald die Verbindung auf dem neuesten Stand ist, wird die Vorschau durch die vollständige Nachricht ersetzt.

Zwischen Absätzen in Chatblasen und E-Mails ist Abstand. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es eine Weile dauern, bis dieser Abstand angezeigt wird: The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei einer E-Mail **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. Bei einer Direktnachricht in Slack wird sie an die Nachricht selbst gesendet, nicht in einen Thread. Wenn Antworten nicht möglich sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Sobald der Dienst das Senden bestätigt, wird der Zeitpunkt der Antwort angezeigt. Bei manchen Diensten musst du zwischen aufeinanderfolgenden Nachrichten warten.

Wenn du die Unterhaltung über eine Aufgabe geöffnet hast, zählt eine gesendete Antwort für diese Aufgabe. Auch im Posteingang kann eine Antwort zählen, wenn eine eindeutig zugehörige, offene Aufgabe darauf wartet und mit der Nachricht oder dem E-Mail-Verlauf verknüpft ist. Über **Öffnen** in der Sende-Benachrichtigung gelangst du zu dieser Aufgabe, falls es eine gibt.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort zu stoppen. Die Antwort wird aus dem Verlauf entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen anderen Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine normale Nachricht gesendet, ohne eine frühere zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Bewege am Computer den Mauszeiger über den Titel oder Namen, um ihn vollständig zu sehen.

Ein verblasster Rand in einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in Antworten auf E-Mails und WhatsApp-Nachrichten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Strg+V (Cmd+V auf einem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Anhangvorschau, bevor du die Nachricht sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, verwende das × oben rechts. Mit einer Tastatur wechselst du mit der Tabulatortaste zur Entfernen-Schaltfläche und drückst die Eingabetaste.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur der Zeitpunkt angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) zeigt mit einem Häkchen an, dass eine Nachricht gesendet wurde, und mit zwei, dass sie gelesen wurde. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** angezeigt. In der Vorschau im Posteingang erscheint dieselbe Markierung, wenn die neueste Nachricht eine hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder gehe mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke die Eingabetaste. Wähle ein Emoji oder öffne **Mehr Reaktionen**. Drücke die Escape-Taste, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner Reaktionen noch einmal aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Sobald sie zugestellt wurde, lässt sie sich nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung hier keine Reaktionen.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Wenn verfügbar, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend großen Bildschirm bleibt die Ansicht rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie im Posteingang. Unter **Personen** werden die anderen Beteiligten aufgeführt, auch Teammitglieder. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile ihre Namen, sofern sie bekannt sind, andernfalls ihre E-Mail-Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
