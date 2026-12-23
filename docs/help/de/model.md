---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel es von den Limits deines Tarifs verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig: Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. In [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai) erfährst du mehr.

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann der Verbrauch zurückgesetzt wird.

Der Balken ist voll, sobald der verbleibende Monatsverbrauch für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe vorbereitet. Das Tempo ist so abgestimmt, dass sie den Monatsverbrauch nie aufbrauchen.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet „Deine KI“ in deinem Konto, wo du dich anmelden kannst. Solange kein eigenes Modell verbunden ist, läuft Included weiter. Wenn dein Monatsverbrauch für Included aufgebraucht ist, wird dort auch **Eigenes Modell verbinden** angezeigt. Wenn du zu Included wechselst, nachdem das Limit deines eigenen Tarifs erreicht ist, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell wird erst verwendet, sobald es eine Testnachricht beantwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Das Nutzungslimit deiner KI ist erreicht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal abgefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, steht das oben unter **Aufgaben**. **Erneut anmelden** öffnet „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Bei einer gehosteten Machine mit einer ChatGPT-Anmeldung ist das Hauptmodell GPT-6.2 Sol. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, weist **Braucht dich** darauf hin. Während der Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet, bekommst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder an. Für Anmeldungen bei anderen Modellen gilt derselbe Hinweis.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig in einem ruhigen Moment erneuert, niemals während gerade etwas läuft. Steht in der Zeile, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem weiter und das Team wird darüber informiert.

Bei einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher weist **Braucht dich** darauf hin und du bekommst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, pausiert die Arbeit im Hintergrund. Mit **Erneut anmelden** ist das Problem in einem Schritt behoben und die Arbeit geht sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet die Zeile aus.

## Direkt zu ChatGPT

Auf deinem eigenen Computer kann deine Machine unter **Einstellungen**, **Modell** die Option **Mit ChatGPT fortfahren** anbieten (derzeit deaktiviert, `chatgpt_own_sign_in` in config.json). Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten erhältst: auf Nachrichten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher wird das auf deinen ChatGPT-Tarif angerechnet.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Fragen, die jemand aus deiner Family stellt, verwenden diese Anmeldung nie.

Melde dich in einem Browser auf dem Computer an, auf dem deine Machine läuft. Das erledigst du auf der eigenen Seite von ChatGPT. Deine Machine speichert die Anmeldung nur auf diesem Computer.

Nach der Anmeldung kannst du zusätzlich **Auch für Aufgaben, die sie selbst erledigt** auswählen. Die Option ist zunächst deaktiviert und betrifft Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch dafür werden die Nachrichten an OpenAI gesendet.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten diese Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** meldest du dich dort und auf deinem Computer ab. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Nachdenk-Stufe für deine Aufgaben-Chats und die Hilfe auswählen. Dir werden nur die Modelle und Stufen angezeigt, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie der Auswahl hinzufügen. Sie prüft das täglich sowie nach einer Aktualisierung oder Anmeldung. Dein aktuelles Modell bleibt ausgewählt. Ein Modell, das du entfernst, bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** bezieht bei besonders schwierigen Fragen zusätzliche Helfer ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** eingestellt. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Option aus den Einstellungen, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon verbraucht ist und wann die Limits jeweils zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis zu etwa 90 % des Wochenlimits überprüft. Andere Aufgaben verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Arbeit im Hintergrund das neueste geeignete Sol-Modell desselben Anbieters aus deiner Liste. Wenn deine Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin, oder wenn du das einzige Sol-Modell entfernst, verwendet die Arbeit im Hintergrund weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für Hintergrundaufgaben verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Wenn du mit einem ChatGPT-Konto angemeldet bist und OpenClaw auf deiner Machine älter als 2026.11.10 ist, verwendet die Arbeit im Hintergrund, sofern möglich, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht deshalb mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Benachrichtigungen aus, bei denen eindeutig nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von einer Person, Rechnungen, Sicherheitsmeldungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter Aufgaben einmal ein kurzer Hinweis angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel verbraucht ist und wie viele Resets übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet den Hinweis aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets mehr hast, wird nichts Neues angezeigt.

Bei einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite, wo du dich mit einem Code anmeldest, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Bei einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, weist Aufgaben darauf hin. Die erste Prüfung startet von selbst, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade es bei deinem Anbieter auf. Die erste Prüfung startet dann innerhalb weniger Minuten von selbst. Bei einem API-Schlüssel, für den sich keine Nutzungslimits abrufen lassen, zum Beispiel einem kostenlosen Gemini-Schlüssel, gilt das Konto als eingeschränkt, wenn der Anbieter die Anfragen immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels für einen kostenlosen Tarif sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein Schlüssel für einen kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht ausführen kann, an sein Limit stößt, zeigt **Braucht dich** den Hinweis „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln für kostenlose Tarife üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** „Deine KI“, und mit **Included AI verwenden** wechselst du mit einem Tastendruck.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, steht unter Aufgaben: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. **Braucht dich** zeigt den Hinweis „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Tastendruck. Sobald der neue Schlüssel einen kurzen Test beantwortet, startet die erste Prüfung von selbst.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Bis es zurückgesetzt wird, mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Derselbe Hinweis wird auch auf der KI-Seite deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Wenn der Monatsverbrauch von Included aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und der Monatsverbrauch aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit von Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen**, **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell bei einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurz nicht antwortet, wird die Aufgabe mit einem funktionierenden Ersatzmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits begonnen hat, Werkzeuge zu verwenden. Gibt es kein funktionierendes Ersatzmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen in den Artikeln zu [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
