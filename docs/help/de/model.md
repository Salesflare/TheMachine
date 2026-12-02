---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Inklusive KI oder dein eigenes Modell

Wenn dein gehostetes Konto es unterstützt, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Inklusive brauchst du keine Anmeldung. Dabei kommen kleinere Modelle zum Einsatz, die sich für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Mit Deine eigene nutzt du die leistungsstärkeren Modelle deines Tarifs. Der Balken zeigt, wie viel deiner inklusiven Nutzung für diesen Monat aufgebraucht ist und wann sie zurückgesetzt wird.

Mit **Deine eigene** nutzt du deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Konto, wo du dich anmelden kannst. Bis du ein eigenes Modell verbindest, funktioniert Inklusive weiterhin. Sobald deine inklusive Nutzung für den Monat aufgebraucht ist, erscheint dort ebenfalls **Eigenes Modell verbinden**.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du bei ChatGPT angemeldet bist. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn The Machine deine Anmeldung bei ChatGPT selbstständig erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Erneuerung erfolgt frühzeitig und zu einem ruhigen Zeitpunkt, niemals während gerade etwas ausgeführt wird. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert. Wenn ChatGPT dich abmeldet, weist **Braucht dich** darauf hin.

Auf einer gehosteten Machine hält eine Anmeldung bei Claude etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls noch nicht versendet, auch diese E-Mail. Bis du dich erneut anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen weitere Helfer hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Kontingent. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Einstellung aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Kontingente

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Nachsehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben beanspruchen täglich etwa ein Siebtel des Wochenlimits. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nichts pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du bei ChatGPT angemeldet bist und eine ältere Version als OpenClaw 2026.11.10 verwendest, kommt GPT-6.1 Sol zum Einsatz, auch wenn GPT-6.2 Sol dein Hauptmodell ist. In dieser Version verwendet 6.2 seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Kontingent. Ab OpenClaw 2026.11.10 wird für die Hintergrundarbeit wieder dein Hauptmodell verwendet. Für deine Chats bleibt das ausgewählte Modell erhalten.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbenachrichten und App-Hinweise aus, die eindeutig keine Aktion erfordern. So verbraucht die Prüfung weniger von deinem Kontingent. Diese Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. **Einen Reset nutzen** setzt die Limits zurück, nachdem du es bestätigt hast. Mit × blendest du die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Ohne Resets wird nichts Neues angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets sehen und nutzen, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin zeigen Aufgaben und Einstellungen **Resets aktivieren** an. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner Anmeldung bei ChatGPT.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, erscheint unter Aufgaben ein entsprechender Hinweis. Die erste Sichtung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Sichtung startet dann innerhalb weniger Minuten automatisch.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell bei einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann „ChatGPT-Limit erreicht, Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Wenn du deinen eigenen Computer verwendest, lies die Artikel zu [ChatGPT](chatgpt.md), [Mistral](mistral.md) und den [Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
