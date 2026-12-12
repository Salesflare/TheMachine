---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats, antworte darauf und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 7c809a8d9f33cc34
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chat-Konten, beginnend mit den neuesten.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung erst später ansteht. Eine Aufgabe unter **Wartet auf andere** hat eine eigene Kennzeichnung, ebenso wie ein offenes Versprechen. Aufgaben unter **Sieht erledigt aus** werden in der Unterhaltung nicht angezeigt, auch nicht nach ihrem Abschluss.

E-Mails aus Salesflare werden unter dem Namen des Kunden angezeigt. Der Betreff erscheint wie bei Gmail. Bei einer internen Unterhaltung wird der Name der anderen Person angezeigt. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt ihre Kennzeichnung an. Andere Quellen zeigen abgeschlossene Aufgaben nicht an.

- **Posteingang** zeigt alle offenen Unterhaltungen, beginnend mit den neuesten.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder einen nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du in derselben Zeile. Auf einem schmalen Bildschirm wischst du die Zeile seitwärts, um diese Ansichten zu erreichen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann jede Unterhaltung zurückkommt. Die Liste ist nach dem frühesten Zeitpunkt sortiert.

**Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch kehrt die Zeile an ihre Position zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne eine Zeit auszuwählen, kehrt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wisch nach links zurück.

Bewege am Computer den Mauszeiger über eine Zeile oder wähle sie aus. Wähle dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile neben dem Menü **⋮**, falls es angezeigt wird. Mit **Rückgängig** machst du eine der beiden Aktionen rückgängig. Bei einer erledigten Unterhaltung kannst du **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). Wenn du eine Aufgabe **Zurückstellen** lässt, wird auch die zugehörige Unterhaltung zurückgestellt. Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kehrt die Unterhaltung zurück.

Wenn die Zurückstellung endet, erscheinen die Unterhaltung und ihre zurückgestellte Aufgabe wieder weiter oben in ihren Listen. Eine neue eingehende Nachricht holt die Unterhaltung und alle verknüpften zurückgestellten Aufgaben zurück, ohne auf eine Überprüfung zu warten. Eine abgeschlossene Aufgabe bleibt erledigt, es sei denn, du musst wegen der neuen Nachricht wieder aktiv werden.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er zurückkehrt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem großen Bildschirm bleibt die Liste links. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einem anderen Ort aus geöffnet hast, wähle in ihrem Menü **⋮** **Im Posteingang öffnen**, falls diese Option verfügbar ist.

Zwischen Absätzen in Chat-Nachrichten und E-Mails ist ein Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es eine Weile dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In einer E-Mail kannst du die drei Punkte unter einer Antwort auswählen, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei einer E-Mail **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du deine Nachricht in das Feld unten. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet. Wenn Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Sobald der Dienst den Versand bestätigt hat, wird der Zeitpunkt der Antwort angezeigt. Bei manchen Diensten müssen zwischen aufeinanderfolgenden Nachrichten Abstände liegen oder du musst warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand einer Antwort zu stoppen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald für die Antwort **Wird gesendet…** angezeigt wird, ist es zu spät, den Versand hier abzubrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat im Posteingang oder über eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit die Steuerelemente Platz haben. Bewege am Computer den Mauszeiger über den Titel oder Namen, um den vollständigen Text zu sehen.

Ein verblasster Rand an einer E-Mail-Tabelle weist darauf hin, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Ctrl+V (Cmd+V auf einem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Vorschau des Anhangs, bevor du ihn sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung angezeigt wird. Um einen Anhang zu entfernen, wähle das × rechts oben aus. Mit der Tastatur wechselst du mit der Tabulatortaste zur Schaltfläche zum Entfernen und drückst Enter.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es sich als Datei in der Zwischenablage befindet. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde. Zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die bei gelesenen Nachrichten ausgefüllt sind. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** an. In der Vorschau des Posteingangs wird dasselbe Zeichen angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder navigiere mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Falls verfügbar, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** werden die anderen Beteiligten aufgeführt, einschließlich Teammitgliedern. Du und die Person, die bereits oben angezeigt wird, sind davon ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung deren Namen an, sofern bekannt. Andernfalls werden die E-Mail-Adressen angezeigt. Unter **Infos zur Unterhaltung** siehst du die E-Mail-Adresse jeder beteiligten Person.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
