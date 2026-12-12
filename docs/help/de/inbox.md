---
title: Posteingang
area: getting-started
summary: Lies und beantworte E-Mails und Chats. Sieh, wer auf wen wartet.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 063b8cd0ccd2f0f1
---
## Was der Posteingang zeigt

Öffne **Posteingang** in der Seitenleiste. Auf dem Handy öffnest du zuerst das Menü. Der Posteingang ist standardmäßig aktiviert und nur für dich sichtbar. Hier findest du Unterhaltungen aus deinen verbundenen E-Mail- und Chat-Konten, die neuesten zuerst.

Jede Zeile führt zur zugehörigen Aufgabe unter **Für dich**, auch wenn ihre Benachrichtigung erst später geplant ist. Eine Aufgabe unter **Wartet auf andere** hat ein eigenes Label. Bei einem offenen Versprechen steht, wer was versprochen hat und, falls vorhanden, bis wann. Außerdem gibt es einen Link zum Versprechen. Aufgaben mit dem Label **Sieht erledigt aus** erscheinen nicht unter der Unterhaltung, auch wenn sie geschlossen wurden.

E-Mails aus Salesflare werden unter dem Namen des Kunden aufgeführt. Der Betreff wird wie in Gmail angezeigt. Bei internen Unterhaltungen wird der Name der anderen Person angezeigt. Hat die letzte E-Mail zu einer Aufgabe geführt, die als erledigt oder nicht nötig markiert wurde, führt die Zeile weiterhin mit diesem Label zur Aufgabe. Bei anderen Quellen werden geschlossene Aufgaben nicht angezeigt.

- **Posteingang** zeigt alle offenen Unterhaltungen, die neuesten zuerst.
- **Aufgabe** zeigt offene Unterhaltungen mit einer Aufgabe oder einem Versprechen, um das du dich kümmern musst.
- **Wartend** zeigt offene Unterhaltungen, in denen dir jemand noch eine Antwort oder den nächsten Schritt schuldet.
- **Zurückgestellt**, **Erledigt** und **Alle** folgen in derselben Zeile. Auf einem schmalen Bildschirm wischst du die Zeile seitwärts, um sie zu erreichen. In der Liste **Zurückgestellt** siehst du unter der Vorschau, wann die jeweilige Unterhaltung wieder erscheint. Die Reihenfolge richtet sich danach, was am frühesten zurückkommt.

**Aufgabe** und **Wartend** richten sich danach, was noch aussteht, unabhängig davon, wer zuletzt geschrieben hat. Mit der Kanalauswahl kannst du jede Ansicht eingrenzen. **Alle** umfasst offene, zurückgestellte und erledigte Unterhaltungen.

## Als erledigt markieren oder zurückstellen

Auf dem Handy wischst du eine Zeile nach rechts, um sie als erledigt zu markieren, oder nach links, um sie zurückzustellen. Wische über den Punkt hinaus, an dem das Symbol größer wird, oder wische schnell und lass dann los. Bei einem kürzeren Wisch springt die Zeile zurück. Beim Zurückstellen öffnet sich die Zeitauswahl. Schließt du sie, ohne etwas auszuwählen, erscheint die Zeile wieder. Bei einer zurückgestellten oder erledigten Unterhaltung bringt ein Wisch nach links sie zurück.

Am Computer bewegst du den Mauszeiger über eine Zeile oder fokussierst sie und wählst **Als erledigt markieren** oder **Zurückstellen**. In einer geöffneten Unterhaltung findest du beide Aktionen in der Kopfzeile, neben dem Menü **⋮**, falls es angezeigt wird. Mit **Rückgängig** machst du eine der beiden Aktionen rückgängig. Bei einer erledigten Unterhaltung kannst du **Wieder öffnen** wählen.

Wenn du eine Unterhaltung als erledigt markierst oder zurückstellst, gilt das auch für die damit verknüpften offenen [Aufgaben](cards.md). **Als erledigt markieren** schließt die Unterhaltung, sobald keine verknüpfte Aufgabe mehr offen ist.

Mit **Zurückstellen** bei einer Aufgabe wird auch die zugehörige Unterhaltung zurückgestellt. Wenn alle offenen Aufgaben einer Unterhaltung unter **Später** stehen, wird die Unterhaltung unter **Zurückgestellt** angezeigt, nicht unter **Aufgabe** oder **Wartend**. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, erscheint auch die Unterhaltung wieder.

Wenn die Zurückstellung endet, erscheinen die Unterhaltung und ihre zurückgestellte Aufgabe wieder weiter oben in den Listen. Eine neue eingehende Nachricht bringt die Unterhaltung und alle verknüpften zurückgestellten Aufgaben zurück, ohne auf eine Prüfung zu warten. Eine erledigte Aufgabe bleibt erledigt, es sei denn, die neue Nachricht erfordert wieder eine Aktion von dir.

Wenn deine Gmail-Verbindung bereits die Berechtigung hat, Nachrichten zu verschieben, archiviert **Als erledigt markieren** den Thread dort. **Zurückstellen** entfernt ihn bis zu seiner Rückkehr aus dem Gmail-Posteingang. Ohne diese Berechtigung gilt die Änderung nur in The Machine.

## Öffnen und antworten

Wähle eine Unterhaltung aus, um sie zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links sichtbar. Auf dem Handy kehrst du mit dem Zurück-Pfeil zur Liste zurück. Wenn du eine Unterhaltung von einer anderen Stelle aus geöffnet hast, wähle in ihrem Menü **⋮** die Option **Im Posteingang öffnen**, sofern sie verfügbar ist.

Zwischen Absätzen in Chat-Nachrichten und E-Mails ist ein Abstand. Ein einfacher Zeilenumbruch beginnt eine neue Zeile, ohne Abstand hinzuzufügen. Bei älteren gespeicherten E-Mails kann es etwas dauern, bis dieser Abstand angezeigt wird. The Machine aktualisiert sie im Hintergrund, beginnend mit den neuesten E-Mails. Um in einer E-Mail den zitierten Verlauf zu lesen, wähle die drei Punkte unter einer Antwort, wenn der Verlauf eingeklappt ist.

Wähle bei einer E-Mail **Antworten** oder **Allen antworten**. In einem Chat, auf den du antworten kannst, schreibst du in das Feld unten. Wenn du **Senden** drückst, geht die Antwort an dieselbe Unterhaltung. Wenn Antworten nicht möglich sind, erfährst du in der Unterhaltung warum.

Antworten werden gesendet, sobald du **Senden** drückst, ohne auf die nächste Synchronisierung des Posteingangs zu warten. Die Antwort zeigt ihre Sendezeit an, sobald der Dienst sie bestätigt. Bei manchen Diensten dauert es zwischen aufeinanderfolgenden Nachrichten etwas, oder sie bitten dich zu warten.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine Antwort abzubrechen. Die Antwort wird aus dem Thread entfernt und ihr Text erscheint wieder im leeren Nachrichtenfeld. Wenn du bereits einen weiteren Entwurf begonnen hast oder die Antwort Dateien enthält, wähle **Bearbeiten**, um den abgebrochenen Entwurf wieder zu öffnen. Sobald bei der Antwort **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du in einer WhatsApp- oder Signal-Unterhaltung etwas schreibst, wird eine einfache Nachricht gesendet, die nicht auf eine frühere Nachricht verweist. Das gilt unabhängig davon, ob du den Chat im Posteingang oder über eine Aufgabe öffnest.

Lange Unterhaltungstitel und Absendernamen werden gekürzt, damit Platz für die Steuerelemente bleibt. Am Computer kannst du den Mauszeiger über einen Titel oder Namen bewegen, um ihn vollständig anzuzeigen.

Ein verblasster Rand an einer E-Mail-Tabelle weist darauf hin, dass weitere Spalten außerhalb des sichtbaren Bereichs liegen. Scrolle innerhalb der Tabelle seitwärts, um sie zu sehen.

Tippe in E-Mail- und WhatsApp-Antworten auf die Büroklammer, um eine Datei auszuwählen. Du kannst auch mit Strg+V (Cmd+V auf einem Mac) einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. In der Handy-App tippst du auf die Kamera, um ein Foto aufzunehmen. Sieh dir die Anhänge in der Vorschau an, bevor du sie sendest.

Lass die Dateien los, wenn **Zum Anhängen ablegen** in der Mitte der Unterhaltung erscheint. Um einen Anhang zu entfernen, wählst du oben rechts das ×. Mit der Tastatur wechselst du per Tab zum Entfernen-Button und drückst Enter.

Wenn du Text zusammen mit einem Bild einfügst, wird der Text in die Antwort übernommen. Ein Bild wird nur angehängt, wenn es als Datei in der Zwischenablage liegt. Ein Bildlink allein hängt keine Datei an.

Bei deinen WhatsApp-Nachrichten bedeutet ein graues Häkchen, dass die Nachricht gesendet wurde, zwei graue Häkchen bedeuten, dass sie zugestellt wurde, und zwei hervorgehobene Häkchen bedeuten, dass sie gelesen wurde. Ist der Status unbekannt, wird nur die Uhrzeit angezeigt. Wenn du den Chat hier öffnest, wird keine Lesebestätigung gesendet. Weitere Infos findest du unter [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) verwendet eingekreiste Häkchen, die beim Lesen ausgefüllt werden. [Telegram](telegram-chats.md) verwendet ein Häkchen für gesendete und zwei Häkchen für gelesene Nachrichten. Bei [LinkedIn](linkedin.md) wird unter der letzten Nachricht, die laut LinkedIn gelesen wurde, **Gelesen** angezeigt. In der Vorschau des Posteingangs wird dasselbe Zeichen angezeigt, wenn es bei der neuesten Nachricht vorhanden ist.

## Auf eine Nachricht reagieren

Bewege den Mauszeiger über eine Nachricht, halte sie auf dem Handy gedrückt oder navigiere mit der Tab-Taste zu **Auf Nachricht reagieren** und drücke Enter. Wähle ein Emoji aus oder öffne **Mehr Reaktionen**. Drücke Escape, um die Auswahl mit der Tastatur zu schließen.

Wähle eine deiner eigenen Reaktionen erneut aus, um sie zurückzunehmen, sofern die App das unterstützt. Gmail sendet die Reaktion als E-Mail. Nach der Zustellung kannst du sie nicht mehr zurücknehmen. Wenn keine Auswahl angezeigt wird, unterstützt die Nachricht oder Verbindung hier keine Reaktionen.

Wenn die ursprüngliche Nachricht nicht angezeigt wird, steht in einer kurzen Zeile, wer reagiert hat. Falls verfügbar, wird auch ein Teil der Nachricht zitiert.

## Infos zur Unterhaltung und Personen

Öffne **Infos zur Unterhaltung** über die Kopfzeile oder das Menü **⋮**. Dort siehst du, wer an der Unterhaltung beteiligt ist, sowie alle zugehörigen Aufgaben, Fotos, Dateien und Links. Auf einem ausreichend breiten Bildschirm bleibt dieser Bereich rechts neben der Unterhaltung geöffnet.

Bei Salesflare-E-Mails werden in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** dieselben Kunden angezeigt wie im Posteingang. Unter **Personen** stehen die anderen Beteiligten, einschließlich Teammitgliedern. Du selbst und die Person, die bereits ganz oben angezeigt wird, sind ausgenommen. Prüfe die Empfänger im Antwortfeld, um zu sehen, wer deine Antwort erhält.

Bei anderen E-Mails mit mehreren Beteiligten zeigt die Kopfzeile der Unterhaltung, sofern bekannt, ihre Namen an, andernfalls ihre Adressen. Unter **Infos zur Unterhaltung** wird die E-Mail-Adresse aller Beteiligten angezeigt.

Wähle den Namen oder das Foto einer Person in einer Nachricht oder unter **Infos zur Unterhaltung** aus, um ihr [Profil](people.md) oder ihre Kontaktdaten aufzurufen. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.
