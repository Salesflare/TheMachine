---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: f8c8450d70a47abd
---
## Was du im Posteingang siehst

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, sortiert nach neuester zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn ihre Benachrichtigung erst später ansteht. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Dieses wird weggelassen, wenn der Titel der Aufgabe bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Ein Link führt zum Versprechen. Aufgaben unter **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch nicht, wenn sie geschlossen werden.

E-Mails aus Salesflare erscheinen unter dem Namen des Kunden. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung siehst du den Namen der anderen Person. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt das entsprechende Label. Andere Quellen zeigen geschlossene Aufgaben nicht an.

- **Posteingang** zeigt alle offenen Unterhaltungen, neueste zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder einen nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du eine Option auswählst, zeigt die Schaltfläche ihren Namen. Auf schmalen Bildschirmen kann auch **Wartend** dort erscheinen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann jede Unterhaltung zurückkehrt. Die Unterhaltung, die als Nächstes zurückkehrt, steht oben.

Die Ansichten **Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit dem Kanalauswahlmenü kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne eine Zeit auszuwählen, kehrt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung kannst du sie mit einem Wisch nach links wieder öffnen.

Bewege am Computer den Mauszeiger über eine Zeile oder wähle sie aus und klicke auf **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen im Kopfbereich, neben dem Menü **⋮**, sofern es angezeigt wird. Nutze nach einer der beiden Aktionen **Rückgängig** oder wähle bei einer erledigten Unterhaltung **Wieder öffnen**.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist.

Wenn du eine Aufgabe zurückstellst, wird nur diese Aufgabe zurückgestellt, egal, wo du das tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo ihre Nachrichten sie einordnen. Darunter erscheint eine Zeile wie „Aufgabe zurückgestellt bis Mo., 09:00 · Präsentation senden“. Eine zurückgestellte Aufgabe zählt erst wieder für **Aufgabe** oder **Wartend**, wenn sie zurück ist.

Wenn die Zurückstellungszeit einer Unterhaltung abläuft, erscheint sie wieder weiter oben im Posteingang. Sie wird nach dem Zeitpunkt ihrer Rückkehr eingeordnet und zeigt diesen Zeitpunkt an. Bis du sie öffnest, ist sie als neu hervorgehoben. Darunter steht, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in eine zurückgestellte Unterhaltung schreibt, kehrt sie sofort zurück: Sie erscheint oben, wird nach dem Zeitpunkt dieser Nachricht eingeordnet und bleibt neu, bis du sie öffnest. Zurückgestellte Aufgaben bleiben bis zu ihrer festgelegten Zeit zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Hinweise holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung siehst du zwischen den Nachrichten, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben der Unterhaltung, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo., 09:00“). Eine Änderung, die deine Aufgaben-App erneut meldet, wird nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, es sei denn, eine neue Nachricht erfordert wieder eine Aktion von dir.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. **Zurückstellen** entfernt ihn aus dem Gmail-Posteingang, bis er zurückkehrt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle im Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Chatblasen und E-Mails lassen zwischen Absätzen Platz. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es eine Weile dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, gib deine Nachricht in das Feld unten ein. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. In einer Slack-Direktnachricht wird sie an die Nachricht selbst und nicht an einen Thread gesendet. Wenn Antworten nicht möglich sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Die Antwort zeigt ihre Uhrzeit an, sobald der Dienst sie bestätigt. Manche Dienste verzögern aufeinanderfolgende Nachrichten oder bitten dich zu warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort zu stoppen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits mit einem anderen Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** steht, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine normale Nachricht gesendet, ohne eine vorherige Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Bewege am Computer den Mauszeiger über einen Titel oder Namen, um ihn vollständig zu sehen.

Ein verblasster Rand in einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Ctrl+V (Cmd+V auf dem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Sieh dir die Vorschau des Anhangs an, bevor du ihn sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur wechselst du mit Tab zur Schaltfläche zum Entfernen und drückst Enter.

Wenn du Text mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen „gesendet“, zwei graue Häkchen „zugestellt“ und zwei hervorgehobene Häkchen „gelesen“. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die bei gelesenen Nachrichten ausgefüllt sind. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** an. In der Vorschau im Posteingang wird dasselbe Zeichen angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder gehe mit der Tab-Taste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Falls verfügbar, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über den Kopfbereich oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung teilnimmt, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare zeigen der Kopfbereich der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie im Posteingang. Unter **Personen** werden die anderen Teilnehmenden aufgeführt, einschließlich Teammitgliedern. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Teilnehmenden zeigt der Kopfbereich der Unterhaltung deren Namen, sofern bekannt, andernfalls ihre Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder teilnehmenden Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
