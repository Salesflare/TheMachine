---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tariflimits es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder deine eigene

Wenn dein gehostetes Konto die Auswahl anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe erstellt. So wird das Monatskontingent nicht aufgebraucht.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Bis du ein eigenes Modell verbindest, läuft Included weiter. Wenn das monatliche Included-Kontingent aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Tarifs erreicht hast, kannst du sofort weiterarbeiten. Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell wird erst verwendet, nachdem es auf eine Testnachricht geantwortet hat. Falls nicht, läuft Included weiter und unter **KI** wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Das Nutzungslimit deiner KI ist erreicht.“ Mit **Erneut versuchen** kannst du es noch einmal mit deinem eigenen Modell versuchen.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt. **Erneut anmelden** öffnet „Deine KI“ und mit **Included AI verwenden** kannst du die Arbeit mit einem Tippen fortsetzen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder an. Die gleiche Meldung gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas ausgeführt wird. Wenn in der Zeile steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin. Das Team wird darüber informiert.

Bei einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht versendet wurde, auch die E-Mail. Bis du dich erneut anmeldest, pausiert die Arbeit im Hintergrund. Mit **Erneut anmelden** lässt sich das in einem Schritt beheben. Danach läuft die Arbeit sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. Über **Training mit deinen Daten deaktivieren** öffnest du diese Einstellung beim Anbieter. Mit **Erledigt** wird die Zeile ausgeblendet.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Nachdenk-Stufe für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung anbietet.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt Helfer für die schwierigsten Fragen ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** eingestellt. Damit bekommst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Option „Einstellungen“, damit die Einstellungen übernommen werden.

Für Prüfungen, dein Profil und vorab erstellte Entwürfe wird weiterhin jeweils ein eigenes Modell verwendet.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Die Arbeit im Hintergrund läuft nie mit GPT-6 Astra. Wenn du mit einem ChatGPT-Konto angemeldet bist und eine ältere Version als OpenClaw 2026.11.10 verwendest, läuft sie mit GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht daher mehr von deinem Tarif. Ab OpenClaw 2026.11.10 wird für die Arbeit im Hintergrund wieder dein Hauptmodell verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit erfordern. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Die Meldung zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets mehr hast, wird nichts Neues angezeigt.

Bei einer gehosteten Machine sieht und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Dadurch öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard wird angezeigt, welches Limit erreicht ist und wann es zurückgesetzt wird. Die Arbeit pausiert und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets umfasst, werden die Limits mit **Einen Reset nutzen** zurückgesetzt. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, steht das unter „Aufgaben“. Die erste Prüfung startet von selbst, sobald das Limit zurückgesetzt wird. Wenn das Guthaben für das Konto eines API-Schlüssels aufgebraucht ist, lade es bei deinem Anbieter auf. Die erste Prüfung startet dann innerhalb weniger Minuten von selbst. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall pausiert die Arbeit jeweils eine halbe Stunde zwischen den Versuchen.

Wenn eine gehostete Machine Included AI anbietet, fragt sie beim Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Mit Included AI fortfahren, bis es zurückgesetzt wird?“ Mit **Included AI verwenden** kannst du sofort weiterarbeiten. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI wird nur verwendet, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Reset übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, gilt das Limit wieder wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, pausiert die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter „Einstellungen“ > **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit pausiert dann nicht. Oben im Dashboard steht: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird von allen anderen Funktionen in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
