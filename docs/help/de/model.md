---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Kontingents es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es eingesetzt wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto es unterstützt, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included AI brauchst du keine Anmeldung. Sie verwendet kleinere Modelle, die für den Alltag gut geeignet sind: Entwürfe erstellt GPT-6.1 Terra, alles andere GPT-6 Luna. Dein eigenes Modell verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included AI läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, wenn für den Rest des Monats nicht mehr genug Kontingent für die nächste Anfrage übrig ist.

Mit Included AI werden weniger Aufgaben im Voraus erstellt. Sie werden so verteilt, dass das Kontingent des Monats nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Bis du ein eigenes Modell verbindest, läuft Included AI weiter. Sobald das monatliche Included-Kontingent aufgebraucht ist, wird auch dort **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines Tarifs zu Included AI wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included AI.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht geantwortet hat. Falls nicht, läuft Included AI weiter und unter **KI** siehst du den Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Über **Erneut versuchen** kannst du es noch einmal mit deinem eigenen Modell versuchen.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, steht das unter **Braucht dich**. Über **Erneut anmelden** gelangst du zu „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Tippen weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol zum selben Preis.

Wenn deine ChatGPT-Anmeldung abläuft, steht das unter **Braucht dich**. Während der Arbeitszeiten informiert dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Über **Erneut anmelden** kannst du die Hintergrundarbeit wieder starten. Dieselbe Meldung gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbstständig erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung weiterhin. Das Team wird darüber informiert.

Bei einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher steht das unter **Braucht dich**, und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und die E-Mail, falls sie noch nicht verschickt wurde. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Über **Erneut anmelden** kannst du das mit einem Schritt beheben. Danach läuft die Arbeit sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. Über **Training mit deinen Daten deaktivieren** gelangst du zu dieser Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken verbessert Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** holt bei besonders schwierigen Fragen weitere Helferinnen dazu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: gute Ergebnisse bei deutlich geringerem Verbrauch deines Tarifs. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du das nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Einstellung aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und im Voraus erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon bereits verbraucht ist und wann das jeweilige Limit zurückgesetzt wird. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Arbeiten beanspruchen etwa ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Mit einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 verwendet sie GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist: GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Benachrichtigungen aus, bei denen eindeutig nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin siehst du, wie viel du verbraucht hast und wie viele Resets übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. Über × blendest du die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Bei einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird anschließend an der Stelle fortgesetzt, an der sie pausiert wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Ist Codex bei einer gehosteten Machine nicht angemeldet, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wenn das Limit vor deinem ersten Blick erreicht wird, steht das unter Aufgaben. Der erste Blick startet von selbst, sobald das Limit zurückgesetzt wird. Wenn das Konto eines API-Schlüssels kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Der erste Blick startet dann innerhalb weniger Minuten von selbst. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen Versuchen eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Warten ändert daran nichts. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, steht unter **Braucht dich**: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln aus kostenlosen Tarifen vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** kannst du mit einem Tippen wechseln.

Bei anderen Limits fragt eine gehostete Machine mit Included AI nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Mit Included AI fortfahren, bis es zurückgesetzt wird?“ Über **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Reset übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet deine Arbeit wie bisher.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen**, **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell mit einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder über **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
