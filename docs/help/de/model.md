---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es schon genutzt hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Tarifs. Der Balken zeigt, wie viel deiner monatlichen Included-Nutzung verbraucht ist und wann sie zurückgesetzt wird.

Mit Included werden weniger Aufgaben vorab als Entwurf vorbereitet. Die Nutzung ist so verteilt, dass sie nie das Monatslimit aufbraucht.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. **Eigenes Modell verbinden** öffnet den Bereich Deine KI in deinem Konto, wo du dich anmelden kannst. Bis du ein eigenes Modell verbunden hast, funktioniert Included weiterhin. Ist deine monatliche Included-Nutzung aufgebraucht, wird auch dort **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Wenn auf einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt. **Erneut anmelden** öffnet den Bereich Deine KI. Mit **Included AI verwenden** kann die Arbeit sofort weitergehen.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist das Hauptmodell GPT-6.2 Sol. Es antwortet bei gleichem Preis schneller als GPT-6.1 Sol.

Wenn The Machine deine ChatGPT-Anmeldung selbst verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment verlängert, niemals während gerade etwas läuft. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert. Wenn ChatGPT dich abmeldet, wird das unter **Braucht dich** angezeigt.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr lang gültig. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du bekommst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls noch nicht gesendet, diese E-Mail. Bis du dich erneut anmeldest, pausieren Hintergrundaufgaben. Mit **Erneut anmelden** ist das in einem Schritt erledigt. Danach geht es sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die bei deiner Anmeldung verfügbar sind.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** bezieht bei besonders schwierigen Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Einstellung aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon verbraucht ist und wann die Limits zurückgesetzt werden. Beim Nachsehen wird dein Tarif nicht beansprucht.

## Platz für deine eigenen Chats

Hintergrundaufgaben lassen Platz für deine eigenen Chats. Sie pausieren bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Aufgaben verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundaufgaben laufen nie mit GPT-6 Astra. Wenn du mit ChatGPT angemeldet bist und OpenClaw älter als 2026.11.10 ist, verwenden sie GPT-6.1 Sol, auch wenn dein Hauptmodell GPT-6.2 Sol ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwenden Hintergrundaufgaben wieder dein Hauptmodell. Für deine Chats bleibt das von dir gewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Aufmerksamkeit erfordern. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter Aufgaben eine kurze Meldung angezeigt, sobald Hintergrundaufgaben langsamer werden: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt, wie viel verbraucht ist und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Ohne Resets wird nichts angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin werden unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird danach an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Sind die Credits eines API-Schlüssel-Kontos aufgebraucht, lade beim Anbieter weitere auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne auslesbare Nutzungslimits, etwa einem kostenlosen Gemini-Schlüssel, gilt das Konto als eingeschränkt, wenn der Anbieter Anfragen immer wieder ablehnt. Die Arbeit pausiert dann zwischen den Versuchen jeweils eine halbe Stunde.

Wenn eine gehostete Machine Included AI anbietet, fragt sie nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Mit Included AI weitermachen, bis es zurückgesetzt wird?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung erscheint auch auf dem KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Ist die monatliche Included-Nutzung aufgebraucht, pausiert die Arbeit wie zuvor.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell bei einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit wird nicht pausiert. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter Deine KI oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen in [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modelle-Leitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
