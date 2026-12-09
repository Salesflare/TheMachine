---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 192cfa6041a3aa67
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Arbeit erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In jeder Modellzeile steht, wofür es eingesetzt wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto die Auswahl anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene Auswahl verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Mit Included werden weniger Aufgaben vorab als Entwurf vorbereitet. Das Kontingent wird so eingeteilt, dass es den Monat über reicht.

**Deine eigene** Auswahl verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Konto, in dem du dich anmelden kannst. Bis du ein eigenes Modell verbindest, läuft Included weiter. Ist das monatliche Included-Kontingent aufgebraucht, erscheint dort ebenfalls **Eigenes Modell verbinden**. Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Tarifs erreicht hast, kann die Arbeit sofort weitergehen. Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Andernfalls läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** kannst du es noch einmal mit deinem eigenen Modell versuchen.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, steht das unter **Braucht dich**. **Erneut anmelden** öffnet „Deine KI“. Mit **Included AI verwenden** kannst du die Arbeit mit einem Fingertipp fortsetzen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird rechtzeitig und in einem ruhigen Moment erneuert, nie während etwas läuft. Wenn in der Zeile steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird benachrichtigt. Wenn ChatGPT dich abmeldet, steht das unter **Braucht dich**.

Bei einer gehosteten Machine gilt eine Claude-Anmeldung ungefähr ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher steht das unter **Braucht dich**, und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt und die Arbeit geht sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** kannst du die Zeile ausblenden.

## Modell und Nachdenken in Chats

Unter **Chats** kannst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** zieht Helfer für besonders schwierige Fragen hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit bekommst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Auswahl nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Option aus den Einstellungen, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Durch das Ansehen wird nichts von deinem Tarif verbraucht.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten nutzen ungefähr ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Wenn du dich mit ChatGPT anmeldest und OpenClaw älter als 2026.11.10 ist, verwendet sie GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell unverändert.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Reaktion erfordern. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die aussortierten Nachrichten sind weiterhin durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, erscheint unter „Aufgaben“ eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin stehen dein Verbrauch und die Anzahl der verbleibenden Resets. Mit **Einen Reset nutzen** setzt du die Limits nach einer Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, erscheint keine Meldung.

Bei einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Dadurch öffnet sich der Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben auf dem Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet dann und wird an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit vor deiner ersten Prüfung erreicht, steht das unter „Aufgaben“. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto eines API-Schlüssels kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen den Versuchen eine halbe Stunde.

Wenn eine gehostete Machine Included AI anbietet, erscheint beim Erreichen des Limits einmal die Frage: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung erscheint auch im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Auf dem Dashboard steht dann: „Bis dein ChatGPT-Limit um 18:30 Uhr zurückgesetzt wird, verwenden wir Included AI.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wird wie bisher auf das Limit gewartet.

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell bei einem anderen Tarif oder Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Nichts muss warten. Oben auf dem Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder unter **KI** auf **Anmeldung ändern** tippen. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
