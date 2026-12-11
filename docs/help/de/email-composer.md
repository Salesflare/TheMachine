---
title: Eine neue E-Mail schreiben
area: cards
summary: Klicke auf eine E-Mail-Adresse, um über dein eigenes Postfach im selben Fenster wie den Entwurf einer Aufgabe eine E-Mail zu schreiben.
covers: email-composer
code: machine/app/mail.py, dashboard/todos-compose.js, dashboard/todos-kept.js, dashboard/todos-kept-box.js
order: 12
translated: ad18284c1d85ef16
---
## Öffnen

Klicke auf eine E-Mail-Adresse auf der Seite einer Person in Graph oder in einem Link in einer Aufgabe oder einem Chat. **Neue E-Mail** öffnet sich mit dieser Adresse, einem leeren Betreff und einer leeren Nachricht. Auf dem Handy füllt das Fenster den ganzen Bildschirm.

**Von** ist zunächst das Postfach für diese Person: dein geschäftliches Postfach für einen beruflichen Kontakt, dein privates für Familie und Freunde. Klicke darauf, um ein anderes deiner Postfächer oder einen bestätigten Alias auszuwählen.

## Senden

Schreibe den Betreff und die Nachricht. Wenn du möchtest, kannst du Fettdruck, Listen und Links verwenden. Nichts wird gesendet, bis du auf **Jetzt senden** klickst. Oder klicke auf **Später senden** und wähle aus, wann die E-Mail gesendet werden soll: siehe [Später senden](send-later.md).

Die E-Mail wird dann wie jeder Entwurf gesendet, den du genehmigst: Sie erscheint als gesendet in der zugehörigen Aufgabe, auf der Seite der Person und in deinem Postfach. Solange **Wartet auf Senden** angezeigt wird, kannst du sie [über die zugehörige Aufgabe abbrechen](card-chat.md). Wenn sie nicht gesendet werden kann, bleibt sie in der Aufgabe und kann von dort gesendet werden.

## Wenn du sie nicht sendest

Schließt du das Fenster mit Escape, × oder „Zurück“, bleiben deine Eingaben einschließlich Betreff, Absender und Empfänger erhalten. Die E-Mail wird niemals von selbst gesendet.

- Eine neue E-Mail erscheint oberhalb deiner Aufgaben als **Nicht gesendete E-Mail an**, mit **Weiter** und **Verwerfen**.
- Bei einem bearbeiteten Entwurf wird auf der zugehörigen Aufgabe in jedem Kanal **Bearbeitet, nicht gesendet** angezeigt. Öffne ihn erneut, und dein Text ist noch da. Eine Nachfassnachricht, die du unter **Prüfen** bearbeitest, funktioniert genauso.
- Nach einem Neuladen oder wenn dein Handy die App geschlossen hat, öffnet sich das Fenster, in dem du geschrieben hast, erneut.

Mit **Verwerfen** im Fenster werden deine Eingaben gelöscht. Über **Rückgängig** kannst du sie wiederherstellen. Eine gesendete, geplante oder verworfene Nachricht lässt sich nicht wiederherstellen.

Wenn der Entwurf inzwischen geändert wurde, siehst du den neuen Entwurf. Mit **Übernehmen** wird angezeigt, was du geschrieben hast. Keiner der beiden Entwürfe ersetzt den anderen, bis du sendest. Dasselbe gilt für zwei Tabs mit unterschiedlichen Texten.

Bei **Neue Aufgabe**, **Änderungen anfragen**, einer Antwort an deine Machine und einer Prüfung für jemand anderen bleiben deine Eingaben ebenfalls erhalten. Mit **Abbrechen** werden sie verworfen.

Deine Eingaben bleiben 30 Tage lang verschlüsselt und nur in diesem Browser gespeichert. Sie werden gelöscht, wenn du dich abmeldest oder sich jemand anderes anmeldet. Auf anderen Geräten sind sie nicht sichtbar. Ohne https bleiben sie nur erhalten, solange die Seite geöffnet ist.

## Dein eigenes Mailprogramm

**Im Mailprogramm öffnen** öffnet stattdessen dein eigenes Mailprogramm mit deinen bisherigen Eingaben. Das passiert auch, wenn du auf die Adresse klickst und dabei Ctrl oder Cmd gedrückt hältst.

Nur Postfächer, in denen **Von dir genehmigte E-Mails senden** aktiviert ist, können E-Mails senden. Wenn du kein solches Postfach hast, öffnet sich beim Klick auf eine Adresse wie bisher dein Mailprogramm.
