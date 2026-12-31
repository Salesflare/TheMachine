---
title: The Machine in Slack und Telegram fragen
area: connections
summary: Frag nach deinen Nachrichten, Meetings und Personen oder übergib ihr Aufgaben, direkt im Chat in Slack oder Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## Was du fragen kannst

Schreib einfach so, wie du mit einer Assistentin schreiben würdest, die deine Nachrichten, Meetings, Notizen und Kontakte kennt:

- „Was steht auf meiner Liste?“ zeigt dir, wie viele Aufgaben unter **Für dich** stehen und welche fünf am wichtigsten sind.
- „Was hat mich meine Schwester zuletzt gefragt?“ oder „Wer ist Kim?“ wird anhand deiner Nachrichten beantwortet.
- „Mach daraus eine Aufgabe“, „stell sie bis Freitag zurück“ oder „markiere die zweite als erledigt“ wird sofort umgesetzt.
- „Schreib Sam, dass Freitag passt“ wird zu einer Aufgabe, und The Machine legt los. Der Entwurf erscheint im Chat.

Sie merkt sich die letzten paar Nachrichten, damit du einfach weiterschreiben kannst: „Und wann ist das?“ Frag „Woher weißt du das?“ und sie erklärt, worauf ihre Antwort beruht, zum Beispiel auf einer E-Mail vom Dezember oder etwas, das du ChatGPT einmal erzählt hast.

## Wo du schreiben kannst

In Slack kannst du The Machine direkt schreiben oder sie in einem Channel erwähnen. Solange in einem Thread nur du und The Machine schreiben, musst du sie nicht noch einmal erwähnen. Während der Testphase ist sie für einige Teams verfügbar: [Slack](slack.md#the-machine-in-slack) erklärt, wie du sie hinzufügst.

In Telegram schreibst du dem [Bot von The Machine oder deinem eigenen](telegram.md#ask-it-anything). Er antwortet ausschließlich auf Grundlage deiner Machine und nur dir.

## Wer die Antwort liest

In einem Slack-Channel erscheint die Antwort dort, wo du gefragt hast. Sie basiert auf allem, worauf du Zugriff hast, und ist für alle im Channel sichtbar. Schreib „Sag es mir privat“, wenn du die Antwort als Direktnachricht erhalten möchtest.

Jede Person erhält Antworten ausschließlich von ihrer eigenen Machine. Die Slack-Admins deines Unternehmens können Direktnachrichten möglicherweise exportieren.

## Was The Machine ohne Nachfrage macht

Sie beantwortet deine Fragen und ändert deine Aufgaben, wenn du sie darum bittest. Ohne dein OK wird nichts an andere gesendet: The Machine zeigt dir zuerst den vollständigen Entwurf, und du stimmst genau diesem Entwurf zu.

## Ausführung stoppen

Klicke in Slack unter **Bin dran** auf **Stoppen** oder öffne die Aufgabe in der App und stoppe sie dort. In Telegram sendest du /new, um neu anzufangen.

Um den Bot aus einem Slack-Workspace zu entfernen, muss der Inhaber oder ein Admin der Fleet ihn in den Fleet-Einstellungen auf deiner Kontoseite entfernen. Für Telegram findest du weitere Infos unter [Bot entfernen](telegram.md#remove-it).

## Gut zu wissen

- Dauert eine Antwort länger, sagt The Machine, dass sie noch sucht. Wenn deine Machine neu startet, erscheint die Antwort anschließend.
- Füge deiner Nachricht ein Bild, PDF, einen Scan oder eine Office- oder Textdatei hinzu. The Machine liest sie ebenfalls. In langen Tabellen durchsucht sie jede Zeile und rechnet die Werte für dich zusammen. In Slack funktioniert das nur, wenn dein Workspace dem Bot das Lesen von Dateien erlaubt. Wenn nicht, schlägt sie dir eine Aufgabe mit einem Link zu deiner Nachricht vor, sofern dein eigenes Slack verbunden ist.
- Bei längeren Ergebnissen wird zuerst der Anfang angezeigt. Für den Rest gibt es einen Link zur Aufgabe.
