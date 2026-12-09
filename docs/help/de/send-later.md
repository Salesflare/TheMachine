---
title: Später senden
area: cards
summary: Tippe neben „Jetzt senden“ auf „Später senden“, um eine E-Mail oder Nachricht zu planen. Du bestätigst sie jetzt und legst fest, wann sie gesendet wird. Wenn die andere Person zuerst schreibt, wartet die Nachricht wieder auf dich.
covers: send-later
code: machine/store/send_later.py, machine/app/send_later.py, dashboard/todos-send-later.js
order: 13
keywords: schedule, scheduled, schedule an email, send at a time, delay, tomorrow morning, unsend, take back
translated: d4634c11f9165ca8
---
## Nachricht planen

Tippe in dem Fenster, in dem du eine Nachricht prüfst, neben **Jetzt senden** auf **Später senden**. Wähle **In 2 Stunden**, **Morgen**, **Montag** oder **Datum wählen** und tippe auf **Uhrzeit speichern**. Die Nachricht wird genau so gesendet, wie du sie gesehen hast, und zwar zur gewählten Zeit in deiner Zeitzone. Tippe in einem Antwortfenster auf den Pfeil neben „Senden“.

Das funktioniert für E-Mails, Slack, WhatsApp, Telegram, Signal, Teams und Intercom. Bei LinkedIn und X funktioniert es nicht, weil deine Machine unmittelbar vor dem Senden nicht prüfen kann, ob eine neue Nachricht eingegangen ist. Auch Antworten in einem Dokument lassen sich nicht planen.

Auch unter **Neue E-Mail** ist die Funktion verfügbar. Wenn du mehrere Nachrichten zusammen prüfst, werden sie alle zur gewählten Zeit gesendet.

## Während die Nachricht wartet

Die Aufgabe erscheint unter **Kommt später zurück** und am entsprechenden Tag im [Kalender](calendar.md), zusammen mit der Nachricht und dem Sendezeitpunkt: „Wird am Do., 26. Nov. um 09:30 gesendet“. Mit **Jetzt senden** wird sie sofort gesendet, über **Uhrzeit ändern** legst du eine andere Zeit fest und mit **Abbrechen** wird sie wieder zum Entwurf. Im Chat wird dasselbe angezeigt.

Bearbeitest du den Entwurf, schließt die Aufgabe ab, markierst sie als nicht nötig oder holst sie zurück, wird die Nachricht nicht gesendet. Dafür brauchst du erneut deine Zustimmung.

## Wenn die andere Person zuerst schreibt

Schreibt die andere Person vor dem Sendezeitpunkt, sendet deine Machine die Nachricht nicht. Die Aufgabe erscheint mit der Nachricht der anderen Person wieder, etwa mit dem Hinweis „Nicht gesendet: Sam Lee hat zuerst geschrieben.“ Du erhältst dieselbe Benachrichtigung wie bei einer zurückgestellten Aufgabe. Bei einer E-Mail zählt eine Nachricht von jeder E-Mail-Adresse, die deine Machine von der Person kennt, und aus jedem verbundenen Postfach. Auch eine andere Person, die in der Unterhaltung antwortet, zählt.

Eine automatische Antwort, zum Beispiel eine Abwesenheitsnotiz, verhindert das nicht. Auch eine Nachricht von dir selbst nicht.

Unmittelbar vor dem Senden liest deine Machine die Unterhaltung erneut. Kann sie das nicht, zeigt die Aufgabe „Noch nicht auf neue Nachrichten geprüft.“ an und sie versucht es eine Stunde lang erneut. Danach fragt sie dich, statt die Nachricht zu senden.

Bei WhatsApp prüft deine Machine die Nachrichten, die dein verknüpftes WhatsApp-Konto bis dahin empfangen hat.

## Wenn The Machine ausgeschaltet ist

Ist deine Machine zu diesem Zeitpunkt ausgeschaltet, im Ruhezustand oder abgemeldet, wird die Nachricht gesendet, sobald sie wieder verfügbar ist, höchstens eine Stunde verspätet. Danach erscheint die Aufgabe mit dem Hinweis „Nicht gesendet: Die Nachricht war mehr als eine Stunde verspätet.“ wieder, und du entscheidest, was damit passiert.

Wenn du zu einem anderen Computer wechselst, fragen geplante Nachrichten dort erneut nach deiner Zustimmung. Weitere Informationen findest du unter [Zu einem anderen Computer wechseln](moving.md).

## Wer Nachrichten planen kann

Nur du, im Dashboard oder in der App. Deine Machine, ihr Chat, eine verbundene KI und andere Machines können keine Nachrichten planen. Unter [Aktivität](activity.md) siehst du, wann eine Nachricht geplant, geändert, abgebrochen, gesendet oder nicht gesendet wurde.
