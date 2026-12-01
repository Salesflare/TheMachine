---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
**Einstellungen** > **Modell** zeigt, welches KI-Modell deine **Hintergrundarbeit** erledigt und wie du angemeldet bist, zum Beispiel bei ChatGPT.

Auf einer gehosteten Machine ist das Hauptmodell bei einer ChatGPT-Anmeldung GPT-6.2 Sol. Es antwortet schneller als GPT-6.1 Sol, zum gleichen Preis.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht dort **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird benachrichtigt. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher weist **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls noch nicht geschehen, diese E-Mail. Bis du dich erneut anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das in einem Schritt erledigt und die Arbeit wird sofort fortgesetzt.

Ein persönlicher ChatGPT- oder Claude-Tarif kann deine Chats standardmäßig zum Trainieren verwenden: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter und **Erledigt** blendet den Hinweis aus.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Nachdenk-Stufe für deine Aufgaben-Chats und für Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Assistenten ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. So erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Kontingent. Eine Änderung gilt ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle wieder die Einstellung aus den Einstellungen, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorbereitete Entwürfe verwenden jeweils ein eigenes Modell.

## Kontingente

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann das jeweilige Limit zurückgesetzt wird. Das Nachsehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Arbeiten verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Bei einer ChatGPT-Anmeldung und OpenClaw älter als 2026.11.10 wird GPT-6.1 Sol verwendet, auch wenn GPT-6.2 Sol dein Hauptmodell ist. In diesem Fall verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Deine Chats behalten das von dir ausgewählte Modell.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, bei denen eindeutig nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Kontingent. Diese Mitteilungen bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter Aufgaben eine kurze Meldung angezeigt, sobald sich die Hintergrundarbeit verlangsamt: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Die Meldung zeigt deinen Verbrauch und die Anzahl der verbleibenden Resets. **Einen Reset nutzen** setzt die Limits nach deiner Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets erkennen und nutzen, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets umfasst, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet nach dem Zurücksetzen des Limits automatisch. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch.

## Mit einem Fallback-Modell

Wenn für deine Machine ein Fallback-Modell mit einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann „ChatGPT-Limit erreicht, Fallback wird verwendet.“ Wenn das Fallback nicht mehr funktioniert, wird wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine änderst du es auf deiner Einrichtungsseite unter „Deine KI“. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modellleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
