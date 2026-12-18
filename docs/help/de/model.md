---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tarifs es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
Unter „**Einstellungen**“ und „**Modell**“ siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: „**Lesen und Aufgaben**“, „**Entwürfe**“ oder „**Lesen, Aufgaben und Entwürfe**“, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, etwa Claude oder ChatGPT, das mit deiner Machine verbunden ist, sind davon unabhängig. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Infos findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto die Funktion anbietet, kannst du unter „**KI**“ zwischen „**Inklusive**“ und „**Deine eigene**“ wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Entwürfe werden mit GPT-6.1 Terra erstellt, alles andere mit GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken an, wie viel deines monatlichen Kontingents bereits verbraucht ist und wann es zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Kontingent für diesen Monat für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwurf erstellt. So wird das Monatskontingent nicht aufgebraucht.

„**Deine eigene**“ verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über „**Eigenes Modell verbinden**“ öffnest du den Bereich „Deine KI“ in deinem Konto, wo du dich anmeldest. Solange keine eigene KI verbunden ist, läuft Included weiter. Wenn dein monatliches Included-Kontingent aufgebraucht ist, wird auch „**Eigenes Modell verbinden**“ angezeigt. Wechselst du zu Included, nachdem das Kontingent deines eigenen Tarifs aufgebraucht ist, kann die Arbeit sofort weitergehen: Die Kontingente deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter „**KI**“ wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Das Nutzungslimit deiner KI ist erreicht.“ Mit „**Erneut versuchen**“ wird dein eigenes Modell noch einmal abgefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter „**Braucht dich**“ angezeigt. „**Erneut anmelden**“ öffnet „Deine KI“, und mit „**Included AI verwenden**“ kann die Arbeit sofort weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter „**Braucht dich**“ angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Mit „**Erneut anmelden**“ kann die Hintergrundarbeit weitergehen. Dieselbe Benachrichtigung gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile „**Von The Machine angemeldet gehalten**“. Sie wird frühzeitig und in einem ruhigen Moment erneuert, niemals während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung trotzdem und das Team wird darüber informiert.

Bei einer gehosteten Machine hält eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird es unter „**Braucht dich**“ angezeigt und du erhältst eine E-Mail. Sobald die Anmeldung abgelaufen ist, erhältst du eine Mitteilung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit „**Erneut anmelden**“ ist das mit einem Schritt erledigt und die Arbeit geht sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. „**Training mit deinen Daten deaktivieren**“ öffnet die entsprechende Einstellung beim Anbieter, und mit „**Erledigt**“ wird die Zeile ausgeblendet.

## Modell und Nachdenken für Chats

Unter „**Chats**“ wählst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahl hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein von dir entferntes Modell bleibt entfernt. Included AI verwendet eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. „**Ultra-Nachdenken**“ setzt Helfer bei den schwierigsten Fragen ein und verbraucht am meisten. Eine neue Machine startet mit „**Wenig Nachdenken**“: gute Ergebnisse bei deutlich geringerem Verbrauch deines Tarifs. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle wieder die Einstellung aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann jedes Limit zurückgesetzt wird. Das Anzeigen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis zu etwa 90 % des Wochenlimits geprüft. Andere Arbeit beansprucht etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Falls die Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. In deinen Chats bleibt das von dir gewählte Modell aktiv.

Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwendet die Hintergrundarbeit, sofern möglich, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht daher mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Aufmerksamkeit erfordern. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter „Aufgaben“ eine kurze Zeile angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets übrig sind. Mit „**Einen Reset nutzen**“ werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Zeile aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets mehr hast, wird nichts angezeigt.

Bei einer gehosteten Machine sieht und nutzt deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ „**Resets aktivieren**“ angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der unterbrochenen Stelle fortgesetzt. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt „**Einen Reset nutzen**“ die Limits zurück. Bei einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet „**Resets aktivieren**“ stattdessen deine Einrichtungsseite. Andernfalls öffnet „**Resets in ChatGPT ansehen**“ die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt ist. Wenn das Guthaben eines API-Kontos aufgebraucht ist, lade es bei deinem Anbieter auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, etwa ein kostenloser Gemini-Schlüssel, gilt als eingeschränkt, wenn der Anbieter ihn wiederholt ablehnt. Dann wartet die Arbeit zwischen den Versuchen eine halbe Stunde.

Die Limits eines Schlüssels mit kostenlosem Tarif sind für deine Machine zu niedrig. Auch längeres Warten hilft nicht. Wenn ein Schlüssel mit kostenlosem Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter „**Braucht dich**“ angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln mit kostenlosem Tarif vorkommt.“ Verwende einen Schlüssel, für den die Abrechnung aktiviert ist. Bei einer gehosteten Machine öffnet „**Wähle deine KI**“ den Bereich „Deine KI“, und mit „**Included AI verwenden**“ wechselst du mit einem Schritt zu Included.

Wenn dein KI-Anbieter deinen API-Schlüssel schon vor der ersten Prüfung ablehnt, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter „**Braucht dich**“ steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“ Bei einer gehosteten Machine öffnet „**Wähle deine KI**“ den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit „**Included AI verwenden**“ wechselst du mit einem Schritt zu Included. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI weitermachen?“ Mit „**Included AI verwenden**“ kann deine Arbeit sofort weitergehen. Dieselbe Zeile wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald dein monatliches Included-Kontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum nächsten Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter „Einstellungen“ und „**Modell**“ zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Fallback

Wenn deine Machine ein Fallback-Modell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Fallback wird verwendet.“ Wenn das Fallback nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Fallback fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Fallback, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird auch für alles andere in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit „**Anmeldung ändern**“ unter „**KI**“ ändern. Auf deinem eigenen Computer findest du weitere Infos unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modelle-Leitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
