---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
**Einstellungen** unter **Modell** zeigt dir, welche KI-Modelle deine Arbeit erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. Bei jedem Modell steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig: Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto es anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es nutzt kleinere Modelle, die sich für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene nutzt die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken zeigt „voll“ an, sobald für den Rest des Monats nicht mehr genug für die nächste Anfrage übrig ist.

Mit Included werden weniger Aufgaben vorab als Entwürfe vorbereitet. So wird das Monatskontingent nicht aufgebraucht.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. Mit **Eigenes Modell verbinden** öffnest du „Deine KI“ in deinem Konto und kannst dich dort anmelden. Bis du ein eigenes Modell verbunden hast, läuft Included weiter. Wenn dein monatliches Included-Kontingent aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** fragst du dein eigenes Modell noch einmal ab.

Wenn auf einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt: Mit **Erneut anmelden** öffnest du „Deine KI“. Mit **Included AI verwenden** kannst du die Arbeit mit einem Fingertipp starten.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du bei ChatGPT angemeldet bist. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handybenachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder weiter. Derselbe Hinweis gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht dort **Von The Machine angemeldet gehalten**. Die Erneuerung erfolgt frühzeitig und in einem ruhigen Moment, nie während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert.

Auf einer gehosteten Machine läuft eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, wartet die Arbeit im Hintergrund. Mit **Erneut anmelden** behebst du das in einem Schritt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet: Mit **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du den Hinweis aus.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** bezieht bei besonders schwierigen Fragen weitere Helfer ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** eingestellt: Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du das nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Option „Einstellungen“, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du bereits verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Die Anzeige verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie wird bei etwa 65 % des 5-Stunden-Limits pausiert. Prüfungen neuer Nachrichten laufen bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen ungefähr ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Die Arbeit im Hintergrund läuft nie mit GPT-6 Astra. Wenn du bei ChatGPT angemeldet bist und eine ältere Version als OpenClaw 2026.11.10 verwendest, läuft sie mit GPT-6.1 Sol, auch wenn GPT-6.2 Sol dein Hauptmodell ist: GPT-6.2 verwendet dabei seine zwischengespeicherten Anweisungen nicht erneut und verbraucht daher mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Arbeit im Hintergrund wieder dein Hauptmodell. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit brauchen. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. Mit × blendest du die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Ohne Resets wird nichts Neues angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine beim selben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Schlüssels aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Warten löst das Problem nicht. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln aus kostenlosen Tarifen üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Fingertipp zu Included.

Wenn dein KI-Anbieter deinen API-Schlüssel ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht: „Dein API-Schlüssel funktioniert nicht mehr. Füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“ Auf einer gehosteten Machine öffnet **Wähle deine KI** „Deine KI“. Dort kannst du einen neuen Schlüssel einfügen. Mit **Included AI verwenden** wechselst du mit einem Fingertipp zu Included. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Prüfung automatisch.

Bei anderen Limits fragt dich eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Mit Included AI fortfahren, bis es zurückgesetzt wird?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Reset übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit für Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen** und **Modell** zu deinem eigenen Modell, wenn du vorher weitermachen möchtest.

## Mit einem Fallback

Wenn deine Machine ein Fallback-Modell mit einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es bei Erreichen eines Limits und die Arbeit muss nicht warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Fallback wird verwendet.“ Wenn das Fallback nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird von allen anderen Funktionen in The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
