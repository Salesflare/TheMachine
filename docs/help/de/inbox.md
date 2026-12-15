---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats und antworte darauf. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e425b920e653a40e
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, neueste zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung dafür erst später geplant ist. Eine Aufgabe unter **Wartet auf andere** ist entsprechend gekennzeichnet. Die Kennzeichnung entfällt, wenn der Titel der Aufgabe bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat, und, falls vorhanden, das Datum. Außerdem führt ein Link zum Versprechen. Aufgaben unter **Sieht erledigt aus** werden nicht unter der Unterhaltung angezeigt, auch nicht, wenn sie geschlossen sind.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung wird der Name der anderen Person angezeigt. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt die entsprechende Kennzeichnung. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, neueste zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du eine Ansicht auswählst, zeigt die Schaltfläche deren Namen. Auf schmalen Bildschirmen kann auch **Wartend** dort erscheinen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkommt. Die Reihenfolge richtet sich nach dem frühesten Zeitpunkt.

Bei **Aufgabe** und **Wartend** zählt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit dem Kanalauswahlfeld kannst du jede Ansicht filtern. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell, und lass dann los. Bei einem kürzeren Wisch wird die Zeile wieder an ihre ursprüngliche Stelle gesetzt. Beim Zurückstellen wird die Zeitauswahl geöffnet. Schließt du sie, ohne eine Zeit auszuwählen, kehrt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung bringt ein Wisch nach links sie zurück.

Am Computer fährst du mit der Maus über eine Zeile oder wählst sie aus. Wähle dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** kannst du eine der beiden Aktionen rückgängig machen. Bei einer erledigten Unterhaltung kannst du **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die verknüpften offenen [Aufgaben](cards.md). Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist.

Wenn du eine Aufgabe zurückstellst, wird nur diese Aufgabe zurückgestellt, egal, wo du das tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo es ihre Nachrichten vorgeben. Darunter wird eine Zeile wie „Aufgabe zurückgestellt bis Mo., 09:00“ angezeigt. Zurückgestellte Aufgaben zählen erst wieder für **Aufgabe** oder **Wartend**, wenn sie zurück sind.

Wenn die Zurückstellung einer Unterhaltung endet, erscheint sie wieder weiter oben im Posteingang. Sie wird nach dem Zeitpunkt einsortiert, zu dem sie zurückgekommen ist, und dieser Zeitpunkt wird angezeigt. Bis du sie öffnest, ist sie als neu markiert. Eine Zeile zeigt, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in eine zurückgestellte Unterhaltung schreibt, kommt sie sofort zurück: ganz nach oben, nach dem Zeitpunkt der Nachricht einsortiert und als neu markiert, bis du sie öffnest. Zurückgestellte Aufgaben darin bleiben bis zum festgelegten Zeitpunkt zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Hinweise holen sie nicht zurück.

In einer geöffneten Unterhaltung wird zwischen den Nachrichten angezeigt, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben darin, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo., 09:00“). Eine Änderung, die deine Aufgaben-App erneut meldet, wird nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, es sei denn, eine neue Nachricht erfordert, dass du dich wieder darum kümmerst.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er zurückkommt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy kannst du mit dem Zurück-Pfeil zur Liste zurückkehren. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle im Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Chatblasen und E-Mails lassen zwischen Absätzen einen Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne einen Abstand hinzuzufügen. Bei älteren gespeicherten E-Mails kann es etwas dauern, bis diese Abstände angezeigt werden. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In einer E-Mail kannst du auf die drei Punkte unter einer Antwort klicken, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. Bei einer Direktnachricht in Slack wird die Antwort an die Nachricht selbst gesendet, nicht in einen Thread. Wenn Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Die Antwort zeigt ihre Uhrzeit an, sobald der Dienst den Versand bestätigt. Manche Dienste senden Nachrichten nur in bestimmten Abständen oder bitten dich zu warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort abzubrechen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine normale Nachricht ohne Zitat einer früheren Nachricht gesendet. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit die Steuerelemente Platz haben. Am Computer kannst du mit der Maus über den Titel oder Namen fahren, um ihn vollständig zu sehen.

Ein ausgeblendeter Rand einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch mit Strg+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Vorschau der Anhänge, bevor du sie sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur wechselst du mit der Tabulatortaste zur Schaltfläche zum Entfernen und drückst Enter.

Wenn du Text zusammen mit einem Bild einfügst, erscheint der Text in der Antwort. Ein Bild wird nur angehängt, wenn es sich als Datei in der Zwischenablage befindet. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** an. In der Vorschau des Posteingangs wird dasselbe Symbol angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Fahre mit der Maus über eine Nachricht, halte sie auf dem Handy gedrückt oder wähle mit der Tabulatortaste **Auf Nachricht reagieren** aus und drücke Enter. Wähle ein Emoji oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kann sie nicht mehr zurückgenommen werden. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Wenn verfügbar, wird auch ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und zu Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt die Ansicht rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** stehen die anderen Beteiligten, einschließlich Teammitglieder. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung die Namen, sofern bekannt, andernfalls die E-Mail-Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder beteiligten Person angezeigt.

Wähle in einer Nachricht oder unter **Infos zur Unterhaltung** den Namen oder das Foto einer Person aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
