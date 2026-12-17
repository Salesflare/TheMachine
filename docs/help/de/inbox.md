---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ea473693a2d8c289
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung dafür erst später eingeht. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Dieses wird weggelassen, wenn der Aufgabentitel bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Außerdem gibt es einen Link zum Versprechen. Aufgaben unter **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch nicht, wenn sie abgeschlossen werden.

E-Mails von Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung siehst du den Namen der anderen Person. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt das entsprechende Label. Bei anderen Quellen werden abgeschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder einen nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du eine Option auswählst, zeigt die Schaltfläche ihren Namen. Auf schmalen Bildschirmen kann auch **Wartend** dort zu finden sein. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die einzelnen Unterhaltungen zurückkehren. Die, die am frühesten zurückkehren, stehen oben.

Bei **Aufgabe** und **Wartend** zählt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Suchen

Wähle die Lupe in der Kopfzeile des Posteingangs und gib einen Namen, Kanal oder Betreff ein. Es reicht, den Anfang jedes Worts einzugeben. Die Suche findet auch Wörter in Nachrichten und zeigt pro Unterhaltung die neueste passende Nachricht an. Öffne ein Ergebnis und geh dann zurück, um an der Stelle weiterzusuchen, an der du aufgehört hast.

Die Suche umfasst offene, zurückgestellte und erledigte Unterhaltungen. Die Filter für Kanal sowie Arbeit oder Privat bleiben aktiv. Wenn es Treffer außerhalb dieser Filter gibt, wähle **Überall suchen**, um die Filter zu entfernen.

## Als erledigt markieren oder zurückstellen

Auf dem Handy wischst du eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch kommt die Zeile wieder zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Wenn du sie schließt, ohne eine Zeit auszuwählen, erscheint die Zeile wieder. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wisch nach links zurück.

Am Computer zeigst du auf eine Zeile oder wählst sie mit der Tastatur aus und klickst auf **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Verwende nach einer der beiden Aktionen **Rückgängig** oder wähle bei einer erledigten Unterhaltung **Wieder öffnen**.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). Wird die letzte verknüpfte Aufgabe erledigt, wird auch eine E-Mail-Unterhaltung als erledigt markiert. Ein Chat, zum Beispiel auf WhatsApp, Signal, Telegram oder Slack, bleibt im Posteingang, bis du den Chat selbst als erledigt markierst.

Wenn du eine Aufgabe zurückstellst, wird nur diese Aufgabe zurückgestellt, egal, wo du das tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo sie aufgrund ihrer Nachrichten steht. Darunter wird zum Beispiel „Aufgabe zurückgestellt bis Mo., 09:00 · Deck senden“ angezeigt. Zurückgestellte Aufgaben zählen erst wieder für **Aufgabe** oder **Wartend**, wenn sie zurück sind.

Wenn die Zurückstellung einer Unterhaltung endet, erscheint sie wieder weiter oben im Posteingang. Sie wird nach dem Zeitpunkt ihrer Rückkehr einsortiert und zeigt diesen Zeitpunkt an. Bis du sie öffnest, ist sie als neu hervorgehoben und zeigt, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in einer zurückgestellten Unterhaltung schreibt, erscheint sie sofort wieder oben im Posteingang, sortiert nach dem Zeitpunkt dieser Nachricht und als neu markiert, bis du sie öffnest. Zurückgestellte Aufgaben bleiben bis zu ihrem Zeitpunkt zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Hinweise holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung siehst du zwischen den Nachrichten, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben der Unterhaltung, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo., 09:00“). Wenn deine Aufgaben-App eine Änderung erneut meldet, wird sie nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, es sei denn, eine neue Nachricht erfordert, dass du dich wieder darum kümmerst.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er wieder erscheint. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle im Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Wenn eine Nachricht von LinkedIn, X oder Teams zuerst über [Android-Benachrichtigungen](android.md) eingegangen ist, kann unten in der Unterhaltung eine entsprechend markierte Vorschau erscheinen. Deine Machine zeigt sie nur an, wenn sie erkennen kann, zu welchem Chat sie gehört. Sobald die Verbindung aufgeholt hat, wird die Vorschau durch die vollständige Nachricht ersetzt.

Chatblasen und E-Mails lassen zwischen Absätzen einen Abstand. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es etwas dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In einer E-Mail kannst du auf die drei Punkte unter einer Antwort klicken, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, gib deine Nachricht in das Feld unten ein. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. Bei einer Direktnachricht in Slack wird direkt auf die Nachricht geantwortet, nicht in einem Thread. Wenn Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Die Antwort wird gesendet, sobald du **Senden** drückst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Schließe die Unterhaltung und öffne sie erneut, um die Antwort und ihren Sendestatus zu sehen. Sobald der Dienst den Versand bestätigt, wird der Zeitpunkt der Antwort angezeigt. Bei manchen Diensten müssen zwischen aufeinanderfolgenden Nachrichten Pausen liegen oder du musst warten.

Wenn du die Unterhaltung über eine Aufgabe geöffnet hast, zählt eine gesendete Antwort für diese Aufgabe. Im Posteingang kann sie ebenfalls zählen, wenn der Unterhaltung genau eine eindeutige Aufgabe zugeordnet ist. Über **Öffnen** in der Sendebenachrichtigung gelangst du zu dieser Aufgabe, sofern eine vorhanden ist.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort zurückzuhalten. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald für die Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer Unterhaltung auf WhatsApp oder Signal schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe geöffnet hast.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Zeige am Computer auf einen Titel oder Namen, um ihn vollständig zu sehen.

Ein verblasster Rand an einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle in der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Strg+V (Cmd+V auf dem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Dateivorschau, bevor du sie sendest.

Lass die Dateien los, wenn **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur drückst du so oft die Tabulatortaste, bis die Schaltfläche zum Entfernen ausgewählt ist, und dann die Eingabetaste.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es sich als Datei in der Zwischenablage befindet. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde. Zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Siehe [WhatsApp](whatsapp.md#what-it-reads).

Bei [Signal](signal-chats.md) sind die Häkchen eingekreist und beim Lesen ausgefüllt. [Telegram](telegram-chats.md) zeigt ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut Dienst gelesen wurde, den Status **Gelesen** an. Die Vorschau im Posteingang zeigt dasselbe Zeichen, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Zeige auf eine Nachricht, halte sie auf dem Handy gedrückt oder wähle mit der Tabulatortaste **Auf Nachricht reagieren** aus und drücke die Eingabetaste. Wähle ein Emoji oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung lässt sie sich nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, informiert dich eine kurze Zeile darüber, wer reagiert hat, und zitiert, sofern möglich, einen Teil der Nachricht.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie alle zugehörigen Aufgaben, Fotos, Dateien und Links. Wenn der Bildschirm breit genug ist, bleiben die Infos rechts neben der Unterhaltung geöffnet.

Bei Salesflare-E-Mails zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** stehen die anderen Beteiligten, einschließlich Teammitgliedern. Du selbst und die Person ganz oben werden nicht aufgeführt. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung deren Namen, sofern bekannt, andernfalls ihre Adressen. Unter **Infos zur Unterhaltung** siehst du die Adresse jeder beteiligten Person.

Wähle in einer Nachricht oder unter **Infos zur Unterhaltung** den Namen oder das Foto einer Person aus, um ihr [Profil](people.md) oder ihre Kontaktdaten anzusehen. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
