---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tariflimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles erledigt.

## Inklusive KI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für „Inklusive“ musst du dich nicht anmelden. Dabei kommen kleinere Modelle zum Einsatz, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Mit „Deine eigene“ nutzt du die leistungsstärkeren Modelle deines Tarifs. Der Balken zeigt, wie viel deines monatlichen Inklusivkontingents verbraucht ist und wann es zurückgesetzt wird.

Mit **Deine eigene** nutzt du deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Solange du kein eigenes Modell verbunden hast, funktioniert „Inklusive“ weiterhin. Ist das monatliche Inklusivkontingent aufgebraucht, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du zu „Inklusive“ wechselst, nachdem das Limit deines eigenen Tarifs erreicht ist, kannst du sofort weiterarbeiten: Die Limits deines Tarifs gelten nicht für „Inklusive“.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn The Machine deine ChatGPT-Anmeldung selbstständig erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig in einem ruhigen Moment erneuert, niemals während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert. Meldet ChatGPT dich ab, weist dich **Braucht dich** darauf hin.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher weist dich **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, wird die Hintergrundarbeit angehalten. Mit **Erneut anmelden** ist das Problem mit einem Schritt behoben, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet: Über **Training mit deinen Daten deaktivieren** öffnest du diese Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Dir werden nur die Modelle und Stufen angezeigt, die deine Anmeldung unterstützt.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarifkontingent. **Ultra-Nachdenken** zieht bei den schwierigsten Fragen zusätzliche Helferinnen und Helfer hinzu und verbraucht am meisten. Bei einer neuen Machine ist standardmäßig **Wenig Nachdenken** ausgewählt: Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Kontingent. Eine Änderung gilt ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Option aus den Einstellungen, damit der Chat den Einstellungen folgt.

Für Prüfungen, dein Profil und vorbereitete Entwürfe wird jeweils ein eigenes Modell verwendet.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du davon verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Nachsehen verbraucht nichts von deinem Tarifkontingent.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie wird bei etwa 65 % des 5-Stunden-Limits angehalten. Neue Nachrichten werden bis etwa 90 % des Wochenlimits weiter geprüft. Andere Arbeiten nehmen täglich etwa ein Siebtel des Wochenlimits in Anspruch. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie angehalten.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 wird GPT-6.1 Sol verwendet, auch wenn GPT-6.2 Sol dein Hauptmodell ist: GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarifkontingent. Ab OpenClaw 2026.11.10 wird für die Hintergrundarbeit wieder dein Hauptmodell verwendet. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Hinweise aus, die eindeutig keine Beachtung erfordern. So verbrauchen Prüfungen weniger von deinem Tarifkontingent. Die aussortierten Nachrichten kannst du weiterhin durchsuchen. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Auf einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht ist und wann es zurückgesetzt wird. Die Arbeit wird angehalten und danach an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn du auf einer gehosteten Machine nicht bei Codex angemeldet bist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Sind die Credits für das Konto eines API-Schlüssels aufgebraucht, lade beim Anbieter weitere Credits auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann „ChatGPT-Limit erreicht, Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder angehalten.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Anleitung zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
