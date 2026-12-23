---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, das mit deiner Machine verbunden ist, sind davon getrennt. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Mit deinem eigenen Modell nutzt du die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken an, wie viel deines monatlichen Kontingents bereits verbraucht ist und wann es zurückgesetzt wird.

Der Balken ist vollständig gefüllt, sobald für den Rest des Monats nicht mehr genug Kontingent für die nächste Anfrage übrig ist.

Mit Included werden weniger Aufgaben vorab als Entwürfe erstellt. Die Erstellung wird so verteilt, dass das Monatskontingent nie aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. **Eigenes Modell verbinden** öffnet den Bereich Deine KI in deinem Konto, wo du dich anmelden kannst. Bis du ein eigenes Modell verbindest, läuft Included weiter. Wenn das monatliche Included-Kontingent aufgebraucht ist, wird **Eigenes Modell verbinden** ebenfalls dort angezeigt. Wechselst du nach Erreichen des Limits deines eigenen Tarifs zu Included, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Nutzungslimit ist erreicht.“ Mit **Erneut versuchen** fragst du noch einmal dein eigenes Modell ab.

Wenn auf einer gehosteten Machine keine KI funktioniert, etwa weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Mit **Erneut anmelden** öffnest du den Bereich Deine KI. Mit **Included AI verwenden** kannst du die Arbeit mit einem Fingertipp starten.

Auf einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, weist dich **Braucht dich** darauf hin. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Mitteilung, Telegram und E-Mail, entsprechend deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann bekommst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** wird die Arbeit im Hintergrund fortgesetzt. Derselbe Hinweis gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung automatisch erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird rechtzeitig erneuert, wenn gerade nichts los ist, niemals während etwas läuft. Wenn dort steht, dass die automatische Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung weiterhin. Das Team wird darüber informiert.

Auf einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher weist dich **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Mitteilung und eine E-Mail, falls diese noch nicht verschickt wurde. Bis du dich erneut anmeldest, wartet die Arbeit im Hintergrund. Mit **Erneut anmelden** ist das mit einem Schritt erledigt, und die Arbeit wird sofort fortgesetzt.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. Mit **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du den Hinweis aus.

## Direkt zu ChatGPT

Auf einem Computer, der dir gehört, kann deine Machine unter **Einstellungen** > **Modell** **Mit ChatGPT fortfahren** anbieten. Die Option ist derzeit deaktiviert (`chatgpt_own_sign_in` in config.json). Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten erhältst. Das gilt für Antworten, Fragen in Suche und Hilfe sowie Änderungen an einem Entwurf. Die Nutzung wird wie bisher auf deinen ChatGPT-Tarif angerechnet.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Eine Frage, die jemand aus deiner Family stellt, verwendet diese Anmeldung niemals.

Die Anmeldung erfolgt auf der ChatGPT-Website in einem Browser auf dem Computer, auf dem deine Machine läuft. Die Schaltfläche wird nur dort angezeigt, nicht auf deinem Handy oder einem anderen Computer. Deine Machine speichert die Anmeldung nur auf diesem Computer. Sobald du angemeldet bist, wird die Schaltfläche angezeigt und du kannst dich von jedem Gerät abmelden.

Für einen ChatGPT Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Erlaubt**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Mit **Kopiere eine Notiz für deinen Admin** erhältst du den Text zum Weiterleiten. Drücke anschließend erneut auf **Mit ChatGPT fortfahren**.

Sobald du angemeldet bist, kannst du zusätzlich **Auch für Aufgaben, die sie selbst erledigt** aktivieren. Diese Option ist zunächst ausgeschaltet und gilt für Überprüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten gehen an OpenAI.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verwendet haben, und kannst für jede App ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kontingent hat.

Mit **Abmelden** meldest du dich dort und auf deinem Computer ab. Deine anderen ChatGPT-Anmeldungen bleiben unverändert.

## Modell und Nachdenken für Chats

Unter **Chats** kannst du das Modell und die Nachdenk-Stufe für deine Aufgaben-Chats und die Hilfe auswählen. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt. Ein Modell, das du entfernst, bleibt entfernt. Included AI verwendet weiterhin seine eigenen Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** bezieht für besonders schwierige Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine beginnt mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Kontingent. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Eingabefeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Einstellung aus, um den Chat wieder den Einstellungen folgen zu lassen.

Überprüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann jedes Limit zurückgesetzt wird. Nur nachzusehen verbraucht nichts von deinem Kontingent.

## Kontingent für deine eigenen Chats freihalten

Die Arbeit im Hintergrund lässt Kontingent für deine eigenen Chats frei. Sie wird bei etwa 65 % des 5-Stunden-Limits pausiert. Neue Nachrichten werden bis etwa 90 % des Wochenlimits überprüft. Andere Aufgaben verbrauchen pro Tag etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Arbeit im Hintergrund das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Wenn die Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, wird für die Arbeit im Hintergrund weiterhin dein Hauptmodell verwendet. Astra wird im Hintergrund nicht als Ausweichmodell verwendet. In deinen Chats bleibt das ausgewählte Modell aktiv.

Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwendet die Arbeit im Hintergrund GPT-6.1 Sol anstelle von GPT-6.2 Sol, sofern verfügbar. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Kontingent.

Vor einer Überprüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, die offensichtlich keine Aufmerksamkeit erfordern. Bei ChatGPT ist das GPT-6 Luna, bei Claude Haiku. So verbrauchen Überprüfungen weniger von deinem Kontingent. Die aussortierten Nachrichten sind weiterhin durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer überprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, zeigt „Aufgaben“ eine kurze Mitteilung, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits zurück, nachdem du den Vorgang bestätigt hast. × blendet die Mitteilung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Auf einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird anschließend an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, steht das unter „Aufgaben“. Die erste Überprüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Kontos aufgebraucht ist, lade es bei deinem Anbieter auf. Die erste Überprüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel, für den sich keine Nutzungslimits abrufen lassen, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als eingeschränkt, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln aus kostenlosen Tarifen vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI. Mit **Included AI verwenden** kannst du mit einem Fingertipp wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, steht unter „Aufgaben“: „Deine KI hat noch nicht geantwortet. In ein paar Minuten wird es erneut versucht.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Überprüfung. Unter **Braucht dich** wird angezeigt: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich Deine KI, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Fingertipp wechseln. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Überprüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine mit Included AI, sobald das Limit erreicht ist: „Dein ChatGPT-Limit ist erreicht. Möchtest du bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Mitteilung erscheint im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, gilt das Limit wieder wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit für Included AI ist erreicht. Zurücksetzung am 1. Jan.“ Wechsle unter **Einstellungen** > **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Funktioniert das Ausweichmodell nicht mehr, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem von dir eingerichteten, funktionierenden Ausweichmodell fortgesetzt, selbst wenn sie bereits Tools verwendet. Gibt es kein funktionierendes Ausweichmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alles Weitere in The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter Deine KI oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
