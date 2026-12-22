---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: a7f5958c8b2930d4
---
**Einstellungen**, **Modell** zeigt, welche KI-Modelle deine Arbeit erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Eine hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Mehr dazu unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto das anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Plans. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, wenn das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe erstellt. So wird das Monatskontingent nie aufgebraucht.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet unter deinem Konto den Bereich Deine KI, in dem du dich anmeldest. Bis du ein eigenes Modell verbunden hast, läuft Included weiter. Wenn dein Monatskontingent für Included aufgebraucht ist, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt. Wechselst du zu Included, nachdem das Limit deines eigenen Plans erreicht ist, kann die Arbeit sofort weitergehen. Die Limits deines Plans gelten nicht für Included.

Dein eigenes Modell wird erst verwendet, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal angefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, etwa weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt. **Erneut anmelden** öffnet Deine KI, und mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird **Braucht dich** angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** kann die Hintergrundarbeit wieder weitergehen. Derselbe Hinweis gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird rechtzeitig und in einem ruhigen Moment erneuert, nie während gerade etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, kannst du dich weiterhin anmelden. Das Team wird darüber informiert.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr lang gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Mitteilung und, falls sie noch nicht versendet wurde, auch die E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das Problem mit einem Schritt behoben und die Arbeit geht sofort weiter.

Ein persönlicher ChatGPT- oder Claude-Plan kann deine Chats standardmäßig zum Trainieren verwenden. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet die Zeile aus.

## Direkt zu ChatGPT

Auf deinem eigenen Computer kann deine Machine unter **Einstellungen**, **Modell** **Mit ChatGPT fortfahren** anbieten. Diese Funktion ist vorerst deaktiviert, `chatgpt_own_sign_in` in config.json. Deine Anfragen gehen dann direkt an ChatGPT, sodass du schneller Antworten erhältst. Das gilt für Antworten, Fragen in Suche und Hilfe sowie Änderungen an einem Entwurf. Wie bisher wird die Nutzung deinem ChatGPT-Plan angerechnet.

Melde dich über einen Browser auf dem Computer an, auf dem deine Machine läuft. Das geschieht auf der ChatGPT-Seite selbst. Deine Machine speichert die Anmeldung nur auf diesem Computer.

Sobald du angemeldet bist, kannst du als zweite Option **Auch für Aufgaben, die sie selbst erledigt** aktivieren. Die Option ist zunächst ausgeschaltet. Sie gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet.

**Nutzung verwalten** öffnet die Einstellungen von ChatGPT. Dort siehst du, welche deiner Apps wie viel genutzt haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten diese Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** kannst du das Modell und die Nachdenkintensität für deine Aufgaben-Chats und die Hilfe auswählen. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells in deiner Liste verfügbar wird, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einer Aktualisierung oder Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein entferntes Modell bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Plan. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen zusätzliche Modelle hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Plan. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkintensität. Wähle erneut die Einstellung aus, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Plan Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Plans, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Ansehen verbraucht nichts von deinem Plan.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Bei etwa 65 % des 5-Stunden-Limits wird sie pausiert. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeit beansprucht etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell desselben Anbieters aus deiner Liste. Wenn die Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. In deinen Chats bleibt das ausgewählte Modell aktiv.

Wenn du dich bei ChatGPT anmeldest und OpenClaw älter als 2026.11.10 ist, verwendet die Hintergrundarbeit, sofern verfügbar, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht daher mehr von deinem Plan.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, bei denen eindeutig nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Plan. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Plan noch Resets verfügbar sind, erscheint unter Aufgaben eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch verfügbar sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird keine neue Meldung angezeigt.

Auf einer gehosteten Machine sieht und nutzt deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du auf deiner Einrichtungsseite den Codex-Schritt. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie pausiert wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Plan Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wird das Limit vor deiner ersten Prüfung erreicht, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Kontos aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel, für den keine Nutzungslimits ausgelesen werden können, etwa ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen Versuchen eine halbe Stunde.

Die Limits kostenloser Schlüssel sind für deine Machine zu niedrig. Warten ändert daran nichts. Wenn ein kostenloser Schlüssel oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei kostenlosen Schlüsseln üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI. Mit **Included AI verwenden** kannst du mit einem Tastendruck wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, wird unter Aufgaben angezeigt: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du die erste Prüfung durchführst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** wird angezeigt: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI, in dem du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Tastendruck wechseln. Sobald der neue Schlüssel den kurzen Test besteht, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Möchtest du bis zum Zurücksetzen mit Included AI weitermachen?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI übernimmt nur, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Reset übernimmt dein eigenes Modell automatisch wieder. Sobald das Monatskontingent für Included aufgebraucht ist, gilt wieder das übliche Limit.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht ist, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit für Included AI erreicht. Zurückgesetzt am 1. Januar.“ Wechsle unter Einstellungen, **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell in einem anderen Plan oder bei einem anderen Anbieter eingerichtet ist, übernimmt es bei Erreichen eines Limits. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, dein Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ersatzmodell fortgesetzt, das du eingerichtet hast. Das gilt auch, wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ersatzmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alle übrigen Funktionen von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter Deine KI oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
