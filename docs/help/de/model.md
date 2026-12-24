---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
Unter **Einstellungen** und **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Infos findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Included AI erfordert keine Anmeldung und verwendet kleinere Modelle, die für den Alltag gut geeignet sind: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included AI läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Nutzungslimit zurückgesetzt wird.

Der Balken ist voll, wenn für den Rest des Monats nicht mehr genug Nutzung übrig ist, um die nächste Anfrage zu bearbeiten.

Mit Included AI werden weniger Aufgaben vorab als Entwürfe erstellt. So wird die Nutzung so verteilt, dass das Monatslimit nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zu „Deine KI“, wo du dich anmeldest. Solange noch kein eigenes Modell verbunden ist, wird das unter **KI** angezeigt und Included AI läuft weiter. Wenn die monatliche Nutzung von Included AI aufgebraucht ist und du noch keine eigene KI hast, wird dort auch **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included AI wechselst, sobald das Limit deines eigenen Tarifs erreicht ist, kann die Arbeit sofort weitergehen: Die Nutzungslimits deines Tarifs gelten nicht für Included AI.

Dein eigenes Modell wird erst verwendet, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included AI weiter und unter **KI** wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein Nutzungslimit für diese KI ist erreicht.“ Über **Erneut versuchen** kannst du es noch einmal mit deiner eigenen KI versuchen.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Über **Erneut anmelden** gelangst du zu „Deine KI“. Mit **Included AI verwenden** kann die Arbeit sofort weitergehen.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy, Telegram und E-Mail, entsprechend deinen Einstellungen. Bist du auch drei Tage später noch abgemeldet, erhältst du eine weitere E-Mail mit der Anzahl der ausstehenden Nachrichten. Über **Erneut anmelden** kannst du die Hintergrundarbeit wieder starten. Derselbe Hinweis gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Verlängerung erfolgt frühzeitig zu einem ruhigen Zeitpunkt und nie, während etwas ausgeführt wird. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Sobald die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, wird die Hintergrundarbeit angehalten. Über **Erneut anmelden** kannst du das mit einem Schritt beheben. Die Arbeit geht dann sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden: Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Direkt zu ChatGPT

Auf einem Computer, der dir gehört, kann deine Machine unter **Einstellungen** und **Modell** die Option **Mit ChatGPT fortfahren** anbieten. Sie ist vorerst deaktiviert (`chatgpt_own_sign_in` in config.json). Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten erhältst. Das gilt für Antworten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher wird die Nutzung deinem ChatGPT-Tarif angerechnet.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Eine Frage, die jemand aus deiner Family stellt, verwendet diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnen lässt. Kopiere ihre Adresse und füge sie unter **Einstellungen** und **Modell** ein.

Deine Machine speichert die Anmeldung nur auf ihrem eigenen Computer. Sobald du angemeldet bist, kannst du sie auf jedem Gerät sehen und dich abmelden.

Für einen ChatGPT Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Erlaubt**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Über **Notiz für sie kopieren** kannst du den passenden Text kopieren und weiterleiten. Drücke anschließend erneut auf **Mit ChatGPT fortfahren**.

Sobald du angemeldet bist, ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option, die zunächst deaktiviert ist. Sie gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür nötigen Nachrichten gehen an OpenAI.

Über **Nutzung verwalten** öffnest du die Einstellungen von ChatGPT. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede App ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Über **Abmelden** meldest du dich dort und auf deinem Computer ab. Deine anderen ChatGPT-Anmeldungen bleiben unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stärke des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie der Auswahlliste hinzufügen. Sie prüft täglich sowie nach einer Aktualisierung oder Anmeldung, ob es neue Versionen gibt. Dein aktuelles Modell bleibt ausgewählt und ein von dir entferntes Modell bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Intensiveres Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt bei den schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine beginnt mit **Wenig Nachdenken**. Damit erzielst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du das nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle die Einstellung aus, um wieder den Einstellungen zu folgen.

Für Prüfungen, dein Profil und vorab vorbereitete Entwürfe wird weiterhin das jeweils eigene Modell verwendet.

## Nutzungslimits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie wird bei etwa 65 % des 5-Stunden-Limits angehalten. Neue Nachrichten werden bis etwa 90 % des Wochenlimits weiter überprüft. Andere Aufgaben verbrauchen ungefähr ein Siebtel des Wochenlimits pro Tag. Bei einer Anmeldung ohne Nutzungslimits, zum Beispiel mit einem API-Schlüssel, wird die Arbeit nie angehalten.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell aus deiner Liste, das vom selben Anbieter stammt. Wenn deine Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin und auch dann, wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir gewählte Modell aktiv.

Wenn du mit einem ChatGPT-Konto angemeldet bist und OpenClaw älter als 2026.11.10 ist, verwendet die Hintergrundarbeit, sofern möglich, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, bei denen eindeutig nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Nutzungslimit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Wenn du keine Resets mehr hast, wird nichts Neues angezeigt.

Auf einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Dadurch öffnest du den Codex-Schritt auf deiner Einrichtungsseite, wo du dich mit einem Code anmeldest, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Nutzungslimit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Wenn auf einer gehosteten Machine Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Sobald das Limit zurückgesetzt wird, beginnt die erste Prüfung automatisch. Wenn das Konto zu einem API-Schlüssel keine Credits mehr hat, füge beim Anbieter Credits hinzu. Die erste Prüfung beginnt dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen den Versuchen jeweils eine halbe Stunde.

Die Nutzungslimits kostenloser Tarife sind für deine Machine zu niedrig. Abwarten ändert daran nichts. Wenn ein Schlüssel eines kostenlosen Tarifs oder ein Gemini-Schlüssel, der einen kurzen Test nicht schafft, an sein Limit stößt, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Nutzungslimits, wie es bei Schlüsseln kostenloser Tarife vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** kannst du mit einem Schritt wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder OpenClaw noch startet, wird unter „Aufgaben“ angezeigt: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung dafür ablehnt, bevor du zum ersten Mal nachsiehst, wartet die erste Prüfung. Das kann zum Beispiel passieren, wenn der Schlüssel gelöscht wurde. Unter **Braucht dich** wird angezeigt: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe deine Credits, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Schritt wechseln. Sobald der neue Schlüssel auf einen kurzen Test antwortet, beginnt die erste Prüfung automatisch.

Bei anderen Nutzungslimits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Nutzungslimit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Nutzungslimit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald die monatliche Nutzung von Included AI aufgebraucht ist, wird das Limit wie zuvor abgewartet.

Wenn die monatliche Nutzung von Included AI aufgebraucht ist und du auch bei ChatGPT oder Claude angemeldet bist, übernimmt dieses Modell die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Die Nutzung von Included AI ist bis zum 1. Januar aufgebraucht. Bis dahin übernimmt ChatGPT die Arbeit.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur dann, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Das gilt auch in den folgenden Monaten. Du kannst es unter **Einstellungen** und **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deren Limit erreicht ist, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Zurücksetzen am 1. Januar.“

## Mit einem Ersatzmodell

Wenn deine Machine ein Ersatzmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Nutzungslimit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Nutzungslimit erreicht. Das Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder angehalten.

Wenn der KI-Dienst für eine Aufgabe überlastet ist oder kurz nicht antwortet, wird die Aufgabe mit einem funktionierenden Ersatzmodell fortgesetzt, das du eingerichtet hast. Das gilt auch dann, wenn sie bereits begonnen hat, Werkzeuge zu verwenden. Wenn kein Ersatzmodell funktioniert, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird vom restlichen The Machine verwendet. Auf einer gehosteten Machine änderst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Infos unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
