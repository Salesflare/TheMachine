---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tariflimits bereits verbraucht ist.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Arbeit erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto die Auswahl anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die für den Alltag ausreichen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Dein eigenes Modell verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe vorbereitet, damit das Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Bis du ein eigenes Modell verbunden hast, läuft Included weiter. Wenn das monatliche Included-Kontingent aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls es nicht antwortet, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Das Nutzungslimit deiner KI ist erreicht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal angefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt. Über **Erneut anmelden** gelangst du zu „Deine KI“. Mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Auf einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, niemals während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert. Wenn ChatGPT dich abmeldet, wird das unter **Braucht dich** angezeigt.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung ungefähr ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls noch nicht verschickt, diese E-Mail. Bis du dich erneut anmeldest, pausiert die Arbeit im Hintergrund. Mit **Erneut anmelden** lässt sich das in einem Schritt beheben, und die Arbeit beginnt sofort wieder.

Bei einem privaten ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken in Chats

Unter **Chats** legst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe fest. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mit mehr Nachdenken lassen sich schwierige Fragen besser beantworten, aber es dauert länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** zieht bei den schwierigsten Fragen zusätzliche Helfer hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: gute Ergebnisse bei deutlich geringerem Verbrauch deines Tarifs. Änderungen gelten ab der nächsten Nachricht.

Wenn du das nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Einstellung aus, um die Einstellungen zu übernehmen.

Für Prüfungen, dein Profil und vorab vorbereitete Entwürfe gilt weiterhin das jeweils eigene Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du bereits verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten nehmen täglich etwa ein Siebtel des Wochenlimits in Anspruch. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Die Arbeit im Hintergrund läuft nie mit GPT-6 Astra. Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 wird GPT-6.1 Sol verwendet, auch wenn GPT-6.2 Sol dein Hauptmodell ist: GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Arbeit im Hintergrund wieder dein Hauptmodell. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Aufmerksamkeit brauchen. So verbrauchen Prüfungen weniger von deinem Tarif. Diese Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, erscheint unter „Aufgaben“ eine kurze Meldung, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht wurde und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets sehen und nutzen, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann dort fortgesetzt, wo sie aufgehört hat. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben des Kontos zu einem API-Schlüssel aufgebraucht ist, lade beim Anbieter Guthaben nach. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter Anfragen immer wieder ablehnt. Die Arbeit wartet dann zwischen Versuchen jeweils eine halbe Stunde.

Eine gehostete Machine, die Included AI anbietet, fragt dich nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Oben im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Ist das monatliche Included-Kontingent aufgebraucht, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter Einstellungen zu **Modell** und wähle dein eigenes Modell aus, um vorher weiterzuarbeiten.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell mit einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es beim Erreichen eines Limits. Die Arbeit muss dann nicht warten. Oben im Dashboard steht: „ChatGPT-Limit erreicht. Das Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird vom Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
