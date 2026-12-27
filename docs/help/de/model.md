---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. Neben jedem Modell steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, etwa Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included AI musst du dich nicht anmelden. Dabei kommen kleinere Modelle zum Einsatz, die sich für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Mit deiner eigenen KI nutzt du die leistungsstärkeren Modelle deines Tarifs. Unter **KI** siehst du, welches Modell gerade arbeitet. Während Included AI läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, wenn das restliche Kontingent für diesen Monat nicht mehr für die nächste Anfrage reicht.

Mit Included AI werden weniger Aufgaben vorab als Entwurf erstellt. So wird das Monatskontingent nicht aufgebraucht.

Mit **Deine eigene** verwendest du deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** gelangst du in deinem Konto zum Bereich „Deine KI“, wo du dich anmelden kannst. Solange du noch kein eigenes Modell verbunden hast, steht das unter **KI**, und Included AI läuft weiter. Wenn das Monatskontingent von Included AI aufgebraucht ist und du noch keine eigene KI hast, wird auch **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included AI wechselst, nachdem das Limit deines eigenen Tarifs erreicht ist, können Aufgaben sofort weiterlaufen. Die Limits deines Tarifs gelten nicht für Included AI.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included AI weiter und unter **KI** siehst du den Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** kannst du deine eigene KI noch einmal testen.

Wenn eine gehostete Machine keine funktionierende KI hat, etwa weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt. Mit **Erneut anmelden** meldest du dich direkt dort an. Mit **Included AI verwenden** können die Aufgaben sofort weiterlaufen.

Auf einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wirst du mit **Braucht dich** darauf hingewiesen. Wenn du auf dieser Machine bereits Included AI verwendet hast, übernimmt sie die Aufgaben, bis du dich wieder anmeldest.

Während der Arbeitszeiten informiert dich deine Machine einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann bekommst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. **Erneut anmelden** öffnet das Dashboard mit der vorbereiteten Anmeldung und setzt die Hintergrundaufgaben fort. Der gleiche Hinweis gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht dort **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas läuft. Wenn dort steht, dass es nicht funktioniert oder immer wieder fehlschlägt, kannst du dich weiterhin anmelden. Das Team wird darüber informiert.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie ungefähr vier Wochen nach der Anmeldung ab. Drei Tage vorher wirst du mit **Braucht dich** darauf hingewiesen und erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, bekommst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich wieder anmeldest, warten die Hintergrundaufgaben.

Bei **Erneut anmelden** gehst du Schritt für Schritt vor: zuerst **Claude öffnen**, dann den angezeigten Code einfügen. Deine Machine stellt Claude eine kurze Frage und sagt dir, ob alles funktioniert. Wenn du mittendrin abbrichst oder der Code abgelehnt wird, bleibt deine bisherige Anmeldung unverändert.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden. **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du den Hinweis aus.

## Direkt mit ChatGPT

Mit einem ChatGPT-Tarif kannst du dich unter **Einstellungen** > **Modell** auch für The Machine selbst anmelden. Deine Anfragen gehen dann direkt an ChatGPT und werden schneller beantwortet. Das gilt für Antworten, Fragen in „Suchen“ und „Hilfe“ sowie Änderungen an Entwürfen. Wie bisher wird die Nutzung auf deinen ChatGPT-Tarif angerechnet. Diese Option gibt es nur mit ChatGPT Go, Plus, Pro oder Business, nicht mit einem kostenlosen Tarif.

Wenn deine Machine bereits mit deinem ChatGPT-Tarif arbeitet, kann unter **Aufgaben** eine Karte erscheinen, auf der du gebeten wirst, dich noch einmal anzumelden. Bis dahin funktioniert alles wie bisher. Mit **Später** blendest du die Karte für eine Woche aus. Das geht ein paar Mal. Die Schaltfläche bleibt unter **Einstellungen** > **Modell** verfügbar.

Nach der Anmeldung wechselt deine Machine automatisch. Wenn dein Tarif kein Modell enthält, das du ausgewählt hast, oder deine Familie deiner Machine Fragen stellt, bleibt alles wie bisher. Unter **Einstellungen** > **Modell** wird dir der Grund angezeigt.

Wenn ChatGPT die Anmeldung beendet, funktioniert deine Machine wieder wie zuvor und bittet dich, dich erneut anzumelden.

Unter **Auch für Aufgaben, die sie selbst erledigt** legst du fest, ob auch Prüfungen, Briefings und Entwürfe diese Anmeldung verwenden.

Deine Frage und die Nachrichten, die für die Antwort nötig sind, werden an OpenAI gesendet. Wenn die Option aktiviert ist, werden auch die Inhalte gesendet, die deine Machine für Prüfungen, Briefings und Entwürfe liest. Eine Frage, die jemand aus deiner Familie stellt, verwendet diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, kehrst du automatisch angemeldet zurück. In einem anderen Browser musst du am Ende eine Adresse kopieren: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie in das Fenster ein, das darauf wartet. Hast du es geschlossen? Mit **Anzeigen** unter **Einstellungen** > **Modell** kannst du es wieder öffnen.

Die Anmeldung wird nur auf dem Computer oder Server gespeichert, auf dem deine Machine läuft, und sonst nirgendwo. Nach der Anmeldung kannst du sie auf jedem Gerät sehen und dich abmelden.

Für einen ChatGPT Business-Tarif ist zuerst eine Einstellung nötig: Ein globaler Administrator öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **Use ChatGPT plan** auf **Allowed**. Bis dahin sagt ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Administrator? Mit **Notiz für sie kopieren** kannst du den passenden Text kopieren und verschicken. Melde dich danach erneut an.

Nach der Anmeldung ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option. Sie ist zunächst ausgeschaltet und gilt für Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten werden an OpenAI gesendet.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die bei deiner Anmeldung verfügbar sind.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahl hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung, ob es neue Versionen gibt. Dein aktuelles Modell bleibt ausgewählt, und ein von dir entferntes Modell bleibt entfernt. Included AI verwendet weiterhin ihre eigenen Modelle.

Mehr Nachdenken sorgt bei schwierigen Fragen für bessere Antworten, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** bezieht bei besonders schwierigen Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Änderungen gelten ab der nächsten Nachricht.

Um die Einstellung nur für einen Chat zu ändern, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle die Einstellung aus, um wieder den Einstellungen zu folgen.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden jeweils ein eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, etwa die 5-Stunden- und Wochenlimits bei ChatGPT oder Claude, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Freiraum für deine eigenen Chats

Hintergrundaufgaben lassen Freiraum für deine eigenen Chats. Bei etwa 65 % des 5-Stunden-Limits werden sie pausiert. Die Prüfung neuer Nachrichten läuft bis ungefähr 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet deine Machine für Hintergrundaufgaben das neueste verfügbare Sol-Modell desselben Anbieters aus deiner Liste. Gibt es dort kein Sol-Modell, fügt deine Machine eines hinzu, sobald sie ein verfügbares findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, laufen Hintergrundaufgaben mit deinem Hauptmodell weiter. Astra wird nicht als Ausweichmodell für Hintergrundaufgaben verwendet. Für deine Chats bleibt das von dir ausgewählte Modell aktiv.

Mit einer ChatGPT-Anmeldung und einer OpenClaw-Version älter als 2026.11.10 verwenden Hintergrundaufgaben, sofern möglich, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht erneut und verbraucht deshalb mehr von deinem Tarif.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit brauchen. So verbrauchen Prüfungen weniger von deinem Tarif. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitsmeldungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets übrig hat, wird unter „Aufgaben“ einmal kurz angezeigt, wenn Hintergrundaufgaben langsamer werden: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Der Hinweis zeigt, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet den Hinweis aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets hast, erscheint kein Hinweis.

Auf einer gehosteten Machine kann deine Machine Resets sehen und nutzen, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit meldest du dich mit einem Code bei Codex an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Aufgaben warten und laufen anschließend dort weiter, wo sie aufgehört haben. Nichts geht verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Auf einer gehosteten Machine, auf der Codex nicht angemeldet ist, meldet **Resets aktivieren** dich zuerst bei Codex an. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt ist. Wenn das Guthaben des Kontos für einen API-Schlüssel aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten von selbst. Bei einem API-Schlüssel ohne einsehbare Nutzungslimits, zum Beispiel einem kostenlosen Gemini-Schlüssel, gilt das Limit als erreicht, wenn der Anbieter ihn wiederholt ablehnt. In diesem Fall warten Aufgaben zwischen Versuchen jeweils eine halbe Stunde.

Die Limits kostenloser API-Schlüssel sind für deine Machine zu niedrig. Abwarten hilft nicht. Wenn ein Schlüssel mit kostenlosen Limits oder ein Gemini-Schlüssel, der einen kurzen Test nicht bestehen kann, sein Limit erreicht, weist **Braucht dich** darauf hin: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei kostenlosen Schlüsseln vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** kannst du mit einem Klick wechseln.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch startet, wird unter „Aufgaben“ angezeigt: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, etwa weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. **Braucht dich** zeigt dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** kannst du mit einem Klick wechseln. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Bis es zurückgesetzt wird, mit Included AI weitermachen?“ Mit **Included AI verwenden** können deine Aufgaben sofort weiterlaufen. Unter **KI** steht außerdem: „Deine Anmeldung funktioniert. Das Limit wird um 16:30 zurückgesetzt.“ Wegen eines Limits musst du dich nicht erneut anmelden.

Nachdem du dich wieder bei ChatGPT oder Claude angemeldet hast, testet **KI** die Anmeldung mit einer kurzen Frage. Es wird angezeigt, ob „Es funktioniert“ oder was nicht stimmt. Nach einer ChatGPT-Anmeldung startet deine Machine zuerst neu. Das dauert etwa eine Minute.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das Monatskontingent von Included AI aufgebraucht ist, gilt das Limit wieder wie zuvor.

Wenn das Monatskontingent von Included AI aufgebraucht ist und du zugleich bei ChatGPT oder Claude angemeldet bist, übernimmt diese KI die Aufgaben bis zum nächsten Monat. Oben im Dashboard steht dann zum Beispiel: „Das Kontingent von Included AI ist bis zum 1. Jan. aufgebraucht. Bis dahin erledigt dein ChatGPT die Aufgaben.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du die Nutzung. Das gilt auch in den folgenden Monaten. Du kannst sie unter **Einstellungen** > **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deine KI ihr Limit erreicht hat, warten die Aufgaben. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit von Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Der Hinweis kann mit ein oder zwei Minuten Verzögerung erscheinen.

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Nichts muss warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, werden Aufgaben wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder vorübergehend nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast, auch wenn bereits Werkzeuge verwendet wurden. Ohne ein funktionierendes Ausweichmodell wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder unter dem Modell auf **KI wechseln** tippen. Wenn du deinen eigenen Computer verwendest, findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modell-Leitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
