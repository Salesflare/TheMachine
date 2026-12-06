---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Inklusive KI oder dein eigenes Modell

Wenn dein gehosteter Account diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Inklusive brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die für den Alltag gut geeignet sind: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Tarifs. Der Balken zeigt, wie viel deines monatlichen Inklusivkontingents aufgebraucht ist und wann es zurückgesetzt wird.

Bei Inklusive werden weniger Aufgaben vorab als Entwürfe erstellt. Das Tempo ist so abgestimmt, dass das Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Account, wo du dich anmeldest. Solange du noch kein eigenes Modell verbunden hast, funktioniert Inklusive weiterhin. Wenn dein monatliches Inklusivkontingent aufgebraucht ist, erscheint dort ebenfalls **Eigenes Modell verbinden**. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Inklusive wechselst, kann die Arbeit sofort weitergehen. Die Limits deines Tarifs gelten nicht für Inklusive.

Auf einer gehosteten Machine ist das Hauptmodell mit einer ChatGPT-Anmeldung GPT-6.2 Sol. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig in einem ruhigen Moment erneuert, nie während gerade etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem weiter. Das Team wird darüber informiert. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr lang gültig. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin und du bekommst eine E-Mail. Sobald die Anmeldung abgelaufen ist, bekommst du eine Benachrichtigung und, falls sie noch nicht versendet wurde, auch die E-Mail. Bis du dich erneut anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Arbeit geht sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die mit deiner Anmeldung verfügbar sind.

Mehr Nachdenken führt bei schwierigen Fragen zu besseren Antworten, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Assistentinnen ein und verbraucht am meisten. Bei einer neuen Machine ist zunächst **Wenig Nachdenken** eingestellt. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Einstellung aus, um wieder den Einstellungen zu folgen.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon verbraucht ist und wann die Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Bei etwa 65 % des 5-Stunden-Limits wird sie pausiert. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Mit einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwendet sie GPT-6.1 Sol, auch wenn dein Hauptmodell GPT-6.2 Sol ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit brauchen. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, erscheint unter Aufgaben eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht ist und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets mehr hast, erscheint keine neue Meldung.

Auf einer gehosteten Machine kann deine Machine Resets erkennen und nutzen, sobald Codex auf deiner Machine mit demselben ChatGPT-Account angemeldet ist. Bis dahin findest du unter Aufgaben und Einstellungen **Resets aktivieren**. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird danach an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets umfasst, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, weist Aufgaben darauf hin. Der erste Blick startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben des API-Schlüssel-Accounts aufgebraucht ist, lade beim Anbieter Guthaben nach. Der erste Blick startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Wenn eine gehostete Machine Inklusive KI anbietet, erscheint bei Erreichen des Limits einmal die Frage: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Inklusive KI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung erscheint auch im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Inklusive KI wird nur verwendet, solange das Limit gilt. Oben im Dashboard steht dann: „Bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird, verwendest du Inklusive KI.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald dein monatliches Inklusivkontingent aufgebraucht ist, wird wie zuvor gewartet, bis das Limit zurückgesetzt wird.

## Mit einem Ausweichmodell

Wenn auf deiner Machine ein Ausweichmodell mit einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es bei Erreichen eines Limits. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder unter **KI** auf **Anmeldung ändern** tippen. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modellleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
