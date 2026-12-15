---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## Was der Posteingang anzeigt

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung dafür erst später geplant ist. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Es wird nicht angezeigt, wenn der Aufgabentitel bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Außerdem gibt es einen Link zum Versprechen. Aufgaben unter **Sieht erledigt aus** werden auch nach ihrem Abschluss nicht unter der Unterhaltung angezeigt.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung siehst du den Namen der anderen Person. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin mit diesem Label zur Aufgabe. Bei anderen Quellen werden abgeschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder einen nächsten Schritt schuldet.
- Danach folgen **Zurückgestellt**, **Erledigt** und **Alle** in derselben Leiste. Auf einem schmalen Bildschirm wischst du die Leiste seitwärts, um sie zu erreichen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung wieder erscheint. Die, die am frühesten zurückkommt, steht oben.

Bei **Aufgabe** und **Wartend** zählt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit dem Kanalauswahlmenü kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Auf dem Handy wischst du eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne eine Zeit auszuwählen, erscheint die Zeile wieder. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wisch nach links zurück.

Am Computer bewegst du den Mauszeiger über eine Zeile oder wählst sie aus und dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen oben neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** machst du eine der Aktionen rückgängig. Bei einer erledigten Unterhaltung kannst du auch **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die verknüpften offenen [Aufgaben](cards.md). Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine verknüpfte Aufgabe mehr offen ist.

Wenn du eine Aufgabe zurückstellst, wird nur die Aufgabe zurückgestellt, egal, wo du das tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo ihre Nachrichten sie einordnen. Darunter erscheint eine Zeile wie „Aufgabe zurückgestellt bis Mo., 09:00“. Zurückgestellte Aufgaben zählen erst wieder zu **Aufgabe** oder **Wartend**, wenn sie zurückkommen.

Wenn die Zurückstellung einer Unterhaltung endet, erscheint sie wieder nahe oben im Posteingang. Sie wird nach dem Zeitpunkt eingeordnet, zu dem sie zurückkam, und zeigt diesen Zeitpunkt an. Bis du sie öffnest, ist sie als neu hervorgehoben. Außerdem wird angezeigt, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in einer zurückgestellten Unterhaltung schreibt, kommt sie sofort zurück: nach oben, eingeordnet nach dem Zeitpunkt der Nachricht und als neu markiert, bis du sie öffnest. Zugehörige zurückgestellte Aufgaben bleiben bis zu ihrem Zeitpunkt zurückgestellt. Deine eigenen Nachrichten und Reaktionen sowie automatische Mitteilungen holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung wird zwischen den Nachrichten angezeigt, was du damit gemacht hast und wann: „Unterhaltung zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die zugehörigen Aufgaben, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo., 09:00“). Wenn deine Aufgaben-App eine Änderung erneut übermittelt, wird sie nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, solange keine neue Nachricht erneut eine Aktion von dir erfordert.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread dort durch **Als erledigt markieren** archiviert. **Zurückstellen** entfernt ihn aus dem Gmail-Posteingang, bis er wieder erscheint. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy gehst du mit dem Zurück-Pfeil zur Liste. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle in ihrem Menü **⋮** **Im Posteingang öffnen**, sofern diese Option verfügbar ist.

Chatblasen und E-Mails lassen zwischen Absätzen Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es dauern, bis dieser Abstand angezeigt wird: The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In E-Mails kannst du auf die drei Punkte unter einer Antwort klicken, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, wird deine Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. In einer Direktnachricht auf Slack wird sie an die Nachricht selbst gesendet, nicht an einen Thread. Falls Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Sobald der Dienst den Versand bestätigt, wird der Zeitpunkt der Antwort angezeigt. Manche Dienste senden aufeinanderfolgende Nachrichten mit Abstand oder bitten dich zu warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort anzuhalten. Die Antwort wird aus dem Thread entfernt und ihr Text kommt zurück in das leere Nachrichtenfeld. Wenn du bereits einen anderen Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** steht, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Bedienelemente bleibt. Am Computer kannst du den Mauszeiger über einen Titel oder Namen bewegen, um ihn vollständig zu sehen.

Ein ausgeblendeter Rand einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Füge in E-Mail- und WhatsApp-Antworten eine Datei über die Büroklammer hinzu, füge mit Strg+V (Cmd+V auf dem Mac) einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. In der Handy-App kannst du auf die Kamera tippen, um ein Foto aufzunehmen. Überprüfe die Vorschau der Anhänge, bevor du sie sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, nutze das × oben rechts. Mit der Tastatur wechselst du mit der Tabulatortaste zur Schaltfläche zum Entfernen und drückst die Eingabetaste.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es sich als Datei in der Zwischenablage befindet. Ein Bildlink allein fügt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen „gesendet“, zwei graue Häkchen „zugestellt“ und zwei hervorgehobene Häkchen „gelesen“. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

Bei [Signal](signal-chats.md) sind die Häkchen eingekreist und beim Lesen ausgefüllt. [Telegram](telegram-chats.md) zeigt ein Häkchen für „gesendet“ und zwei für „gelesen“. Bei [LinkedIn](linkedin.md) steht **Gelesen** unter der letzten Nachricht, die LinkedIn als gelesen meldet. In der Vorschau des Posteingangs wird dasselbe Zeichen angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder wechsle mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke die Eingabetaste. Wähle ein Emoji oder öffne **Mehr Reaktionen**. Drücke die Escape-Taste, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, informiert dich eine kurze Zeile darüber, wer reagiert hat. Wenn möglich, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie alle zugehörigen Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei E-Mails aus Salesflare zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** werden die anderen Beteiligten aufgeführt, einschließlich deiner Teammitglieder. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung die Namen, sofern sie bekannt sind, andernfalls die E-Mail-Adressen. Unter **Infos zur Unterhaltung** wird die E-Mail-Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten anzusehen. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
