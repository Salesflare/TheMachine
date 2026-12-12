---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: c96b46204ef92f37
---
## Was der Posteingang zeigt

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung dafür erst später geplant ist. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum sowie einen Link zum Versprechen. Aufgaben mit dem Label **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch wenn sie geschlossen sind.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei internen Unterhaltungen wird der Name der anderen Person angezeigt. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin mit diesem Label zu ihr. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** sind in derselben Zeile zu finden. Auf einem schmalen Bildschirm wischst du die Zeile seitwärts, um sie aufzurufen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkommt, die baldeste zuerst.

**Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Auf dem Handy wischst du eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wischen springt die Zeile zurück. Beim Zurückstellen wird die Zeitauswahl geöffnet. Schließt du sie, ohne eine Zeit auszuwählen, kommt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wischen nach links zurück.

Am Computer zeigst du mit der Maus auf eine Zeile oder wählst sie aus und klickst auf **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Nach beiden Aktionen kannst du **Rückgängig** wählen. Bei einer erledigten Unterhaltung kannst du **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). **Als erledigt markieren** schließt die Unterhaltung, sobald keine verknüpfte Aufgabe mehr offen ist.

Wenn du eine Aufgabe **Zurückstellst**, wird auch die zugehörige Unterhaltung zurückgestellt. Sind alle offenen Aufgaben einer Unterhaltung auf **Später** gesetzt, wird die Unterhaltung unter **Zurückgestellt** angezeigt, egal wo sie zurückgestellt wurde, nicht unter **Aufgabe** oder **Wartend**. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt auch die Unterhaltung zurück.

Wenn die Zurückstellung endet, kommen die Unterhaltung und ihre zurückgestellte Aufgabe wieder weit oben in ihren Listen dazu. Im Posteingang wird die Unterhaltung nach dem Zeitpunkt einsortiert, zu dem sie zurückkam, und dieser Zeitpunkt wird angezeigt. Bis du sie öffnest, ist sie als neu hervorgehoben und zeigt an, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

In einer geöffneten Unterhaltung wird zwischen den Nachrichten angezeigt, was du wann damit gemacht hast: „Zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die zugehörigen Aufgaben, egal wo du die Änderung vorgenommen hast: im Dashboard, in Telegram, über eine verbundene KI oder in deiner Aufgaben-App („In Todoist erledigt“). Eine Änderung, die deine Aufgaben-App erneut meldet, wird nur einmal angezeigt.

Eine neue eingehende Nachricht bringt die Unterhaltung und alle damit verknüpften zurückgestellten Aufgaben zurück, ohne auf eine Überprüfung zu warten. Eine erledigte Aufgabe bleibt erledigt, es sei denn, die neue Nachricht erfordert, dass du dich erneut darum kümmerst.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, archiviert **Als erledigt markieren** den Thread in Gmail. **Zurückstellen** entfernt ihn aus dem Gmail-Posteingang, bis er zurückkommt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links stehen. Auf dem Handy gehst du mit dem Zurück-Pfeil zur Liste. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle in ihrem Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Chatblasen und E-Mails lassen zwischen Absätzen einen Abstand. Ein einzelner Zeilenumbruch beginnt eine neue Zeile ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es etwas dauern, bis dieser Abstand angezeigt wird: The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In einer E-Mail kannst du die drei Punkte unter einer Antwort auswählen, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, gib deine Nachricht in das Feld unten ein. Wenn du **Senden** drückst, wird die Antwort an dieselbe Unterhaltung gesendet. Falls Antworten nicht möglich sind, erfährst du in der Unterhaltung, warum.

Antworten werden gesendet, sobald du **Senden** drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Die Sendezeit wird angezeigt, sobald der Dienst den Versand bestätigt. Bei einigen Diensten werden Nachrichten zeitversetzt gesendet oder du musst warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort abzubrechen. Die Antwort wird aus dem Thread entfernt und ihr Text kommt zurück ins leere Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald für die Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine normale Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt auch, wenn du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Zeige am Computer mit der Maus darauf, um sie vollständig zu sehen.

Ein ausgeblendeter Rand einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch einen Screenshot mit Ctrl+V (Cmd+V auf einem Mac) in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. In der Handy-App tippst du auf die Kamera, um ein Foto aufzunehmen. Prüfe die Vorschau der Anhänge, bevor du sie sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, verwende das × oben rechts. Mit der Tastatur kannst du mit der Tabulatortaste zur Schaltfläche zum Entfernen wechseln und die Eingabetaste drücken.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) zeigt Häkchen in Kreisen an, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** an. In der Vorschau des Posteingangs wird dasselbe Zeichen angezeigt, wenn es bei der neuesten Nachricht vorhanden ist.

## Auf eine Nachricht reagieren

Zeige mit der Maus auf eine Nachricht, halte sie auf dem Handy gedrückt oder wechsle mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke die Eingabetaste. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke die Esc-Taste, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen noch einmal aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wird keine Auswahl angezeigt, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Falls verfügbar, wird ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei Salesflare-E-Mails zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** werden die anderen Teilnehmenden aufgeführt, einschließlich Teammitgliedern. Du selbst und die Person ganz oben werden nicht aufgeführt. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Teilnehmenden zeigt die Kopfzeile der Unterhaltung ihre Namen, sofern bekannt, andernfalls ihre Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder teilnehmenden Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten aufzurufen. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
