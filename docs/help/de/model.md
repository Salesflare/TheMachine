---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile zu jedem Modell steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig: Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Infos findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene KI

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included musst du dich nicht anmelden. Es verwendet kleinere Modelle, die sich für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken an, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, wenn das restliche Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben im Voraus als Entwurf vorbereitet. Das Tempo ist so abgestimmt, dass das Monatskontingent nie aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmelden kannst. Solange kein eigenes Modell verbunden ist, steht das unter **KI** und Included läuft weiter. Wenn dein monatliches Included-Kontingent aufgebraucht ist und du noch keine eigene KI hast, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Tarifs erreicht hast, kann die Arbeit sofort weitergehen: Für Included gelten die Limits deines Tarifs nicht.

Deine eigene KI wird erst verwendet, sobald sie auf eine Testnachricht antwortet. Falls sie das nicht tut, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Nutzungslimit ist erreicht.“ Mit **Erneut versuchen** wird noch einmal deine eigene KI angefragt.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Mit **Erneut anmelden** öffnest du „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Klick weitergehen.

Bei einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, zeigt **Braucht dich** das an. Falls du auf dieser Machine bereits Included AI verwendet hast, übernimmt sie die Aufgaben, bis du dich wieder anmeldest.

Während der Arbeitszeiten benachrichtigt dich deine Machine einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder an. Der gleiche Hinweis gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Erneuerung erfolgt frühzeitig und in einem ruhigen Moment, nie während etwas ausgeführt wird. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem und das Team wird darüber informiert.

Bei einer gehosteten Machine läuft eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` endet sie etwa vier Wochen nach deiner Anmeldung. Drei Tage vorher weist **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Mitteilung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit. Mit **Erneut anmelden** ist das Problem mit einem Schritt behoben, und die Arbeit läuft sofort weiter.

Ein persönlicher ChatGPT- oder Claude-Tarif kann deine Chats standardmäßig zum Trainieren verwenden: Mit **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. **Erledigt** blendet den Hinweis aus.

## Direkt zu ChatGPT

Mit einem ChatGPT-Tarif kannst du dich unter **Einstellungen**, **Modell** für The Machine selbst anmelden. Deine Anfragen gehen dann direkt an ChatGPT und werden schneller beantwortet. Das gilt für Antworten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an einem Entwurf. Die Nutzung wird wie bisher auf deinen ChatGPT-Tarif angerechnet. Nur mit ChatGPT Go, Plus, Pro oder Business.

Wenn deine Machine bereits mit deinem ChatGPT-Tarif arbeitet, kann unter **Aufgaben** eine Karte erscheinen, die dich auffordert, dich noch einmal anzumelden. Bis dahin funktioniert alles wie bisher. Mit **Später** blendest du die Karte für eine Woche aus. Das geht einige Male. Die Schaltfläche bleibt unter **Einstellungen**, **Modell**.

Nach der Anmeldung stellt deine Machine selbstständig um. Wenn dein Tarif kein von dir ausgewähltes Modell enthält oder deine Familie deiner Machine Fragen stellt, bleibt alles wie bisher. Unter **Einstellungen**, **Modell** wird der Grund angezeigt.

Falls ChatGPT die Anmeldung beendet, arbeitet deine Machine wieder wie zuvor und fordert dich auf, dich erneut anzumelden.

Unter **Auch für Aufgaben, die sie selbst erledigt** wählst du aus, ob auch Besprechungen, Briefings und Entwürfe diese Anmeldung verwenden.

Deine Frage und die für die Antwort nötigen Nachrichten werden an OpenAI gesendet. Wenn die Option aktiviert ist, werden auch die Inhalte, die für Besprechungen, Briefings und Entwürfe gelesen werden, an OpenAI gesendet. Eine Frage von jemandem aus deiner Familie verwendet diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Website. In der App von The Machine auf deinem Handy oder Computer sowie auf dem Computer, auf dem deine Machine läuft, bist du danach automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie unter **Einstellungen**, **Modell** ein.

Die Anmeldung wird nur auf dem Computer oder Server gespeichert, auf dem deine Machine läuft, und sonst nirgends. Nach der Anmeldung kannst du sie von jedem Gerät aus einsehen und dich abmelden.

Für einen ChatGPT Business-Tarif muss zuerst eine Einstellung geändert werden: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Erlaubt**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff beschränkt. Bist du nicht der Admin? Unter **Notiz für sie kopieren** findest du einen Text zum Weiterleiten. Melde dich danach erneut an.

Nach deiner Anmeldung ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option, die zunächst deaktiviert ist. Sie gilt für Besprechungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür nötigen Nachrichten werden an OpenAI gesendet.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede App ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt bestehen.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung bietet.

Wenn eine neuere Version eines Modells aus deiner Liste verfügbar ist, kann deine Machine sie zur Auswahl hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein entferntes Modell bleibt entfernt. Included AI verwendet eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Sehr intensives Nachdenken** setzt Hilfsmodelle für besonders schwierige Fragen ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle die Einstellung aus, um wieder den Einstellungen zu folgen.

Prüfungen, dein Profil und im Voraus vorbereitete Entwürfe verwenden jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon verbraucht wurde und wann die jeweiligen Limits zurückgesetzt werden. Das reine Nachsehen verbraucht nichts von deinem Tarif.

## Freiraum für deine eigenen Chats

Hintergrundaufgaben lassen Freiraum für deine eigenen Chats. Sie werden bei etwa 65 % des 5-Stunden-Limits pausiert. Neue Nachrichten werden bis etwa 90 % des Wochenlimits geprüft. Andere Aufgaben verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Wenn deine Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol entfernst, wird für die Hintergrundarbeit weiterhin dein Hauptmodell verwendet. Astra wird nicht als Ausweichmodell für Hintergrundaufgaben verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Bei einer ChatGPT-Anmeldung und OpenClaw ab Version 2026.11.10 verwendet die Hintergrundarbeit, sofern möglich, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht daher mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, bei denen eindeutig nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Inhalte lassen sich weiterhin durchsuchen. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald sich die Hintergrundarbeit verlangsamt: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel verbraucht wurde und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet die Meldung bis zum nächsten Reset dieses Limits aus. Ohne Resets wird nichts Neues angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben auf dem Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird anschließend dort fortgesetzt, wo sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Bei einer gehosteten Machine ohne angemeldetes Codex öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. In allen anderen Fällen öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Kontos aufgebraucht ist, füge beim Anbieter Guthaben hinzu. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne einsehbare Nutzungslimits, etwa einem kostenlosen Gemini-Schlüssel, gilt das Konto als limitiert, wenn der Anbieter Anfragen wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen eine halbe Stunde.

Die Limits eines kostenlosen Schlüssels sind für deine Machine zu niedrig. Warten hilft hier nicht. Wenn ein kostenloser Schlüssel oder ein Gemini-Schlüssel, der einen kurzen Test nicht schafft, sein Limit erreicht, meldet **Braucht dich**: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei kostenlosen Schlüsseln üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** kannst du mit einem Klick umstellen.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch startet, steht unter „Aufgaben“: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Klick umstellen. Sobald der neue Schlüssel auf einen kurzen Test antwortet, startet die erste Prüfung automatisch.

Bei anderen Limits fragt dich eine gehostete Machine mit Included AI, sobald das Limit erreicht ist: „Dein ChatGPT-Limit ist erreicht. Bis zum Reset mit Included AI weitermachen?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Auf dem Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Reset übernimmt dein eigenes Modell wieder automatisch. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn das monatliche Kontingent von Included AI aufgebraucht ist und du außerdem bei ChatGPT oder Claude angemeldet bist, übernimmt dieser Dienst die Arbeit bis zum neuen Monat. Oben auf dem Dashboard steht dann zum Beispiel: „Included AI ist bis zum 1. Januar aufgebraucht. Bis dahin übernimmt dein ChatGPT.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Diese Einstellung gilt auch in den folgenden Monaten. Du kannst sie unter **Einstellungen**, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch bei deiner KI das Limit erreicht ist, wartet die Arbeit. Oben auf dem Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Es wird am 1. Januar zurückgesetzt.“

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell bei einem anderen Tarif oder Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben auf dem Dashboard steht: „ChatGPT-Limit erreicht. Das Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, werden die Aufgaben wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem eingerichteten, funktionierenden Ausweichmodell fortgesetzt, auch wenn sie bereits Werkzeuge verwendet hat. Gibt es kein funktionierendes Ausweichmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit dem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder über **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Infos unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Leitfaden zu Modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
