---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In jeder Modellzeile steht, wofür das Modell verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Es nutzt kleinere Modelle, die sich für den Alltag eignen: Entwürfe erstellt GPT-6.1 Terra, alles andere GPT-6 Luna. Deine eigene Option nutzt die leistungsstärkeren Modelle deines Tarifs. Der Balken zeigt, wie viel deines monatlichen Included-Kontingents du verbraucht hast und wann es zurückgesetzt wird.

Mit Included werden weniger Aufgaben im Voraus als Entwurf erstellt. Das Kontingent ist so eingeteilt, dass es nicht vor Monatsende aufgebraucht ist.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Solange du kein eigenes Modell verbindest, funktioniert Included weiter. Wenn dein monatliches Included-Kontingent aufgebraucht ist, wird **Eigenes Modell verbinden** ebenfalls angezeigt. Wechselst du zu Included, nachdem du das Limit deines eigenen Tarifs erreicht hast, kannst du sofort weiterarbeiten: Die Limits deines Tarifs gelten nicht für Included.

Auf einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol zum selben Preis.

Wenn The Machine deine ChatGPT-Anmeldung selbst verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird rechtzeitig und in einem ruhigen Moment verlängert, nie während gerade etwas läuft. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird informiert. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, eine E-Mail. Bis du dich erneut anmeldest, pausieren Aufgaben, die im Hintergrund laufen. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mit mehr Nachdenken werden schwierige Fragen besser beantwortet, aber es dauert länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Eingabefeld auf das Modell oder die Stufe für das Nachdenken. Wähle die Einstellung aus, um wieder den Vorgaben unter Einstellungen zu folgen.

Prüfungen, dein Profil und im Voraus erstellte Entwürfe verwenden weiterhin jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Aufgaben im Hintergrund lassen Platz für deine eigenen Chats. Sie pausieren bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Aufgaben verbrauchen etwa ein Siebtel des wöchentlichen Kontingents pro Tag. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, gibt es keine Pausen.

Auf GPT-6 Astra laufen keine Aufgaben im Hintergrund. Wenn du mit ChatGPT angemeldet bist und OpenClaw älter als 2026.11.10 ist, verwenden sie GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwenden Aufgaben im Hintergrund wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell erhalten.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, bei denen eindeutig nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitsmeldungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn du in deinem ChatGPT-Tarif noch Resets hast, erscheint unter „Aufgaben“ eine kurze Meldung, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Wenn du keine Resets hast, wird nichts angezeigt.

Auf einer gehosteten Machine sieht und nutzt deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird danach an der unterbrochenen Stelle fortgesetzt. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets enthält, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, steht unter „Aufgaben“ eine entsprechende Meldung. Die erste Prüfung beginnt automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben des Kontos für einen API-Schlüssel aufgebraucht ist, lade es bei deinem Anbieter auf. Die erste Prüfung beginnt dann innerhalb weniger Minuten automatisch.

Wenn das Limit erreicht ist, fragt dich eine gehostete Machine mit Included AI einmal: „Dein ChatGPT-Limit ist erreicht. Möchtest du bis zum Zurücksetzen Included AI verwenden?“ Mit **Included AI verwenden** kannst du sofort weiterarbeiten. Dieselbe Meldung erscheint auch auf dem KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann „Bis zum Zurücksetzen deines ChatGPT-Limits um 18:30 wird Included AI verwendet.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Wenn dein monatliches Included-Kontingent aufgebraucht ist, greift das Limit wie zuvor.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell bei einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Nichts muss pausieren. Oben im Dashboard steht dann „ChatGPT-Limit erreicht. Das Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, werden die Aufgaben wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
