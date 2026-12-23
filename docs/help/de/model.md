---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: bb980f6589511ca1
---
**Einstellungen** > **Modell** zeigt dir, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat schon verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken zeigt den vollen Verbrauch an, sobald für die restliche Zeit des Monats nicht mehr genug für die nächste Anfrage übrig ist.

Mit Included werden weniger Aufgaben vorab als Entwurf erstellt. Das Tempo ist so abgestimmt, dass dein Monatskontingent nie aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** öffnest du den Bereich „Deine KI“ in deinem Konto, in dem du dich anmelden kannst. Solange du noch kein eigenes Modell verbunden hast, läuft Included weiter. Ist dein monatliches Included-Kontingent aufgebraucht, erscheint dort ebenfalls **Eigenes Modell verbinden**. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Das Nutzungslimit deiner KI ist erreicht.“ Mit **Erneut versuchen** fragst du noch einmal dein eigenes Modell ab.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, steht das oben unter **Aufgaben**. Über **Erneut anmelden** öffnest du „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Bei einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, zeigt **Braucht dich** einen Hinweis an. Während deiner Arbeitszeiten informiert dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann bekommst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Hintergrundarbeit wieder an. Derselbe Hinweis gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbstständig verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Verlängerung erfolgt frühzeitig und zu einem ruhigen Zeitpunkt, nie während gerade etwas ausgeführt wird. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem, und das Team wird darüber informiert.

Bei einer gehosteten Machine hält eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher zeigt **Braucht dich** einen Hinweis an, und du bekommst eine E-Mail. Sobald die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und auch die E-Mail, falls sie noch nicht verschickt wurde. Bis du dich erneut anmeldest, pausiert die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt, und die Arbeit läuft sofort wieder an.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Direkt zu ChatGPT

Auf einem eigenen Computer kann deine Machine unter **Einstellungen** > **Modell** die Option **Mit ChatGPT fortfahren** anbieten (derzeit deaktiviert, `chatgpt_own_sign_in` in config.json). Deine Anfrage geht dann direkt an ChatGPT, damit du schneller Antworten erhältst: auf Nachrichten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher wird das deinem ChatGPT-Tarif angerechnet.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Eine Frage, die jemand aus deiner Family stellt, verwendet diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer sowie auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie unter **Einstellungen** > **Modell** ein.

Deine Machine speichert die Anmeldung nur auf ihrem eigenen Computer. Sobald du angemeldet bist, kannst du sie auf jedem Gerät sehen und dich abmelden.

Für einen ChatGPT Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Administrator öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **Use ChatGPT plan** auf **Allowed**. Bis dahin zeigt ChatGPT an, dass deine Organisation den Zugriff beschränkt. Bist du nicht der Administrator? Über **Notiz für sie kopieren** kannst du den passenden Text kopieren. Drücke danach noch einmal **Mit ChatGPT fortfahren**.

Nach der Anmeldung kannst du mit **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option aktivieren. Sie ist zunächst ausgeschaltet und gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten gehen an OpenAI.

Über **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten diese Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** meldest du dich dort und auf deinem Computer ab. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neue Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung, ob es Neuerungen gibt. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernt hast, bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Mit mehr Nachdenken werden schwierige Fragen besser beantwortet. Die Antworten brauchen aber länger und verbrauchen mehr von deinem Tarif. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle erneut die Option aus den Einstellungen, wenn der Chat den Einstellungen folgen soll.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei ungefähr 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben beanspruchen ungefähr ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell desselben Anbieters aus deiner Liste. Ist kein Sol-Modell in der Liste, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin und auch dann, wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ausweichmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Bei einer ChatGPT-Anmeldung und OpenClaw-Versionen vor 2026.11.10 verwendet die Hintergrundarbeit, sofern zulässig, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, bei denen eindeutig nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben weiterhin durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, erscheint unter Aufgaben eine kurze Meldung, sobald die Hintergrundarbeit langsamer wird: bei ungefähr 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht wurde und wie viele Resets übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin werden unter Aufgaben und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird danach an derselben Stelle fortgesetzt. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, zeigt Aufgaben das an. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel keine Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel einem kostenlosen Gemini-Schlüssel, gilt das Konto als limitiert, wenn der Anbieter wiederholt Anfragen ablehnt. In diesem Fall wartet die Arbeit zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Warten hilft dabei nicht. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht ausführen kann, sein Limit erreicht, zeigt **Braucht dich** „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln aus kostenlosen Tarifen vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, und mit **Included AI verwenden** wechselst du mit einem Tastendruck.

Wenn deine KI nicht rechtzeitig auf ihren kurzen Test antwortet oder OpenClaw noch startet, steht unter Aufgaben: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Lehnt dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung dafür ab, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. **Braucht dich** zeigt dann „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, in dem du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Tastendruck. Sobald der neue Schlüssel auf einen kurzen Test antwortet, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, einmal nach Erreichen des Limits: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung erscheint auch auf der KI-Seite deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 Uhr zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum nächsten Monat. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit für Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen** > **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ausweichmodell

Wenn für deine Machine ein Ausweichmodell mit einem anderen Tarif oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurz nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast. Das gilt auch dann, wenn die Aufgabe bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ausweichmodell, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem gewohnten Modell.

## Hauptmodell ändern

Das Hauptmodell verwenden die übrigen Funktionen von The Machine. Bei einer gehosteten Machine änderst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
