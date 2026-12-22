---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tariflimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
**Einstellungen**, **Modell** zeigt, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es eingesetzt wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig: Eine hinzufügen, wechseln oder entfernen ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto das unterstützt, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es nutzt kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene Option nutzt die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel deines monatlichen Kontingents verbraucht ist und wann es zurückgesetzt wird.

Der Balken ist voll, sobald der verbleibende Teil des Monats nicht mehr für die nächste Anfrage reicht.

Mit Included werden weniger Aufgaben vorab als Entwurf vorbereitet. So wird das monatliche Kontingent nie aufgebraucht.

**Deine eigene** nutzt deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet den Bereich Deine KI in deinem Konto, wo du dich anmeldest. Bis du ein eigenes Modell verbindest, funktioniert Included weiter. Wenn das monatliche Included-Kontingent aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell wird erst verwendet, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal angefragt.

Wenn auf einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt: **Erneut anmelden** öffnet Deine KI, und mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol zum gleichen Preis.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während der Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handybenachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** läuft die Hintergrundarbeit wieder. Dieselbe Benachrichtigung gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Sie wird frühzeitig und in einem ruhigen Moment erneuert, niemals während etwas läuft. Wenn dort steht, dass die automatische Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung trotzdem. Das Team wird darüber informiert.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` endet sie etwa vier Wochen nach der Anmeldung. Drei Tage vorher wird das unter **Braucht dich** angezeigt, und du erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und zusätzlich die E-Mail, falls sie noch nicht verschickt wurde. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** lässt sich das in einem Schritt beheben, und die Arbeit geht sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet den Hinweis aus.

## Modell und Nachdenken in Chats

Unter **Chats** kannst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahl hinzufügen. Sie prüft täglich sowie nach einer Aktualisierung oder Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernst, bleibt entfernt. Included AI behält seine eigenen Modelle.

Mehr Nachdenken sorgt bei schwierigen Fragen für bessere Antworten, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt für die schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** voreingestellt: gute Ergebnisse bei deutlich geringerem Verbrauch deines Tarifs. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern willst, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Option aus den Einstellungen, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Nutzungslimits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Arbeiten verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Wenn deine Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin, oder wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ausweichmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Mit einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwendet die Hintergrundarbeit GPT-6.1 Sol statt GPT-6.2 Sol, sofern das möglich ist. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Aufmerksamkeit brauchen. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von einer Person, eine Rechnung, eine Sicherheitswarnung oder ein Anmeldecode werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt den Verbrauch und die Zahl der verbleibenden Resets an. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Ohne verfügbare Resets wird nichts angezeigt.

Auf einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin zeigen Aufgaben und Einstellungen **Resets aktivieren** an. Damit öffnest du den Codex-Schritt deiner Einrichtungsseite, wo du dich mit einem Code anmeldest, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie pausiert wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, etwa ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen eine halbe Stunde.

Die Limits eines Schlüssels für einen kostenlosen Tarif sind zu niedrig für deine Machine. Warten hilft hier nicht. Wenn ein Schlüssel für einen kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht schafft, sein Limit erreicht, steht unter **Braucht dich**: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln für kostenlose Tarife üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI, und mit **Included AI verwenden** kannst du mit einem Tastendruck wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, steht unter Aufgaben: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten noch einmal.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder dessen Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Tastendruck wechseln. Sobald der neue Schlüssel auf einen kurzen Test antwortet, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung steht auch im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI wird nur verwendet, solange das Limit gilt. Im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das monatliche Kontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht das, zum Beispiel: „Nutzungslimit für Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen**, **Modell** zu deinem eigenen Modell, um schon vorher weiterzumachen.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell bei einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es bei Erreichen eines Limits, und es muss nichts warten. Oben im Dashboard steht: „ChatGPT-Limit erreicht. Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurz nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ausweichmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter Deine KI oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modellhandbuch](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
