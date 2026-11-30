---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 62c28f811a7c9bd7
---
Unter **Einstellungen** > **Modell** siehst du, welches KI-Modell deine **Hintergrundarbeit** erledigt und wie du angemeldet bist, zum Beispiel bei ChatGPT.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du mit ChatGPT angemeldet bist. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn The Machine deine ChatGPT-Anmeldung selbst aktuell hält, steht dort **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig erneuert, wenn gerade nichts läuft, niemals während einer Aufgabe. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem weiter und das Team wird informiert. Wenn ChatGPT dich abmeldet, steht dort **Braucht dich**.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher steht dort **Braucht dich**, und du erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und die E-Mail, falls du sie noch nicht bekommen hast. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das mit einem Schritt erledigt und die Arbeit läuft sofort weiter.

Bei einem privaten ChatGPT- oder Claude-Abo wird dein Chatverlauf möglicherweise standardmäßig zum Trainieren verwendet. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet den Hinweis aus.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die bei deiner Anmeldung verfügbar sind.

Mehr Nachdenken führt bei schwierigen Fragen zu besseren Antworten, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen weitere Helferinnen und Helfer hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Kontingent. Eine Änderung gilt ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut **Einstellungen** aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorbereitete Entwürfe verwenden jeweils ein eigenes Modell.

## Kontingente

Wenn dein Abo Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Abos, siehst du, wie viel davon verbraucht ist und wann die Limits zurückgesetzt werden. Das Ansehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Bei etwa 65 % des 5-Stunden-Limits wird sie pausiert. Prüfungen neuer Nachrichten laufen bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen pro Tag etwa ein Siebtel des Wochenkontingents. Eine Anmeldung ohne Nutzungslimits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Die Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du mit ChatGPT angemeldet bist und eine ältere Version als OpenClaw 2026.11.10 verwendest, läuft sie mit GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell erhalten.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, die offensichtlich keine Aufmerksamkeit erfordern. So verbrauchen die Prüfungen weniger von deinem Kontingent. Diese Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Abo noch Resets übrig hat, erscheint unter Aufgaben eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht ist und wie viele Resets noch übrig sind. **Einen Reset nutzen** setzt die Limits nach deiner Bestätigung zurück. Mit × blendest du die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, erscheint keine Meldung.

Auf einer gehosteten Machine erkennt und nutzt deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, so wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Abo Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine, bei der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell in einem anderen Abo oder bei einem anderen Anbieter eingerichtet ist, übernimmt es bei Erreichen eines Limits und es muss nichts warten. Oben im Dashboard steht dann „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, werden die Pausen wieder aktiviert.

## Hauptmodell ändern

Das Hauptmodell wird vom Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
