---
title: Posteingang
area: getting-started
summary: Lies E-Mails und Chats, antworte darauf und sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 1974470f66f820ed
---
## Was der Posteingang zeigt

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chatkonten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn ihre Benachrichtigung erst später kommt. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Es wird weggelassen, wenn der Titel der Aufgabe bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Über einen Link gelangst du zum Versprechen. Aufgaben unter **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch wenn sie abgeschlossen sind.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung wird der Name der anderen Person angezeigt. Wenn die neueste E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin mit diesem Label zu ihr. Andere Quellen zeigen abgeschlossene Aufgaben nicht an.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand anderes noch antworten oder einen nächsten Schritt erledigen muss.
- **Zurückgestellt**, **Erledigt** und **Alle** stehen in derselben Zeile. Auf einem schmalen Bildschirm wischst du die Zeile seitwärts, um sie zu erreichen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann jede Unterhaltung zurückkehrt, die früheste zuerst.

Bei **Aufgabe** und **Wartend** zählt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit dem Kanalauswahlmenü kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Wische auf dem Handy eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch wird die Zeile wieder an ihren Platz gesetzt. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne etwas auszuwählen, kehrt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wisch nach links zurück.

Am Computer bewegst du den Mauszeiger über eine Zeile oder wählst sie mit der Tastatur aus. Wähle dann **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen im Kopfbereich neben dem Menü **⋮**, sofern es angezeigt wird. Mit **Rückgängig** machst du beide Aktionen rückgängig. Bei einer erledigten Unterhaltung kannst du auch **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die zugehörigen offenen [Aufgaben](cards.md). Mit **Als erledigt markieren** wird die Unterhaltung geschlossen, sobald keine zugehörige Aufgabe mehr offen ist.

Wenn du eine Aufgabe **Zurückstellen** wählst, wird auch die zugehörige Unterhaltung zurückgestellt. Sobald alle offenen Aufgaben einer Unterhaltung unter **Später** stehen, wird die Unterhaltung unter **Zurückgestellt** angezeigt, nicht unter **Aufgabe** oder **Wartend**. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kehrt auch die Unterhaltung zurück.

Wenn die Zurückstellung endet, kehren die Unterhaltung und ihre zurückgestellte Aufgabe an den Anfang ihrer Listen zurück. Im Posteingang wird die Unterhaltung nach dem Zeitpunkt einsortiert, an dem sie zurückgekehrt ist, und dieser Zeitpunkt wird angezeigt. Bis du sie öffnest, ist sie als neu hervorgehoben und zeigt an, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

In einer geöffneten Unterhaltung wird zwischen den Nachrichten angezeigt, was du damit gemacht hast und wann: „Zurückgestellt bis Mi., 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die Aufgaben der Unterhaltung, unabhängig davon, wo du die Aktion ausgeführt hast: im Dashboard, in Telegram, über eine verbundene KI oder in deiner Aufgaben-App („In Todoist erledigt“). Änderungen, die deine Aufgaben-App wiederholt, werden nur einmal angezeigt.

Eine neue eingehende Nachricht holt die Unterhaltung und alle zugehörigen zurückgestellten Aufgaben zurück, ohne dass eine Überprüfung abgewartet wird. Eine erledigte Aufgabe bleibt erledigt, sofern die neue Nachricht nicht wieder eine Aktion von dir erfordert.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der E-Mail-Verlauf dort durch **Als erledigt markieren** archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er zurückkehrt. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung an einer anderen Stelle geöffnet hast, wähle im Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Zwischen Absätzen in Chatnachrichten und E-Mails ist Abstand. Ein einzelner Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Wähle in einer E-Mail die drei Punkte unter einer Antwort aus, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei E-Mails **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, wird deine Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. Bei einer Direktnachricht in Slack wird sie an die Nachricht selbst gesendet, nicht in einen Thread. Wenn Antworten nicht verfügbar sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Sobald der Dienst den Versand bestätigt, wird der Zeitpunkt deiner Antwort angezeigt. Bei manchen Diensten gibt es einen Abstand zwischen aufeinanderfolgenden Nachrichten oder du musst kurz warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort zu stoppen. Die Antwort wird aus dem Verlauf entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** steht, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht ohne Zitat einer früheren Nachricht gesendet, unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Am Computer kannst du mit dem Mauszeiger darüberfahren, um den vollständigen Text zu sehen.

Ein verblasster Rand an einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe bei Antworten auf E-Mails und WhatsApp-Nachrichten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch mit Strg+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Vorschau des Anhangs, bevor du ihn sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung angezeigt wird. Um einen Anhang zu entfernen, tippe oben rechts darauf auf ×. Mit der Tastatur wechselst du mit Tab zur Entfernen-Schaltfläche und drückst Enter.

Wenn du Text mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, und zwei graue Häkchen bedeuten, dass sie zugestellt wurde. Zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Informationen findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei für gelesene Nachrichten. [LinkedIn](linkedin.md) zeigt unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** an. In der Vorschau im Posteingang wird dasselbe Zeichen angezeigt, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder gehe mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das zulässt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, erfährst du in einer kurzen Zeile, wer reagiert hat. Wenn verfügbar, wird auch ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über den Kopfbereich oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei Salesflare-E-Mails zeigen der Kopfbereich der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie der Posteingang. Unter **Personen** werden die anderen Beteiligten aufgeführt, auch Teammitglieder. Du selbst und die Person, die bereits oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt der Kopfbereich der Unterhaltung, sofern bekannt, ihre Namen, ansonsten ihre E-Mail-Adressen. Unter **Infos zur Unterhaltung** siehst du die E-Mail-Adresse jeder beteiligten Person.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten anzusehen. Gehe zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
