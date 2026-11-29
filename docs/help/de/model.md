---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
**Einstellungen**, **Modell** zeigt, welches KI-Modell deine **Hintergrundarbeit** erledigt und wie du angemeldet bist, zum Beispiel mit ChatGPT.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du mit ChatGPT angemeldet bist. Es antwortet bei gleichem Preis schneller als GPT-6.1 Sol.

Auf einer gehosteten Machine bleibt eine Anmeldung mit Claude etwa ein Jahr gültig. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin und du bekommst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich erneut anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Arbeit läuft sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Abo werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet: Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du den Hinweis aus.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die für deine Anmeldung verfügbar sind.

Intensiveres Nachdenken liefert bessere Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: gute Ergebnisse bei deutlich geringerem Verbrauch deines Kontingents. Änderungen gelten ab der nächsten Nachricht.

Um das Modell oder die Nachdenkstufe nur für einen Chat zu ändern, tippe unter dem Eingabefeld auf das Modell oder die Nachdenkstufe. Wähle erneut **Einstellungen** aus, damit der Chat wieder den Einstellungen folgt.

Checks, dein Profil und vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Kontingente

Wenn dein Abo Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Abos, siehst du, wie viel du verbraucht hast und wann die Limits jeweils zurückgesetzt werden. Das Nachsehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Arbeiten verbrauchen täglich etwa ein Siebtel des Wochenlimits. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du mit ChatGPT angemeldet bist und eine ältere Version als OpenClaw 2026.11.10 verwendest, läuft sie mit GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell unverändert.

Vor einem Check sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Benachrichtigungen aus, bei denen offensichtlich nichts zu tun ist. So verbrauchen Checks weniger von deinem Kontingent. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für dein ChatGPT-Abo noch Resets übrig sind, erscheint unter Aufgaben ein kurzer Hinweis, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Der Hinweis zeigt, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet den Hinweis aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets mehr übrig sind, erscheint kein neuer Hinweis.

Auf einer gehosteten Machine erkennt und nutzt deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite, wo du dich mit einem Code anmeldest, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn für dein ChatGPT-Abo Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

## Mit einem Fallback

Wenn für deine Machine ein Fallback-Modell mit einem anderen Abo oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit wartet dann nicht. Oben im Dashboard steht „ChatGPT-Limit erreicht, Fallback wird verwendet.“ Wenn der Fallback nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern. Wenn du deinen eigenen Computer verwendest, findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modell-Leitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
