---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles erledigt.

## Inklusive KI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Inklusive musst du dich nicht anmelden. Die Option verwendet kleinere Modelle, die für den Alltag ausreichen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Tarifs. Während Inklusive aktiv ist, zeigt ein Balken, wie viel du diesen Monat bereits genutzt hast und wann dein Kontingent zurückgesetzt wird.

Mit Inklusive werden weniger Aufgaben vorab als Entwürfe vorbereitet. Die Anzahl ist so bemessen, dass dein Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Konto, in dem du dich anmeldest. Bis du ein eigenes Modell verbindest, läuft Inklusive weiter. Sobald dein Inklusivkontingent für diesen Monat aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Kontingents deines eigenen Tarifs zu Inklusive wechselst, kannst du sofort weiterarbeiten: Die Kontingente deines Tarifs gelten nicht für Inklusive.

Dein eigenes Modell wird erst verwendet, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Inklusive weiter und unter **KI** siehst du den Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Kontingent ist aufgebraucht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal angefragt.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt. **Erneut anmelden** öffnet „Deine KI“, und mit **Included AI verwenden** kannst du mit einem Tastendruck weiterarbeiten.

Auf einer gehosteten Machine ist das Hauptmodell mit einer ChatGPT-Anmeldung GPT-6.2 Sol. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. The Machine erneuert sie frühzeitig und in einem ruhigen Moment, niemals während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung trotzdem und das Team wird informiert. Wenn ChatGPT dich abmeldet, siehst du das unter **Braucht dich**.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher siehst du einen Hinweis unter **Braucht dich** und erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich erneut anmeldest, wird die Hintergrundarbeit angehalten. Mit **Erneut anmelden** ist das in einem Schritt erledigt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif kann das Training mit deinen Chats standardmäßig aktiviert sein. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Es werden nur die Modelle und Stufen angezeigt, die für deine Anmeldung verfügbar sind.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, ist aber langsamer und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen Hilfsmodelle hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Kontingent. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Option aus den Einstellungen, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Kontingente

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann jedes Limit zurückgesetzt wird. Das Nachsehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Bei etwa 65 % des 5-Stunden-Limits wird sie angehalten. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten verbrauchen ungefähr ein Siebtel des Wochenkontingents pro Tag. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird die Arbeit nie angehalten.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du mit ChatGPT angemeldet bist und OpenClaw älter als 2026.11.10 ist, wird GPT-6.1 Sol verwendet, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Hinweise aus, bei denen eindeutig nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Kontingent. Die aussortierten Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter „Aufgaben“ eine kurze Zeile angezeigt, sobald sich die Hintergrundarbeit verlangsamt: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet die Zeile aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets erkennen und verwenden, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn du dich auf einer gehosteten Machine noch nicht bei Codex angemeldet hast, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Der erste Blick beginnt dann automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto für einen API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Der erste Blick beginnt dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als eingeschränkt, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Wenn eine gehostete Machine Inklusive KI anbietet, wird beim Erreichen des Limits einmal gefragt: „Dein ChatGPT-Limit ist erreicht. Möchtest du bis zum Zurücksetzen mit Included AI weitermachen?“ Mit **Included AI verwenden** kannst du sofort weiterarbeiten. Dieselbe Zeile wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Oben im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald dein monatliches Inklusivkontingent aufgebraucht ist, gilt wieder die bisherige Wartezeit.

Wenn Inklusive deine Hauptoption ist und das Monatskontingent aufgebraucht ist, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit für Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Um vorher weiterzuarbeiten, wechsel unter Einstellungen > **Modell** zu deinem eigenen Modell.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell über einen anderen Tarif oder Anbieter eingerichtet ist, übernimmt es beim Erreichen eines Limits und es wird nichts angehalten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder angehalten.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Wenn du The Machine auf deinem eigenen Computer nutzt, findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
