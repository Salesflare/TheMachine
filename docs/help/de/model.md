---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Plans es bereits genutzt hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Inklusive KI oder deine eigene

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Inklusive musst du dich nicht anmelden. Dabei kommen kleinere Modelle zum Einsatz, die für den Alltag gut geeignet sind: Entwürfe erstellt GPT-6.1 Terra, für alles andere kommt GPT-6 Luna zum Einsatz. Deine eigene verwendet die leistungsstärkeren Modelle deines Plans. Der Balken zeigt, wie viel deines monatlichen Inklusivkontingents verbraucht ist und wann es zurückgesetzt wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Bis du ein eigenes Modell verbindest, funktioniert Inklusive weiter. Wenn dein monatliches Inklusivkontingent aufgebraucht ist, wird **Eigenes Modell verbinden** auch dort angezeigt. Wenn du nach Erreichen des Limits deines eigenen Plans zu Inklusive wechselst, kannst du sofort weiterarbeiten: Die Limits deines Plans gelten nicht für Inklusive.

Auf einer gehosteten Machine ist das Hauptmodell bei einer ChatGPT-Anmeldung GPT-6.2 Sol. Es antwortet bei gleichem Preis schneller als GPT-6.1 Sol.

Wenn The Machine deine ChatGPT-Anmeldung selbst verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. The Machine verlängert sie rechtzeitig zu einem ruhigen Zeitpunkt, nie während etwas läuft. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird informiert. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin, und du bekommst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, wird die Arbeit im Hintergrund angehalten. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Plan können deine Chats standardmäßig zum Trainieren verwendet werden: **Training mit deinen Daten deaktivieren** öffnet diese Einstellung beim Anbieter, und **Erledigt** blendet die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Plan. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit bekommst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Plan. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Einstellung aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Plan Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Plans, siehst du, wie viel du davon verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Ansehen verbraucht nichts von deinem Plan.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie wird bei etwa 65 % des 5-Stunden-Limits pausiert. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Die Arbeit im Hintergrund läuft nie mit GPT-6 Astra. Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 verwendet sie GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht wieder und verbraucht deshalb mehr von deinem Plan. Ab OpenClaw 2026.11.10 verwendet die Arbeit im Hintergrund wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna bei ChatGPT, Haiku bei Claude) Newsletter, Werbung und App-Mitteilungen aus, bei denen klar ist, dass nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Plan. Die aussortierten Nachrichten bleiben durchsuchbar. Nachrichten von einer Person, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Plan noch Resets hat, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht ist und wie viele Resets noch übrig sind. **Einen Reset nutzen** setzt die Limits nach deiner Bestätigung zurück. Über × blendest du die Meldung aus, bis das Limit zurückgesetzt wird. Ohne Resets wird nichts Neues angezeigt.

Auf einer gehosteten Machine erkennt und nutzt deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Der Link öffnet den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Plan Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Wenn du dich auf einer gehosteten Machine nicht bei Codex angemeldet hast, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite bei ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, zeigt Aufgaben das an. Sobald das Limit zurückgesetzt wird, beginnt die erste Prüfung automatisch. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung beginnt dann innerhalb weniger Minuten automatisch.

Während der Einrichtung, bis deine ersten Aufgaben erstellt wurden, fragt dich eine gehostete Machine mit Inklusiver KI nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Inklusiver KI fortfahren?“ Über **Included AI verwenden** kannst du sofort mit der Einrichtung fortfahren. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Inklusive KI übernimmt nur, solange das Limit gilt. Im Dashboard steht dann: „Inklusive KI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Ist dein monatliches Inklusivkontingent aufgebraucht, wird das Limit wie zuvor abgewartet.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell in einem anderen Plan oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit wird dann nicht angehalten. Oben im Dashboard steht: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder über **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
