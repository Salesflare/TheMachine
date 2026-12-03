---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits bereits aufgebraucht ist.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. Bei jedem Modell steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles erledigt.

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Inklusive musst du dich nicht anmelden. Dabei kommen kleinere Modelle zum Einsatz, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Bei deinem eigenen Modell kommen die leistungsstärkeren Modelle deines Tarifs zum Einsatz. Der Balken zeigt, wie viel deines monatlichen Inklusivkontingents aufgebraucht ist und wann es zurückgesetzt wird.

Bei **Deine eigene** verwendest du deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. **Eigenes Modell verbinden** öffnet „Deine KI“ in deinem Konto. Dort kannst du dich anmelden. Bis du ein eigenes Modell verbindest, funktioniert Inklusive weiterhin. Wenn dein monatliches Inklusivkontingent aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Inklusive wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Inklusive.

Auf einer gehosteten Machine ist das Hauptmodell bei einer Anmeldung mit ChatGPT GPT-6.2 Sol. Es antwortet schneller als GPT-6.1 Sol, zum selben Preis.

Wenn The Machine deine ChatGPT-Anmeldung selbstständig erneuert, steht dort **Von The Machine angemeldet gehalten**. Die Verlängerung erfolgt frühzeitig und zu einem ruhigen Zeitpunkt, niemals während etwas läuft. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem weiter. Das Team wird darüber informiert. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. **Braucht dich** weist dich drei Tage vorher darauf hin, und du bekommst eine E-Mail. Sobald die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und, falls noch nicht geschehen, auch die E-Mail. Bis du dich erneut anmeldest, pausieren Aufgaben im Hintergrund. Mit **Erneut anmelden** behebst du das in einem Schritt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet den Hinweis aus.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die bei deiner Anmeldung verfügbar sind.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** bezieht bei besonders schwierigen Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Kontingent. Eine Änderung gilt ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Einstellung aus, damit der Chat den Einstellungen folgt.

Für Prüfungen, dein Profil und vorbereitete Entwürfe wird weiterhin jeweils ein eigenes Modell verwendet.

## Limits

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon aufgebraucht ist und wann die Limits jeweils zurückgesetzt werden. Lesen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Damit Platz für deine eigenen Chats bleibt, werden Aufgaben im Hintergrund bei etwa 65 % des 5-Stunden-Limits pausiert. Neue Nachrichten werden bis zu etwa 90 % des Wochenlimits geprüft. Andere Aufgaben verbrauchen täglich etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Auf GPT-6 Astra laufen keine Aufgaben im Hintergrund. Wenn du dich mit ChatGPT anmeldest und eine ältere Version als OpenClaw 2026.11.10 verwendest, kommt im Hintergrund GPT-6.1 Sol zum Einsatz, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 wird im Hintergrund wieder dein Hauptmodell verwendet. Für deine Chats bleibt das ausgewählte Modell erhalten.

Vor einer Prüfung legt ein kleineres Modell (GPT-6 Luna bei ChatGPT, Haiku bei Claude) Newsletter, Werbung und App-Hinweise beiseite, die eindeutig keine Aufmerksamkeit erfordern. So verbrauchen Prüfungen weniger von deinem Kontingent. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, erscheint unter Aufgaben eine kurze Meldung, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel aufgebraucht ist und wie viele Resets noch verfügbar sind. **Einen Reset nutzen** setzt die Limits nach deiner Bestätigung zurück. Mit × blendest du die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Wenn keine Resets verfügbar sind, erscheint keine Meldung.

Auf einer gehosteten Machine sieht und nutzt deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird danach an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn du auf einer gehosteten Machine nicht bei Codex angemeldet bist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu deinem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch.

Wenn eine gehostete Machine Included AI anbietet, wirst du beim Erreichen des Limits einmal gefragt: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung erscheint auch im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Danach übernimmt dein eigenes Modell automatisch wieder. Wenn dein monatliches Inklusivkontingent aufgebraucht ist, wird die Arbeit wie zuvor pausiert, sobald das Limit erreicht ist.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell mit einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es beim Erreichen eines Limits, und die Arbeit wird nicht pausiert. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
