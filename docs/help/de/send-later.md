---
title: Später senden
area: cards
summary: Tippe neben „Jetzt senden“ auf „Später senden“, um eine E-Mail oder Nachricht zu planen. Du bestätigst sie jetzt und wählst aus, wann sie gesendet wird. Wenn die andere Person zuerst schreibt, wartet die Nachricht wieder auf dich.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: 3e17c1f6bcb517e7
---
## Nachricht planen

Tippe im Fenster, in dem du eine Nachricht prüfst, neben **Jetzt senden** auf **Später senden**. Wähle **In 2 Stunden**, **Morgen**, **Montag** oder **Datum wählen** und tippe auf **Uhrzeit speichern**. Die Nachricht wird genau so gesendet, wie du sie gesehen hast, und zwar zum gewählten Zeitpunkt in deiner Zeitzone. Tippe im Antwortfenster auf den Pfeil neben **Senden**.

Eine geplante Antwort aus der [Unterhaltung einer Aufgabe](cards.md) zählt erst für diese Aufgabe, wenn sie gesendet wird.

Das funktioniert mit E-Mails, Slack, WhatsApp, Telegram, Signal, iMessage, Teams und Intercom. Nicht mit LinkedIn und X, weil deine Machine dort nicht direkt vor dem Senden prüfen kann, ob eine neue Nachricht eingegangen ist. Auch Antworten in einem Dokument werden nicht unterstützt.

Auch unter **Neue E-Mail** kannst du die Funktion nutzen. Mehrere Nachrichten, die du gemeinsam prüfst, werden alle zum gewählten Zeitpunkt gesendet.

## Während die Nachricht wartet

Die Aufgabe findest du unter **Kommt später zurück** und am entsprechenden Tag im [Kalender](calendar.md). Dort siehst du auch die Nachricht und den Sendezeitpunkt: „Wird am Do., 26. Nov., 09:30 gesendet“. Mit **Jetzt senden** wird die Nachricht sofort gesendet. Über **Uhrzeit ändern** wählst du einen anderen Zeitpunkt. **Abbrechen** macht sie wieder zu einem Entwurf. In ihrem Chat wird dasselbe angezeigt.

Änderst du den Entwurf, schließt die Aufgabe ab, verwirfst oder reaktivierst sie, wird die Nachricht nicht gesendet. Dafür brauchst du erneut deine Zustimmung. Wird die Aufgabe vorher auf andere Weise geschlossen, etwa wenn ein Teammitglied sie in Intercom übernimmt oder du sie in einer Aufgaben-App als erledigt markierst, steht in ihrem Chat, dass die Nachricht nicht gesendet wurde.

Bei einer Aufgabe mit zwei Entwürfen kann einer gesendet und der andere für später aufbewahrt werden. Prüft deine Machine noch, ob ein früherer Sendeversuch erfolgreich war, zeigt **Später senden** das an und plant nichts.

## Wenn die andere Person zuerst schreibt

Schreibt die andere Person vor dem Sendezeitpunkt, sendet deine Machine die Nachricht nicht. Die Aufgabe erscheint wieder mit ihrer Nachricht, zum Beispiel „Nicht gesendet: Sam Lee hat zuerst geschrieben.“ Du erhältst denselben Hinweis wie bei einer zurückgestellten Aufgabe. Bei E-Mails zählen Nachrichten von jeder Adresse, die deine Machine dieser Person zuordnet, in allen verbundenen Postfächern. Auch die Antwort einer anderen Person in der Unterhaltung zählt.

Eine automatische Antwort, etwa eine Abwesenheitsnotiz, verhindert das Senden nicht. Auch eine eigene Nachricht tut das nicht.

Direkt vor dem Senden liest deine Machine die Unterhaltung erneut. Wenn das nicht möglich ist, steht in der Aufgabe „Neue Nachricht konnte noch nicht geprüft werden.“ Deine Machine versucht es eine Stunde lang erneut. Danach fragt sie dich, statt die Nachricht zu senden.

Bei WhatsApp prüft deine Machine die Nachrichten, die dein eigenes verknüpftes WhatsApp bis dahin empfangen hat. Ein Postfach, in dem **E-Mails lesen** deaktiviert ist, wird nicht geprüft. Nachrichten, die du daraus planst, werden zum gewählten Zeitpunkt gesendet.

## Wenn The Machine ausgeschaltet ist

Wenn deine Machine zu diesem Zeitpunkt ausgeschaltet, im Ruhezustand oder abgemeldet ist, wird die Nachricht gesendet, sobald sie wieder verfügbar ist. Das kann bis zu einer Stunde dauern. Danach erscheint die Aufgabe wieder mit dem Hinweis „Nicht gesendet: Die Nachricht wurde mit mehr als einer Stunde Verspätung gesendet.“ Du entscheidest dann, was als Nächstes passiert.

Wenn du zu einem anderen Computer wechselst, fragen geplante Nachrichten dort erneut nach deiner Zustimmung. Weitere Informationen findest du unter [Umzug](moving.md).

## Wer Nachrichten planen kann

Nur du kannst Nachrichten im Dashboard oder in der App planen. Deine Machine, ihr Chat, eine verbundene KI und andere Machines können keine Nachrichten planen. Unter [Aktivität](activity.md) siehst du, wann eine Nachricht geplant, geändert, abgebrochen, gesendet oder nicht gesendet wurde.
