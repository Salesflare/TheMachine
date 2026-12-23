---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
Unter **Einstellungen** und **Modell** siehst du, welche KI-Modelle deine Arbeit erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder dein eigenes Modell

Wenn dein gehostetes Konto diese Funktion unterstützt, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included ist keine Anmeldung nötig. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Dein eigenes Modell verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken an, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald vom Monatskontingent nicht mehr genug für die nächste Anfrage übrig ist.

Mit Included werden weniger Aufgaben vorab als Entwurf erstellt. Das Tempo ist so abgestimmt, dass das Monatskontingent nie aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet „Deine KI“ in deinem Konto. Dort kannst du dich anmelden. Bis du ein eigenes Modell verbindest, läuft Included weiter. Wenn das monatliche Included-Kontingent aufgebraucht ist und du noch keine eigene KI verbunden hast, wird **Eigenes Modell verbinden** ebenfalls angezeigt.

Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Tarifs erreicht hast, kann die Arbeit sofort weitergehen. Für Included gelten die Limits deines Tarifs nicht.

Dein eigenes Modell wird erst verwendet, sobald es auf eine Testnachricht antwortet. Wenn es nicht antwortet, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Nutzungslimit ist erreicht.“ Mit **Erneut versuchen** wird dein eigenes Modell noch einmal angefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Mit **Erneut anmelden** öffnest du „Deine KI“. Mit **Included AI verwenden** kannst du die Arbeit mit einem Tippen starten.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol, kostet aber genauso viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das mit **Braucht dich** angezeigt. Während der Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann bekommst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Hintergrundarbeit wieder. Für Anmeldungen bei anderen Modellen gilt derselbe Hinweis.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas ausgeführt wird. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin. Das Team erfährt davon.

Bei einer gehosteten Machine läuft eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird das mit **Braucht dich** angezeigt und du bekommst eine E-Mail. Nach Ablauf bekommst du eine Mitteilung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich erneut anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt und die Arbeit geht sofort weiter.

Bei persönlichen ChatGPT- oder Claude-Tarifen werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Direkt zu ChatGPT

Auf deinem eigenen Computer kann deine Machine unter **Einstellungen** und **Modell** die Option **Mit ChatGPT fortfahren** anzeigen. Sie ist vorerst deaktiviert (`chatgpt_own_sign_in` in config.json). Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten erhältst: auf Nachrichten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher wird die Nutzung deinem ChatGPT-Tarif angerechnet.

Deine Frage und die Nachrichten, die für die Antwort nötig sind, werden an OpenAI gesendet. Fragen, die jemand aus deiner Family stellt, verwenden diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer sowie auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser musst du am Ende eine Adresse kopieren: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie unter **Einstellungen** und **Modell** ein.

Deine Machine speichert die Anmeldung nur auf ihrem eigenen Computer. Sobald du angemeldet bist, kannst du sie auf jedem Gerät sehen und dich abmelden.

Für einen ChatGPT Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Erlaubt**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Unter **Notiz für sie kopieren** findest du einen Text zum Weiterleiten. Drücke danach noch einmal **Mit ChatGPT fortfahren**.

Sobald du angemeldet bist, kannst du zusätzlich **Auch für Aufgaben, die sie selbst erledigt** auswählen. Diese Option ist zunächst deaktiviert. Sie gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die Nachrichten dafür werden an OpenAI gesendet.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine sonstige ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** kannst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe auswählen. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt und ein Modell, das du entfernst, bleibt entfernt. Included AI verwendet eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt für besonders schwierige Fragen zusätzliche Helfer ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** voreingestellt. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Eingabefeld auf das Modell oder die Stufe des Nachdenkens. Wähle wieder die Option aus den Einstellungen, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die Limits jeweils zurückgesetzt werden. Das Anzeigen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten beanspruchen ungefähr ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell desselben Anbieters aus deiner Liste. Wenn die Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ausweichmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 verwendet die Hintergrundarbeit GPT-6.1 Sol statt GPT-6.2 Sol, sofern dies zulässig ist. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht daher mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Aufmerksamkeit brauchen. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitsmeldungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets hast, wird nichts Neues angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und nutzen, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Bei einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel keine Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne abrufbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als eingeschränkt, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels mit kostenlosem Tarif sind für deine Machine zu niedrig. Warten hilft dabei nicht. Wenn ein Schlüssel mit kostenlosem Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht ausführen kann, sein Limit erreicht, wird unter **Braucht dich** „Dein KI-Schlüssel erreicht ständig seine Limits, wie es bei Schlüsseln mit kostenlosen Tarifen vorkommt.“ angezeigt. Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** kannst du mit einem Tippen wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, wird unter „Aufgaben“ „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten noch einmal.“ angezeigt. Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** wird „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“ angezeigt.

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Tippen wechseln. Sobald der neue Schlüssel auf einen kurzen Test antwortet, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Bis es zurückgesetzt wird, mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Danach übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, gilt das Limit wie zuvor.

Wenn das monatliche Kontingent für Included AI aufgebraucht ist und du auch bei ChatGPT oder Claude angemeldet bist, übernimmt dieser Dienst die Arbeit bis zum Beginn des neuen Monats. Oben im Dashboard steht dann zum Beispiel: „Included AI ist bis zum 1. Jan. aufgebraucht. Bis dahin erledigt dein ChatGPT die Arbeit.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur dann, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Die Einstellung bleibt auch in den folgenden Monaten bestehen. Du kannst sie unter **Einstellungen** und **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deren Limit erreicht ist, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit für Included AI ist erreicht. Es wird am 1. Jan. zurückgesetzt.“

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss dann nichts warten. Oben im Dashboard steht „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst für eine Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ausweichmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und [Modelle – Anleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
