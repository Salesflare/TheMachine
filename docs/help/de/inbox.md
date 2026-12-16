---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats, antworte darauf und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 8f0dfdabe12c4744
---
## Was im Posteingang angezeigt wird

Öffne „**Posteingang**“ in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Er bündelt Unterhaltungen aus deinen verbundenen E-Mail- und Chat-Konten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter „**Für dich**“, auch wenn die Benachrichtigung erst später ansteht. Eine Aufgabe unter „**Wartet auf andere**“ hat ein eigenes Label. Es wird weggelassen, wenn der Titel der Aufgabe bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat, und, falls vorhanden, das Datum. Außerdem gibt es einen Link zum Versprechen. Aufgaben mit dem Label „**Sieht erledigt aus**“ erscheinen nicht unter der Unterhaltung, auch wenn sie geschlossen werden.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung siehst du den Namen der anderen Person. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin mit diesem Label zu ihr. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- „**Posteingang**“ zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- „**Aufgabe**“ zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- „**Wartend**“ zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder den nächsten Schritt schuldet.
- „**Zurückgestellt**“, „**Erledigt**“ und „**Alle**“ findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du eine Ansicht auswählst, zeigt die Schaltfläche ihren Namen. Auf schmalen Bildschirmen kann auch „**Wartend**“ dort erscheinen. In der Liste „**Zurückgestellt**“ siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkehrt. Die früheste steht oben.

„**Aufgabe**“ und „**Wartend**“ richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit dem Kanalauswahlfeld kannst du jede Ansicht eingrenzen. „**Alle**“ umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell, und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen wird die Zeitauswahl geöffnet. Schließt du sie, ohne eine Zeit auszuwählen, kommt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung kannst du sie mit einem Wisch nach links wiederherstellen.

Am Computer bewegst du den Mauszeiger über eine Zeile oder wählst sie mit der Tastatur aus. Wähle dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Mit „**Rückgängig**“ machst du eine der beiden Aktionen rückgängig. Bei einer erledigten Unterhaltung kannst du auch „**Wieder öffnen**“ wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). Wenn du die letzte verknüpfte Aufgabe erledigst, wird eine E-Mail-Unterhaltung ebenfalls als erledigt markiert. Ein Chat, etwa auf WhatsApp, Signal, Telegram oder Slack, bleibt im Posteingang, bis du den Chat selbst als erledigt markierst.

Wenn du eine Aufgabe zurückstellst, wird nur diese Aufgabe zurückgestellt, egal wo du es tust: unter „Aufgaben“, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo sie aufgrund ihrer Nachrichten hingehört. Darunter erscheint eine Zeile wie „Aufgabe zurückgestellt bis Mo., 09:00 · Deck senden“. Eine zurückgestellte Aufgabe zählt erst wieder für „**Aufgabe**“ oder „**Wartend**“, wenn sie zurück ist.

Wenn die Zurückstellung einer Unterhaltung abläuft, erscheint sie wieder nahe oben im Posteingang. Sie wird nach dem Zeitpunkt ihrer Rückkehr einsortiert und zeigt diesen Zeitpunkt an. Bis du sie öffnest, ist sie als neu hervorgehoben. Eine Zeile zeigt, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in eine zurückgestellte Unterhaltung schreibt, erscheint sie sofort wieder oben, sortiert nach dem Zeitpunkt dieser Nachricht und als neu, bis du sie öffnest. Zurückgestellte Aufgaben bleiben bis zu ihrem Zeitpunkt zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Hinweise holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung siehst du zwischen den Nachrichten, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben der Unterhaltung, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo., 09:00“). Wenn deine Aufgaben-App eine Änderung erneut meldet, wird sie nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, außer eine neue Nachricht erfordert wieder eine Aktion von dir.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, archiviert **Als erledigt markieren** den Thread in Gmail. **Zurückstellen** entfernt ihn aus dem Gmail-Posteingang, bis er zurückkehrt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links geöffnet. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle im Menü **⋮** „**Im Posteingang öffnen**“, sofern diese Option verfügbar ist.

Wenn eine Nachricht aus LinkedIn, X oder Teams zuerst über [Android-Benachrichtigungen](android.md) eingegangen ist, kann unten in der Unterhaltung eine gekennzeichnete Vorschau erscheinen. Deine Machine zeigt sie nur an, wenn sie erkennen kann, zu welchem Chat sie gehört. Sobald die Verbindung aufgeholt hat, wird sie durch die vollständige Nachricht ersetzt.

Chatblasen und E-Mails lassen zwischen Absätzen einen Abstand. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne einen Abstand einzufügen. Bei älteren gespeicherten E-Mails kann es dauern, bis dieser Abstand angezeigt wird: The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails „**Antworten**“ oder „**Allen antworten**“. In einem Chat, in dem du antworten kannst, gib deine Nachricht in das Feld unten ein. Wenn du „**Senden**“ drückst, wird deine Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. Bei einer Direktnachricht in Slack wird sie an die Nachricht selbst gesendet, nicht an einen Thread. Wenn du nicht antworten kannst, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du „**Senden**“ drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Sobald der Dienst den Versand bestätigt, wird der Zeitpunkt deiner Antwort angezeigt. Manche Dienste senden aufeinanderfolgende Nachrichten zeitversetzt oder bitten dich zu warten.

Wähle neben „**Wartet auf Senden**“ die Option „**Abbrechen**“, um eine Antwort abzubrechen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle „**Bearbeiten**“, um den abgebrochenen Entwurf wieder zu öffnen. Sobald für die Antwort „**Wird gesendet…**“ angezeigt wird, ist es zu spät, sie hier abzubrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung etwas eingibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Am Computer kannst du mit dem Mauszeiger über einen Titel oder Namen fahren, um ihn vollständig zu sehen.

Eine ausgeblendete Kante in einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen, füge mit Strg+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Anhangsvorschau, bevor du die Nachricht sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, verwende das × oben rechts. Mit der Tastatur wechselst du mit Tab zur Schaltfläche zum Entfernen und drückst Enter.

Wenn du Text zusammen mit einem Bild einfügst, erscheint der Text in der Antwort. Ein Bild wird nur angehängt, wenn es sich als Datei in der Zwischenablage befindet. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde. Zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Infos findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) zeigt eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) zeigt ein Häkchen für gesendet und zwei für gelesen. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, „**Gelesen**“ angezeigt. In der Vorschau des Posteingangs erscheint dasselbe Zeichen, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder wechsle mit Tab zu „**Auf Nachricht reagieren**“ und drücke Enter. Wähle ein Emoji aus oder öffne „**Mehr Reaktionen**“. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das unterstützt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, informiert dich eine kurze Zeile darüber, wer reagiert hat, und zitiert, sofern verfügbar, einen Teil der Nachricht.

## Unterhaltungsinfos und Personen

Öffne „**Infos zur Unterhaltung**“ über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare werden in der Kopfzeile der Unterhaltung und unter „**Infos zur Unterhaltung**“ dieselben Kunden wie im Posteingang angezeigt. Unter „Personen“ werden die anderen Beteiligten aufgeführt, auch Teammitglieder. Du selbst und die Person, die bereits oben steht, werden nicht aufgeführt. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung deren Namen, sofern bekannt, und andernfalls ihre Adressen. Unter „**Infos zur Unterhaltung**“ wird die Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter „**Infos zur Unterhaltung**“ aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
