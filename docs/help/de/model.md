---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 1ea849d773157d19
---
**Einstellungen**, **Modell** zeigt, welches KI-Modell deine **Hintergrundarbeit** erledigt und wie du angemeldet bist, zum Beispiel mit ChatGPT.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du mit ChatGPT angemeldet bist. Es antwortet schneller als GPT-6.1 Sol zum gleichen Preis.

Auf einer gehosteten Machine gilt eine Anmeldung mit Claude etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher weist **Braucht dich** darauf hin und du bekommst eine E-Mail. Wenn die Anmeldung abgelaufen ist, bekommst du eine Benachrichtigung und, falls sie noch nicht rausging, auch die E-Mail. Bis du dich erneut anmeldest, pausieren die Prüfungen neuer Nachrichten. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Prüfungen starten sofort wieder.

Ein persönlicher ChatGPT- oder Claude-Tarif kann deine Chats standardmäßig zum Trainieren verwenden. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet den Hinweis aus.

## Modell und Nachdenken in Chats

Unter **Chats** legst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe fest. Du siehst nur die Modelle und Stufen, die deine Anmeldung bietet.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Helferinnen ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: gute Ergebnisse bei deutlich geringerem Verbrauch deines Tarifs. Eine Änderung gilt ab der nächsten Nachricht.

Um das Modell oder die Nachdenkstufe nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Einstellung aus den Einstellungen, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und im Voraus vorbereitete Entwürfe behalten ihr eigenes Modell.

## Nutzungslimits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du bereits verbraucht hast und wann die Limits zurückgesetzt werden. Das Ansehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfungen neuer Nachrichten laufen bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du mit ChatGPT angemeldet bist und OpenClaw älter als 2026.11.10 ist, verwendet sie GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet in diesem Fall seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Hinweise aus, bei denen offensichtlich nichts zu tun ist. So verbrauchen die Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, erscheint unter „Aufgaben“ eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du bereits verbraucht hast und wie viele Resets noch übrig sind. **Einen Reset nutzen** setzt die Limits nach deiner Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets hast, erscheint keine Meldung.

Auf einer gehosteten Machine erkennt und nutzt deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin zeigen „Aufgaben“ und „Einstellungen“ **Resets aktivieren**. Damit öffnest du den Codex-Schritt deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei der ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben auf dem Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Aufgaben warten und werden danach an der Stelle fortgesetzt, an der sie pausiert wurden. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets bietet, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Nichts muss warten. Oben auf dem Dashboard steht dann „ChatGPT-Limit erreicht, Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, werden die Aufgaben wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
