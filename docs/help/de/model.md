---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, etwa Claude oder ChatGPT, die du mit deiner Machine verbunden hast, sind davon unabhängig. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. In [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai) erfährst du mehr.

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene KI nutzt die leistungsstärkeren Modelle deines Tarifs. Solange Included aktiv ist, zeigt ein Balken, wie viel du diesen Monat bereits genutzt hast und wann dein Limit zurückgesetzt wird.

Der Balken ist voll, sobald für den Rest des Monats nicht mehr genug Nutzung übrig ist, um die nächste Anfrage zu bearbeiten.

Mit Included werden weniger Aufgaben vorab als Entwürfe vorbereitet. Die Nutzung ist so eingeteilt, dass das Monatslimit nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Konto, in dem du dich anmelden kannst. Solange du noch kein eigenes Modell verbunden hast, steht das unter **KI**, und Included funktioniert weiterhin. Wenn dein monatliches Included-Limit aufgebraucht ist und du noch keine eigene KI hast, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included wechselst, nachdem das Limit deines eigenen Tarifs erreicht ist, können deine Aufgaben sofort weiterlaufen: Die Limits deines Tarifs gelten nicht für Included.

Deine eigene KI übernimmt erst, wenn sie auf eine Testnachricht antwortet. Falls sie das nicht tut, läuft Included weiter, und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein Nutzungslimit für diese KI ist erreicht.“ Mit **Erneut versuchen** wird deine eigene KI noch einmal angefragt.

Wenn bei einer gehosteten Machine keine KI funktioniert, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: **Erneut anmelden** öffnet den Bereich „Deine KI“, und mit **Included AI verwenden** kannst du deine Aufgaben mit einem Klick fortsetzen.

Bei einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** laufen die Aufgaben im Hintergrund wieder an. Derselbe Hinweis gilt auch für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während gerade etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin. Das Team wird darüber informiert.

Bei einer gehosteten Machine hält eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt, und du erhältst eine E-Mail. Sobald die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich wieder anmeldest, pausieren die Aufgaben im Hintergrund. Mit **Erneut anmelden** kannst du das Problem in einem Schritt beheben. Danach laufen die Aufgaben sofort wieder an.

Bei einem privaten ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet die Zeile aus.

## Direkt zu ChatGPT

Auf deinem eigenen Computer kann deine Machine unter **Einstellungen**, **Modell** die Option **Mit ChatGPT fortfahren** anbieten. Sie ist vorerst deaktiviert, `chatgpt_own_sign_in` in config.json. Deine Anfrage geht dann direkt an ChatGPT, damit du schneller Antworten erhältst: Antworten, Fragen in „Suche“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher wird das auf dein ChatGPT-Limit angerechnet.

Deine Frage und die Nachrichten, die für die Antwort nötig sind, werden an OpenAI gesendet. Eine Frage von jemandem in deiner Family verwendet diese Anmeldung nie.

Du meldest dich auf der ChatGPT-Seite an. In der App von The Machine auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie unter **Einstellungen**, **Modell** ein.

Deine Machine speichert die Anmeldung nur auf ihrem eigenen Computer. Sobald du angemeldet bist, kannst du sie sehen und dich von jedem Gerät aus abmelden.

Für einen ChatGPT-Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Zulässig**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Mit **Notiz für sie kopieren** kannst du den Text zum Verschicken kopieren. Drücke danach erneut auf **Mit ChatGPT fortfahren**.

Sobald du angemeldet bist, kannst du mit **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option aktivieren. Sie ist zunächst deaktiviert und gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Die dazugehörigen Nachrichten werden ebenfalls an OpenAI gesendet.

**Nutzung verwalten** öffnet die ChatGPT-Einstellungen. Dort siehst du, wie viel deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten diese Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt davon unberührt.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Nachdenk-Stufe für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einer Aktualisierung oder Anmeldung, ob es neue Versionen gibt. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernst, bleibt entfernt. Included AI verwendet weiterhin eigene Modelle.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt Hilfsmodelle für die schwierigsten Fragen ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Damit erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern willst, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Option aus den Einstellungen, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden jeweils ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Neue Nachrichten werden bis zu etwa 90 % des Wochenlimits geprüft. Für andere Aufgaben wird etwa ein Siebtel des Wochenlimits pro Tag verwendet. Eine Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Arbeit im Hintergrund das neueste geeignete Sol-Modell derselben Anbieterin aus deiner Liste. Falls die Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Arbeit im Hintergrund weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Arbeit im Hintergrund verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Wenn du ChatGPT verwendest und OpenClaw älter als 2026.11.10 ist, wird für die Arbeit im Hintergrund GPT-6.1 Sol statt GPT-6.2 Sol verwendet, sofern es zulässig ist. Bei dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Benachrichtigungen aus, bei denen offensichtlich nichts zu tun ist. Mit ChatGPT ist das GPT-6 Luna, mit Claude Haiku. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben weiterhin durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Tarif noch Resets verfügbar sind, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel verbraucht wurde und wie viele Resets übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach einer Bestätigung zurück. × blendet die Meldung aus, bis das betreffende Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann dort fortgesetzt, wo sie unterbrochen wurde. Es geht nichts verloren. Wenn für deinen ChatGPT-Tarif Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung beginnt automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben für einen API-Schlüssel aufgebraucht ist, lade es bei deinem Anbieter auf. Die erste Prüfung beginnt dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel, dessen Nutzungslimits nicht ausgelesen werden können, etwa einem kostenlosen Gemini-Schlüssel, gilt das Konto als limitiert, wenn der Anbieter ihn wiederholt ablehnt. Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines kostenlosen API-Schlüssels sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein kostenloser API-Schlüssel oder ein Gemini-Schlüssel, der einen kurzen Test nicht bestehen kann, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei kostenlosen Schlüsseln vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, und mit **Included AI verwenden** kannst du mit einem Klick wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch startet, wird unter „Aufgaben“ angezeigt: „Deine KI hat noch nicht geantwortet. In ein paar Minuten wird es erneut versucht.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe das Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, in dem du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Klick wechseln. Sobald der neue Schlüssel einen kurzen Test besteht, beginnt die erste Prüfung automatisch.

Bei anderen Limits fragt dich eine gehostete Machine, die Included AI anbietet, sobald das Limit erreicht ist: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen stattdessen Included AI verwenden?“ Mit **Included AI verwenden** können deine Aufgaben sofort weiterlaufen. Dieselbe Meldung erscheint auch im KI-Schritt deiner Einrichtungsseite.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird, wird Included AI verwendet.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald dein monatliches Included-Limit aufgebraucht ist, gilt das Limit wie zuvor.

Wenn dein Included-AI-Limit für den Monat aufgebraucht ist und du außerdem bei ChatGPT oder Claude angemeldet bist, übernimmt dieses Modell die Aufgaben bis zum Beginn des neuen Monats. Oben im Dashboard steht dann zum Beispiel: „Included AI ist bis zum 1. Januar aufgebraucht. Bis dahin erledigt dein ChatGPT die Aufgaben.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur dann, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** wird das beendet und bleibt auch in den folgenden Monaten so. Du kannst die Option unter **Einstellungen**, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch bei deiner KI das Limit erreicht ist, warten die Aufgaben. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Wird am 1. Januar zurückgesetzt.“

## Mit einem Ersatzmodell

Wenn deine Machine ein Ersatzmodell bei einem anderen Tarif oder Anbieter eingerichtet hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, werden Aufgaben wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ersatzmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits begonnen hat, Werkzeuge zu verwenden. Ohne funktionierendes Ersatzmodell wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem gewohnten Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alle anderen Funktionen von The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI** ändern. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
