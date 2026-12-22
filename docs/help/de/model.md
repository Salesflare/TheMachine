---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. Bei jedem Modell steht, wofür es eingesetzt wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die du mit deiner Machine verbunden hast, sind davon unabhängig: Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto die Funktion unterstützt, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit zurückwechseln. Für Included brauchst du keine Anmeldung. Dabei kommen kleinere Modelle zum Einsatz, die sich gut für den Alltag eignen: Entwürfe werden mit GPT-6.1 Terra erstellt, alles andere mit GPT-6 Luna. Mit deiner eigenen KI nutzt du die leistungsstärkeren Modelle deines Tarifs. Solange Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken zeigt den vollen Verbrauch an, sobald für den Rest des Monats nicht mehr genug für die nächste Anfrage übrig ist.

Mit Included werden weniger Aufgaben im Voraus vorbereitet. Das Tempo ist so angepasst, dass sie das Monatskontingent nie aufbrauchen.

Mit **Deine eigene** nutzt du deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Bis du eine eigene KI verbindest, läuft Included weiter. Wenn dein Inklusivkontingent für den Monat aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kannst du sofort weiterarbeiten: Die Limits deines Tarifs gelten nicht für Included.

Deine eigene KI übernimmt erst, wenn sie auf eine Testnachricht antwortet. Wenn sie das nicht tut, läuft Included weiter und unter **KI** wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Kontingent ist aufgebraucht.“ Über **Erneut versuchen** kannst du deine eigene KI noch einmal abfragen.

Wenn auf einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Über **Erneut anmelden** gelangst du zu „Deine KI“, und mit **Included AI verwenden** kannst du mit einem Klick weiterarbeiten.

Auf einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell: Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird **Braucht dich** angezeigt. Während der Arbeitszeiten informiert dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Über **Erneut anmelden** kannst du die Hintergrundarbeit wieder starten. Dieselbe Benachrichtigung gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung automatisch erneuert, steht dort **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während gerade etwas läuft. Wenn dort steht, dass die automatische Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem weiter, und das Team wird darüber informiert.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird **Braucht dich** angezeigt und du erhältst eine E-Mail. Wenn die Anmeldung abläuft, erhältst du eine Benachrichtigung und, falls die E-Mail noch nicht verschickt wurde, auch diese. Bis du dich wieder anmeldest, pausiert die Hintergrundarbeit. Über **Erneut anmelden** kannst du das mit einem Schritt beheben, und die Arbeit wird sofort fortgesetzt.

Bei einem privaten ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden: Über **Training mit deinen Daten deaktivieren** gelangst du zu dieser Einstellung beim Anbieter. Mit **Erledigt** kannst du den Hinweis ausblenden.

## Modell und Nachdenken in Chats

Unter **Chats** kannst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie der Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein entferntes Modell bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen zusätzliche Helfer hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Einstellung aus, um wieder den Einstellungen zu folgen.

Prüfungen, dein Profil und im Voraus vorbereitete Entwürfe verwenden jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter; andere Arbeiten verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol aus deiner Liste desselben Anbieters. Wenn die Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ausweichmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir ausgewählte Modell erhalten.

Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwendet die Hintergrundarbeit, sofern verfügbar, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, bei denen offensichtlich nichts zu tun ist. Bei ChatGPT ist das GPT-6 Luna, bei Claude Haiku. Dadurch verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets übrig sind, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald sich die Hintergrundarbeit verlangsamt: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Über **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. Mit × blendest du die Meldung aus, bis das Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts angezeigt.

Auf einer gehosteten Machine sieht und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite, wo du dich mit einem Code anmeldest, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird danach an derselben Stelle fortgesetzt. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. In allen anderen Fällen öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wenn das Limit schon vor deiner ersten Sichtung erreicht wird, wird das unter „Aufgaben“ angezeigt. Sobald das Limit zurückgesetzt wird, startet die erste Sichtung automatisch. Wenn das Guthaben eines API-Schlüssels aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Sichtung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt: Dann wartet die Arbeit zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels für einen kostenlosen Tarif sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein Schlüssel für einen kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** folgende Meldung angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln für kostenlose Tarife üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, und über **Included AI verwenden** kannst du mit einem Klick wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, wird unter „Aufgaben“ folgende Meldung angezeigt: „Deine KI hat noch nicht geantwortet. In ein paar Minuten wird es erneut versucht.“ Du musst nichts tun: Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung schon vor deiner ersten Sichtung ablehnt, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Sichtung. Unter **Braucht dich** wird folgende Meldung angezeigt: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Klick wechseln. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Sichtung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Über **Included AI verwenden** kannst du sofort weiterarbeiten. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell: Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, gilt wieder die bisherige Pause wegen des Limits.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard wird das angezeigt, zum Beispiel: „Das Nutzungslimit für Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Um schon vorher weiterzuarbeiten, wechsle unter **Einstellungen** > **Modell** zu deinem eigenen Modell.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits begonnen hat, Tools zu verwenden. Ohne funktionierendes Ausweichmodell wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem gewohnten Modell.

## Hauptmodell ändern

Das Hauptmodell wird vom restlichen Teil von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI** ändern. Wenn du deinen eigenen Computer verwendest, findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
