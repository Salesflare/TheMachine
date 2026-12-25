---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. Bei jedem Modell steht, wofür es eingesetzt wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die du mit deiner Machine verbunden hast, sind davon unabhängig. Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene KI

Wenn dein gehostetes Konto diese Funktion anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Entwürfe erstellt GPT-6.1 Terra, alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Unter **KI** siehst du, welches Modell gerade arbeitet. Wenn Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben im Voraus entworfen, damit dein Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. Mit **Eigenes Modell verbinden** öffnest du auf deinem Konto den Bereich „Deine KI“, in dem du dich anmelden kannst. Solange du noch kein eigenes Modell verbunden hast, steht das unter **KI** und Included funktioniert weiterhin. Wenn dein monatliches Included-Kontingent aufgebraucht ist und du noch keine eigene KI hast, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt.

Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen. Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Nutzungslimit ist erreicht.“ Mit **Erneut versuchen** wird noch einmal deine eigene KI verwendet.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird oben unter **Aufgaben** ein Hinweis angezeigt: **Erneut anmelden** öffnet „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Fingertipp weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wirst du unter **Braucht dich** darauf hingewiesen. Falls du auf dieser Machine schon einmal Included AI verwendet hast, übernimmt sie die Arbeit, bis du dich wieder anmeldest.

Während deiner Arbeitszeiten wirst du außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail informiert, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet, erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder an. Derselbe Hinweis gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht neben dem Modell **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas ausgeführt wird. Wenn dort steht, dass die automatische Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem. Das Team wird darüber informiert.

Bei einer gehosteten Machine ist eine Claude-Anmeldung ungefähr ein Jahr gültig. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher wirst du unter **Braucht dich** darauf hingewiesen und erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und, falls sie noch nicht versendet wurde, auch die E-Mail. Bis du dich wieder anmeldest, wartet die Arbeit im Hintergrund. Mit **Erneut anmelden** lässt sich das mit einem Schritt beheben, und die Arbeit läuft sofort wieder an.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. Mit **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du den Hinweis aus.

## Direkt zu ChatGPT

Mit einem ChatGPT-Tarif kannst du dich unter **Einstellungen**, **Modell** für The Machine selbst anmelden. Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten erhältst. Das gilt für Antworten, Fragen in „Suchen und Hilfe“ und Änderungen an Entwürfen. Die Nutzung wird wie bisher auf deinen ChatGPT-Tarif angerechnet. Das funktioniert nur mit ChatGPT Go, Plus, Pro oder Business, nicht mit einem kostenlosen Tarif.

Wenn deine Machine bereits deinen ChatGPT-Tarif nutzt, wirst du eventuell mit einer Karte unter **Aufgaben** gebeten, dich noch einmal anzumelden. Bis dahin funktioniert alles wie bisher. Mit **Später** blendest du die Karte für eine Woche aus. Das geht ein paar Mal. Die Schaltfläche bleibt unter **Einstellungen**, **Modell** verfügbar.

Nach der Anmeldung wechselt deine Machine automatisch zu ChatGPT. Wenn dein Tarif kein Modell enthält, das du ausgewählt hast, oder deine Familie deiner Machine Fragen stellt, bleibt alles beim Alten. Unter **Einstellungen**, **Modell** steht, warum.

Falls ChatGPT deine Anmeldung beendet, funktioniert deine Machine wieder wie zuvor und bittet dich, dich erneut anzumelden.

Unter **Auch für Aufgaben, die sie selbst erledigt** legst du fest, ob auch Überprüfungen, Briefings und Entwürfe diese Anmeldung verwenden.

Deine Frage und die Nachrichten, die für die Antwort nötig sind, werden an OpenAI gesendet. Wenn du die Funktion aktiviert hast, werden auch die Inhalte, die für Überprüfungen, Briefings und Entwürfe gelesen werden, an OpenAI gesendet. Eine Frage, die jemand aus deiner Familie stellt, verwendet diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Website. In der App von The Machine auf deinem Handy oder Computer sowie auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie unter **Einstellungen**, **Modell** ein.

Die Anmeldung wird auf dem Computer oder Server gespeichert, auf dem deine Machine läuft, und nirgendwo sonst. Sobald du angemeldet bist, kannst du den Status auf jedem Gerät sehen und dich abmelden.

Für einen ChatGPT Business-Tarif muss zuerst eine Einstellung geändert werden: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Zulässig**. Bis dahin weist ChatGPT darauf hin, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Mit **Notiz für sie kopieren** kannst du den passenden Text zum Versenden kopieren. Melde dich danach erneut an.

Nach der Anmeldung kannst du unter **Auch für Aufgaben, die sie selbst erledigt** noch eine zweite Einstellung aktivieren. Sie ist zunächst ausgeschaltet und gilt für Überprüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten werden an OpenAI gesendet.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, welche deiner Apps die Nutzung verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung bei ChatGPT, auch auf deinem Computer. Deine anderen ChatGPT-Anmeldungen bleiben unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Es werden nur die Modelle und Stufen angezeigt, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste verfügbar ist, kann deine Machine sie zur Modellauswahl hinzufügen. Sie prüft täglich sowie nach einer Aktualisierung oder Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernt hast, bleibt entfernt. Included AI verwendet eigene Modelle.

Mehr Nachdenken führt bei schwierigen Fragen zu besseren Antworten, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** zieht bei besonders schwierigen Fragen zusätzliche Modelle hinzu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle die Einstellung erneut aus, damit der Chat wieder den Einstellungen folgt.

Überprüfungen, dein Profil und im Voraus erstellte Entwürfe verwenden weiterhin jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Damit Platz für deine eigenen Chats bleibt, wird die Arbeit im Hintergrund bei etwa 65 % des 5-Stunden-Limits pausiert. Die Überprüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen ungefähr ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Arbeit im Hintergrund das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Falls die Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Arbeit im Hintergrund weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir gewählte Modell eingestellt.

Wenn du dich mit ChatGPT anmeldest und OpenClaw älter als 2026.11.10 ist, verwendet die Arbeit im Hintergrund GPT-6.1 Sol statt GPT-6.2 Sol, sofern das möglich ist. Bei dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Tarif.

Vor einer Überprüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit brauchen. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Überprüfungen weniger von deinem Tarif. Die Nachrichten bleiben weiterhin durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer überprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch verfügbare Resets hat, wird unter „Aufgaben“ ein kurzer Hinweis angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Der Hinweis zeigt, wie viel du verbraucht hast und wie viele Resets noch verfügbar sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet den Hinweis bis zum nächsten Zurücksetzen des jeweiligen Limits aus. Ohne verfügbare Resets wird nichts angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, so wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird anschließend dort fortgesetzt, wo sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets enthält, setzt **Einen Reset nutzen** die Limits zurück. Bei einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Überprüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben für einen API-Schlüssel aufgebraucht ist, lade es beim Anbieter auf. Die erste Überprüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel einem kostenlosen Gemini-Schlüssel, gilt das Limit als erreicht, wenn der Anbieter die Anfragen wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Abwarten ändert daran nichts. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht ausführen kann, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an sein Limit, wie es bei Schlüsseln aus kostenlosen Tarifen häufig passiert.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Fingertipp zu Included.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch gestartet wird, erscheint unter „Aufgaben“ der Hinweis: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Überprüfung. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, in dem du einen neuen Schlüssel einfügen kannst. Mit **Included AI verwenden** wechselst du mit einem Fingertipp zu Included. Sobald der neue Schlüssel auf einen kurzen Test antwortet, startet die erste Überprüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Unter **KI** steht dann außerdem: „Deine Anmeldung funktioniert. Das Limit wird um 16:30 Uhr zurückgesetzt.“ Wegen eines Limits musst du dich nicht erneut anmelden.

Nachdem du dich wieder bei ChatGPT oder Claude angemeldet hast, testet **KI** die Verbindung mit einer kurzen Frage. Dort steht dann „Es funktioniert“ oder der Grund, warum es nicht klappt. Nach einer ChatGPT-Anmeldung startet deine Machine zuerst neu. Das dauert etwa eine Minute.

Dein eigenes Modell bleibt das Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 Uhr zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, gilt wieder das bisherige Limit.

Wenn dein monatliches Included-Kontingent aufgebraucht ist und du auch bei ChatGPT oder Claude angemeldet bist, übernimmt dieser Dienst die Arbeit bis zum Beginn des neuen Monats. Oben im Dashboard steht das, zum Beispiel: „Included AI ist bis zum 1. Jan. aufgebraucht. Bis dahin erledigt dein ChatGPT die Arbeit.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du diese Nutzung dauerhaft, auch in den folgenden Monaten. Du kannst sie unter „Einstellungen“, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch bei deiner KI das Limit erreicht ist, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Zurücksetzung am 1. Jan.“ Der Hinweis kann ein oder zwei Minuten später erscheinen.

## Mit Ersatzmodell

Wenn deine Machine ein Ersatzmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit muss dann nicht warten. Oben im Dashboard steht: „ChatGPT-Limit erreicht. Das Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht reagiert, wird die Aufgabe mit einem von dir eingerichteten, funktionierenden Ersatzmodell fortgesetzt, selbst wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ersatzmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder unter dem Modell **KI wechseln** auswählen. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
