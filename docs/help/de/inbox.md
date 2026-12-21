---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e75b80f0b2ccfa7b
---
## Was im Posteingang angezeigt wird

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chat-Konten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn die Benachrichtigung erst später eingeplant ist. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Es wird weggelassen, wenn der Aufgabentitel bereits mit „Wartet auf“ beginnt. Bei einem offenen Versprechen siehst du, wer was versprochen hat und, falls vorhanden, das Datum. Außerdem führt ein Link zum Versprechen. Aufgaben unter **Sieht erledigt aus** werden nicht unter der Unterhaltung angezeigt, auch nachdem sie geschlossen wurden.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie bei Gmail angezeigt. Bei einer internen Unterhaltung wird der Name der anderen Person angezeigt. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin zu dieser Aufgabe und zeigt das entsprechende Label. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** findest du hinter der Schaltfläche **⋯** am Ende der Zeile. Sobald du einen Eintrag auswählst, zeigt die Schaltfläche seinen Namen. Auf einem schmalen Bildschirm kann auch **Wartend** dort angezeigt werden. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung zurückkehrt. Die Einträge sind nach dem Zeitpunkt sortiert, beginnend mit dem frühesten.

Unter **Aufgabe** und **Wartend** wird angezeigt, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

Mit der Auswahl **Arbeit** und **Privat** in der Seitenleiste kannst du auch den Posteingang eingrenzen. Solange eine Auswahl aktiv ist, steht über den Unterhaltungen ein Hinweis wie **Nur Arbeit**. Tippe dort auf **Alle anzeigen**, um wieder alle Unterhaltungen zu sehen.

## Suche

Wähle die Lupe in der Kopfzeile des Posteingangs aus und tippe einen Namen, Kanal oder Betreff ein. Du kannst auch nur den Anfang jedes Worts eingeben. Die Suche findet außerdem Wörter in Nachrichten und zeigt pro Unterhaltung die neueste passende Nachricht an. Öffne ein Suchergebnis und gehe dann zurück, um an der Stelle weiterzusuchen, an der du aufgehört hast.

Die Suche umfasst offene, zurückgestellte und erledigte Unterhaltungen. Die Filter für Kanal sowie Arbeit oder Privat bleiben aktiv. Wenn es Treffer außerhalb dieser Filter gibt, wähle **Überall suchen**, um die Filter zu entfernen.

## Als erledigt markieren oder zurückstellen

Auf dem Handy wischst du eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische so weit, bis das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch kommt die Zeile zurück. Beim Zurückstellen wird die Zeitauswahl geöffnet. Wenn du sie schließt, ohne etwas auszuwählen, kommt die Zeile zurück. Bei einer zurückgestellten oder erledigten Unterhaltung holst du sie mit einem Wisch nach links zurück.

Am Computer bewegst du den Mauszeiger über eine Zeile oder wählst sie aus und klickst auf **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, sofern es angezeigt wird. Verwende nach einer der beiden Aktionen **Rückgängig** oder wähle bei einer erledigten Unterhaltung **Wieder öffnen**.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die zugehörigen offenen [Aufgaben](cards.md). Wenn du die letzte zugehörige Aufgabe abschließt, wird auch eine E-Mail-Unterhaltung als erledigt markiert. Ein Chat, zum Beispiel in WhatsApp, Signal, Telegram oder Slack, bleibt im Posteingang, bis du den Chat selbst als erledigt markierst.

Wenn du eine Aufgabe zurückstellst, wird nur die Aufgabe zurückgestellt, egal, wo du das tust: unter Aufgaben, in Telegram, in deiner Aufgaben-App oder in einem Chat. Die Unterhaltung bleibt dort, wo sie aufgrund ihrer Nachrichten hingehört. Darunter steht dann zum Beispiel „Aufgabe zurückgestellt bis Mo. 09:00 · Deck senden“. Eine zurückgestellte Aufgabe wird erst wieder unter **Aufgabe** oder **Wartend** gezählt, wenn sie zurückkehrt.

Wenn die Zurückstellung einer Unterhaltung endet, erscheint sie wieder weiter oben im Posteingang. Sie wird nach dem Zeitpunkt eingeordnet, zu dem sie zurückgekehrt ist, und zeigt diesen Zeitpunkt an. Bis du sie öffnest, ist sie als neu markiert und zeigt an, wann du sie zurückgestellt hast, zum Beispiel „Vor 3 Tagen zurückgestellt“.

Wenn jemand anderes in eine zurückgestellte Unterhaltung schreibt, erscheint sie sofort wieder oben im Posteingang, nach dem Zeitpunkt dieser Nachricht sortiert und als neu markiert, bis du sie öffnest. Zugehörige zurückgestellte Aufgaben bleiben bis zu ihrem eingestellten Zeitpunkt zurückgestellt. Deine eigenen Nachrichten, Reaktionen und automatischen Benachrichtigungen holen die Unterhaltung nicht zurück.

In einer geöffneten Unterhaltung wird zwischen den Nachrichten angezeigt, was du wann damit gemacht hast: „Unterhaltung zurückgestellt bis Mi. 15:11“, „Zurück aus der Zurückstellung“, „Zurückstellung aufgehoben“, „Als erledigt markiert“, „Wieder geöffnet“ und „Nicht nötig“. Das gilt auch für die zugehörigen Aufgaben, unabhängig davon, wo du die Aktion ausgeführt hast („In Todoist erledigt“, „Aufgabe zurückgestellt bis Mo. 09:00“). Wenn eine Änderung von deiner Aufgaben-App erneut gemeldet wird, wird sie nur einmal angezeigt.

Eine erledigte Aufgabe bleibt erledigt, es sei denn, eine neue Nachricht erfordert, dass du dich wieder darum kümmerst.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, wird der Thread durch **Als erledigt markieren** dort archiviert. Mit **Zurückstellen** wird er aus dem Gmail-Posteingang entfernt, bis er wieder erscheint. Ohne diese Berechtigung sowie bei Outlook und anderen E-Mail-Konten gilt die Änderung nur in The Machine.

## Öffnen und Antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy gehst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle in ihrem Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Wenn eine LinkedIn-, X- oder Teams-Nachricht zuerst über [Android-Benachrichtigungen](android.md) eingegangen ist, kann unten in der Unterhaltung eine gekennzeichnete Vorschau angezeigt werden. Deine Machine zeigt sie nur an, wenn sie erkennen kann, zu welchem Chat sie gehört. Sobald die Verbindung aktuell ist, wird die vollständige Nachricht angezeigt.

Anhänge in einer [LinkedIn](linkedin.md)-Nachricht werden unter dem Text angezeigt. Wähle einen Anhang aus, um die Unterhaltung in LinkedIn zu öffnen. Wenn die neueste Nachricht nur aus einem Foto, GIF, Video oder einer Sprachnachricht besteht, steht in der Vorschau im Posteingang, was angehängt wurde.

Zwischen Absätzen in Chatblasen und E-Mails ist etwas Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne zusätzlichen Abstand. Bei älteren gespeicherten E-Mails kann es eine Weile dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. In einer E-Mail kannst du auf die drei Punkte unter einer Antwort tippen, um den eingeklappten zitierten Verlauf zu lesen.

Wähle bei einer E-Mail **Antworten** oder **Allen antworten**. In einem Chat, in dem du antworten kannst, tippst du deine Nachricht in das Feld unten ein. Wenn du **Senden** auswählst, wird die Antwort an dieselbe Unterhaltung gesendet, auch wenn du zuletzt geschrieben hast. In einer Slack-Direktnachricht wird sie an die Nachricht selbst gesendet, nicht an einen Thread. Wenn du nicht antworten kannst, erfährst du in der Unterhaltung warum.

Die Antwort wird gesendet, sobald du **Senden** auswählst. Du musst nicht auf die nächste Synchronisierung des Posteingangs warten. Schließe die Unterhaltung und öffne sie erneut, um die Antwort und ihren Sendestatus zu sehen. Sobald der Dienst den Versand bestätigt, wird der Zeitpunkt der Antwort angezeigt. Manche Dienste senden aufeinanderfolgende Nachrichten mit etwas Abstand oder bitten dich zu warten.

Wenn du die Unterhaltung über eine Aufgabe geöffnet hast, zählt eine gesendete Antwort für diese Aufgabe. Auch im Posteingang kann sie zählen, wenn der Unterhaltung eindeutig eine Aufgabe zugeordnet ist. Über **Öffnen** in der Sende-Benachrichtigung gelangst du zu dieser Aufgabe, falls es eine gibt.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand einer Antwort zu stoppen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen anderen Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** steht, kannst du den Versand hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung schreibst, wird eine einfache Nachricht gesendet, ohne eine frühere Nachricht zu zitieren. Das gilt unabhängig davon, ob du den Chat über den Posteingang oder eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Bedienelemente bleibt. Bewege am Computer den Mauszeiger über den Titel oder Namen, um ihn vollständig zu sehen.

Ein ausgeblendeter Rand einer E-Mail-Tabelle bedeutet, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle in der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch mit Ctrl+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Tippe in der Handy-App auf die Kamera, um ein Foto aufzunehmen. Prüfe die Anhangsvorschau, bevor du die Nachricht sendest.

Lass die Dateien los, sobald **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, wähle oben rechts das × aus. Mit der Tastatur navigierst du mit der Tabulatortaste zur Schaltfläche zum Entfernen und drückst Enter.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Wenn der Status unbekannt ist, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Infos findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die bei gelesenen Nachrichten ausgefüllt sind. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei Häkchen für gelesene Nachrichten. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** angezeigt. In der Vorschau im Posteingang erscheint dasselbe Symbol, wenn die neueste Nachricht eines hat.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder navigiere mit der Tabulatortaste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Emoji-Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das unterstützt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Emoji-Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung das Senden von Reaktionen hier nicht.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, informiert dich eine kurze Zeile darüber, wer reagiert hat, und zitiert, falls möglich, einen Teil der Nachricht.

## Infos zur Unterhaltung und zu Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie zugehörige Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt der Bereich rechts neben der Unterhaltung geöffnet.

Bei Salesflare-E-Mails zeigen die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** denselben Kunden wie im Posteingang. Unter **Personen** werden die anderen Beteiligten aufgeführt, einschließlich Teammitgliedern. Du selbst und die Person ganz oben werden nicht aufgeführt. Sieh im Antwortfeld nach, an wen deine Antwort geht.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung die Namen, sofern sie bekannt sind, und andernfalls die E-Mail-Adressen. Unter **Infos zur Unterhaltung** wird die Adresse jeder beteiligten Person angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten zu sehen. Gehe zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
