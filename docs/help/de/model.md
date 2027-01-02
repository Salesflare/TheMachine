---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
Unter **Einstellungen**, **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt. Wenn dein ChatGPT- oder Claude-Tarif das ausgewählte Modell nicht umfasst, übernimmt das nächstkleinere Modell deines Tarifs die Arbeit. In der Zeile steht dann, welches Modell das ist.

Claude Opus 5.6 erfordert, dass Anthropic deine Daten [mindestens 30 Tage lang](https://support.claude.com/en/articles/15425695) speichert. Wenn deine Organisation das nicht erlaubt, übernimmt Claude Opus 5.5 die Arbeit.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, funktionieren unabhängig davon. Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Siehe [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## **Wähle deine KI**

Auf einer gehosteten Machine wählst du deine KI in einem Fenster aus. **Wähle deine KI**, **KI wechseln** und **Eigenes Modell verbinden** öffnen dasselbe Fenster.

- **Enthaltene KI**: kleinere Modelle, keine Anmeldung nötig. Tippe auf **Übernehmen**.
- **ChatGPT** oder **Claude**: Tippe auf **Anmelden** und folge den Schritten. Bist du schon angemeldet? Tippe auf **Übernehmen**.
- **API-Schlüssel nutzen**: Wähle den Dienst aus, füge den Schlüssel ein und tippe auf **Verbinden**.

Deine Machine stellt der neuen KI zuerst eine kurze Frage. Deine bisherige KI arbeitet weiter, bis die neue antwortet. Antwortet sie nicht, ändert sich nichts und im Fenster steht der Grund. Du kannst das Fenster in der Zwischenzeit schließen. Der Wechsel läuft automatisch weiter.

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included musst du dich nicht anmelden. Es nutzt kleinere Modelle, die sich gut für alltägliche Aufgaben eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene KI nutzt die leistungsstärkeren Modelle deines Tarifs. Unter **KI** siehst du, welches Modell gerade die Arbeit erledigt. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwurf erstellt. Das Tempo ist so abgestimmt, dass das Monatskontingent nicht aufgebraucht wird.

**Deine eigene** nutzt deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** kannst du dich direkt anmelden oder einen API-Schlüssel einfügen. Solange noch keine eigene KI verbunden ist, steht das unter **KI** und die **Enthaltene KI** arbeitet weiter. Wenn dein monatliches Kontingent für die **Enthaltene KI** aufgebraucht ist und du noch keine eigene KI hast, wird dort auch **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included wechselst, nachdem das Limit deines eigenen Tarifs erreicht ist, kann die Arbeit sofort weitergehen. Die Limits deines Tarifs gelten nicht für Included.

Deine eigene KI übernimmt erst, wenn sie eine Testnachricht beantwortet. Wenn das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** wird deine eigene KI noch einmal abgefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Mit **Erneut anmelden** meldest du dich direkt dort an. Mit **Enthaltene KI verwenden** kann die Arbeit mit einem Klick weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell: Es antwortet schneller als GPT-6.1 Sol und kostet gleich viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das mit **Braucht dich** angezeigt. Wenn du zuvor Included AI auf dieser Machine verwendet hast, übernimmt sie die Arbeit, bis du dich wieder anmeldest.

Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. **Erneut anmelden** öffnet das Dashboard mit der vorbereiteten Anmeldung und setzt die Hintergrundarbeit fort. Für die Anmeldungen bei anderen Modellen gilt dieselbe Benachrichtigung.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Sie wird frühzeitig und in einem ruhigen Moment erneuert, nie während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird benachrichtigt.

Bei einer gehosteten Machine ist eine Claude-Anmeldung ungefähr ein Jahr lang gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher weist **Braucht dich** darauf hin und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch die E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit.

Bei **Erneut anmelden** gehst du Schritt für Schritt vor: zuerst **Claude öffnen**, dann den angezeigten Code einfügen. Deine Machine stellt Claude eine kurze Frage und teilt dir mit, ob es funktioniert. Wenn du abbrichst oder der Code abgelehnt wird, bleibt deine vorherige Anmeldung unverändert.

Bei einem persönlichen ChatGPT- oder Claude-Tarif kann das Training mit deinen Chats standardmäßig aktiviert sein: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und **Erledigt** blendet die Zeile aus.

## Wenn OpenClaw einen Teil der Arbeit übernimmt

Das wird auf einigen Machine-Installationen ausprobiert, die Nutzer selbst betreiben. Deine kann es also noch nicht. Wenn OpenClaw eingeschaltet ist, erledigt The Machine ihre Arbeit selbst und OpenClaw hilft mit. Wenn eine Art von Arbeit, etwa Routinen oder das Lesen neuer Nachrichten, zweimal hintereinander fehlschlägt, übernimmt OpenClaw sie einen Tag lang. Unter **Einstellungen**, **Modell** steht dann, um welche Arbeit es geht und wann The Machine es wieder selbst versucht: nach einem Tag oder mit dem nächsten Update.

Ein Nutzungslimit, eine abgelaufene Anmeldung, fehlendes Internet oder dein eigenes **Stoppen** zählt nicht als Fehler. Wenn du `own_loop` in `config.json` selbst ein- oder ausgeschaltet hast, bleibt es bei deiner Einstellung. Siehe [Arbeiten ohne OpenClaw](without-openclaw.md).

## Direkt zu ChatGPT

Mit einem ChatGPT-Tarif kannst du dich unter **Einstellungen**, **Modell** direkt für The Machine anmelden. Deine Anfragen gehen dann direkt an ChatGPT und werden schneller beantwortet: Antworten, Fragen in „Suche“ und „Hilfe“ sowie Änderungen an einem Entwurf. Sie zählen wie bisher zu deinem ChatGPT-Tarif. Das funktioniert nur mit ChatGPT Go, Plus, Pro oder Business, nicht mit einem kostenlosen Tarif.

Wenn deine Machine bereits deinen ChatGPT-Tarif nutzt, kann dich eine Karte unter **Aufgaben** auffordern, dich noch einmal anzumelden. Bis dahin funktioniert alles wie bisher. **Später** blendet die Karte für eine Woche aus. Das kannst du einige Male tun. Die Schaltfläche bleibt unter **Einstellungen**, **Modell** verfügbar.

Nach der Anmeldung wechselt deine Machine automatisch. Wenn dein Tarif ein ausgewähltes Modell nicht umfasst oder deine Familie deiner Machine Fragen stellt, bleibt alles wie bisher. Unter **Einstellungen**, **Modell** steht der Grund.

Wenn ChatGPT die Anmeldung beendet, funktioniert deine Machine wieder wie zuvor und fordert dich auf, dich erneut anzumelden.

Deine Frage und die Nachrichten, die zum Beantworten nötig sind, werden an OpenAI gesendet. Wenn **Auch für Aufgaben, die sie selbst erledigt** eingeschaltet ist, gilt das auch für das, was The Machine für Überprüfungen, Briefings und Entwürfe liest. Eine Frage von jemandem aus deiner Familie wird nie über diese Anmeldung gestellt.

Die Anmeldung erfolgt auf der eigenen Seite von ChatGPT. In der App von The Machine, auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, bist du danach automatisch angemeldet.

Öffne in einem anderen Browser **In der App von The Machine öffnen** und melde dich dort an. Ohne die App meldest du dich direkt dort an: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnen lässt. Kopiere ihre Adresse und füge sie innerhalb von 30 Minuten in das wartende Fenster ein. Wenn mehr Zeit vergangen ist, melde dich noch einmal an, um einen neuen Link zu erhalten. Wenn sich die App nicht öffnet, zeigt das Fenster diese Schritte von selbst an.

Hast du das Fenster geschlossen? Unter **Einstellungen**, **Modell** kannst du es mit **Anzeigen** wieder öffnen.

Die Anmeldung wird ausschließlich auf dem Computer oder Server gespeichert, auf dem deine Machine läuft. Sobald du angemeldet bist, kannst du sie auf jedem Gerät sehen und dich abmelden.

Bei einem ChatGPT-Business-Tarif muss zuerst eine Einstellung geändert werden: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **Use ChatGPT plan** auf **Allowed**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Unter **Notiz für sie kopieren** findest du den Text zum Weiterleiten. Melde dich anschließend wieder an.

Nach der Anmeldung ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option, die zunächst ausgeschaltet ist. Sie gilt für Überprüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten werden an OpenAI gesendet.

**Nutzung verwalten** öffnet die Einstellungen von ChatGPT. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie der Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernst, bleibt entfernt. Included AI behält ihre eigenen Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt für die schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Bei einer neuen Machine ist **Wenig Nachdenken** ausgewählt: Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du das nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Stufe des Nachdenkens. Wähle die Option aus den Einstellungen erneut aus, damit die Einstellungen gelten.

Überprüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die jeweiligen Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Überprüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Für andere Aufgaben wird täglich ungefähr ein Siebtel des Wochenlimits verbraucht. Bei einer Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste geeignete Sol-Modell desselben Anbieters aus deiner Liste. Ist kein Sol-Modell in der Liste, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ausweichmodell für die Hintergrundarbeit verwendet. In deinen Chats bleibt das von dir gewählte Modell aktiv.

Wenn du mit einer ChatGPT-Anmeldung OpenClaw verwendest, das älter als 2026.11.10 ist, nutzt die Hintergrundarbeit, sofern verfügbar, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Tarif.

Vor einer Überprüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Benachrichtigungen aus, die eindeutig keine Aufmerksamkeit erfordern. So verbrauchen Überprüfungen weniger von deinem Tarif. Diese Nachrichten lassen sich weiterhin durchsuchen. Nachrichten von einer Person, eine Rechnung, eine Sicherheitswarnung oder ein Anmeldecode werden immer überprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter „Aufgaben“ einmal eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Darin steht, wie viel verbraucht wurde und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** setzt du die Limits nach deiner Bestätigung zurück. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn du keine Resets hast, wird nichts Neues angezeigt.

Auf einer gehosteten Machine erkennt und verwendet deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit meldest du dich per Code bei Codex an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann dort fortgesetzt, wo sie unterbrochen wurde. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, meldet dich **Resets aktivieren** zuerst bei Codex an. Andernfalls öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wenn das Limit vor deinem ersten Blick erreicht wird, steht das unter „Aufgaben“. Der erste Blick startet automatisch, sobald das Limit zurückgesetzt ist. Wenn das Guthaben eines API-Schlüssels aufgebraucht ist, lade beim Anbieter Guthaben nach. Der erste Blick startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als eingeschränkt, wenn der Anbieter ihn immer wieder ablehnt. Die Arbeit wartet dann zwischen den Versuchen eine halbe Stunde.

Die Limits eines Schlüssels für einen kostenlosen Tarif sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein Schlüssel für einen kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, steht unter **Braucht dich**: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln für kostenlose Tarife vorkommt.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine kannst du mit **Wähle deine KI** eine andere KI auswählen oder mit **Enthaltene KI verwenden** mit einem Tippen wechseln.

Wenn deine KI nicht rechtzeitig auf ihren kurzen Test antwortet oder noch startet, steht unter „Aufgaben“: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, wartet der erste Blick. Das kann zum Beispiel passieren, wenn der Schlüssel gelöscht wurde. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Wenn dein Schlüssel funktioniert, aber das Hauptmodell nicht nutzen kann, versucht The Machine zuerst ein anderes Modell, das dein Schlüssel nutzen kann. Der erste Blick startet dann mit diesem Modell. Gibt es keins, steht unter **Braucht dich**, welches Modell du freigeben musst, zum Beispiel: „Dein OpenAI-Schlüssel kann GPT-6.1 Sol nicht nutzen. Gib es in deinem OpenAI-Projekt frei oder verwende eine andere KI.“

Auf einer gehosteten Machine kannst du mit **Wähle deine KI** einen neuen Schlüssel einfügen oder mit **Enthaltene KI verwenden** mit einem Tippen wechseln. Sobald der neue Schlüssel einen kurzen Test besteht, startet der erste Blick automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Möchtest du mit Included AI weitermachen, bis es zurückgesetzt wird?“ Mit **Enthaltene KI verwenden** kann deine Arbeit sofort weitergehen. Unter **KI** steht außerdem: „Deine Anmeldung funktioniert. Das Limit wird um 16:30 zurückgesetzt.“ Bei einem Limit musst du dich nicht erneut anmelden.

Nachdem du dich wieder bei ChatGPT oder Claude angemeldet hast, testet **KI** die Anmeldung mit einer kurzen Frage. Wenn das klappt, schließt sich das Fenster automatisch und eine kurze Meldung zeigt, welche KI jetzt die Arbeit erledigt. Wenn nicht, bleibt das Fenster geöffnet und zeigt den Grund. Nach der Anmeldung bei ChatGPT startet deine Machine zuerst neu. Das dauert etwa eine Minute.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI übernimmt nur, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell wieder automatisch. Sobald das monatliche Included-Kontingent aufgebraucht ist, wartet deine Arbeit wie zuvor.

Wenn das monatliche Included-Kontingent aufgebraucht ist und du außerdem bei ChatGPT oder Claude angemeldet bist, übernimmt diese KI die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Included AI ist bis zum 1. Jan. aufgebraucht. Bis dahin übernimmt dein ChatGPT die Arbeit.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Die Einstellung bleibt auch in den folgenden Monaten bestehen. Du kannst es unter „Einstellungen“, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deine eigene KI ihr Limit erreicht hat, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit von Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Die Meldung kann ein oder zwei Minuten später erscheinen.

ChatGPT teilt deiner Machine nicht mit, wenn dein Tarif wieder verfügbar ist. Deshalb wird dann keine Uhrzeit angezeigt. Deine Anfrage bleibt bestehen. In der Aufgabe steht: „Deine KI ist am Limit. Ich mache weiter, sobald wieder Kapazität da ist.“ Deine Machine prüft etwa alle halbe Stunde erneut und macht automatisch weiter.

Soll es schneller weitergehen? Tippe bei einer Aufgabe auf **Ausführen** oder schreib in ihren Chat: Diese Aufgabe wird sofort erneut versucht, höchstens einmal pro Minute. Sobald sie klappt, geht auch der Rest weiter.

Wenn deine ChatGPT- oder Claude-Anmeldung abläuft, wartet eine Aufgabe genauso und zeigt zum Beispiel: „ChatGPT ist abgemeldet. Melde dich wieder an, dann mache ich weiter.“ Deine Anfrage wird nicht verworfen.

## Mit einem Ausweichmodell

Wenn deine Machine ein Ausweichmodell aus einem anderen Tarif oder von einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ausweichmodell wird verwendet.“ Wenn das Ausweichmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ausweichmodell fortgesetzt, das du eingerichtet hast, selbst wenn sie bereits Werkzeuge verwendet. Gibt es kein funktionierendes Ausweichmodell, wartet sie und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird für alles andere in The Machine verwendet. Auf einer gehosteten Machine kannst du mit **KI wechseln** unter dem Modell eine andere KI auswählen. Wähle auf deiner Einrichtungsseite unter „Deine KI“ ein anderes Modell derselben KI aus. Wenn du deinen eigenen Computer verwendest, findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
