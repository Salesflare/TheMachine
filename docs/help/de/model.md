---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
**Einstellungen**, **Modell** zeigt, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt. Wenn dein ChatGPT- oder Claude-Abo das gewählte Modell nicht enthält, übernimmt das nächstkleinere Modell deines Abos. In der Zeile steht, welches Modell das ist.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig: Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Infos findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene KI

Wenn dein gehostetes Konto diese Option bietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Die Option nutzt kleinere Modelle, die für den Alltag ausreichen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene KI nutzt die leistungsstärkeren Modelle deines Abos. Unter **KI** siehst du, welche KI die Arbeit erledigt. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Nutzungslimit zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe erstellt. Die Erstellung wird so eingeteilt, dass dein Monatskontingent nie aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. Über **Eigenes Modell verbinden** öffnest du auf deinem Konto den Bereich „Deine KI“, in dem du dich anmelden kannst. Solange keine eigene KI verbunden ist, wird das unter **KI** angezeigt und Included läuft weiter. Wenn dein Included-Kontingent für diesen Monat aufgebraucht ist und du noch keine eigene KI verbunden hast, erscheint dort ebenfalls **Eigenes Modell verbinden**.

Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Abos erreicht hast, kann die Arbeit sofort weitergehen: Die Limits deines Abos gelten nicht für Included.

Deine eigene KI übernimmt erst, wenn sie auf eine Testnachricht antwortet. Falls sie das nicht tut, läuft Included weiter und unter **KI** erfährst du warum, zum Beispiel: „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** wird deine eigene KI noch einmal abgefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: Mit **Erneut anmelden** meldest du dich direkt dort an. Mit **Included AI verwenden** kann die Arbeit mit einem Klick weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das mit **Braucht dich** angezeigt. Wenn du auf dieser Machine schon einmal Included AI verwendet hast, übernimmt sie die Arbeit, bis du dich wieder anmeldest.

Während der Arbeitszeiten benachrichtigt dich deine Machine einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Über **Erneut anmelden** öffnest du das Dashboard mit der vorbereiteten Anmeldung. Dadurch läuft die Hintergrundarbeit wieder an. Die gleiche Benachrichtigung gibt es auch bei Anmeldungen für andere Modelle.

Wenn The Machine deine ChatGPT-Anmeldung selbstständig erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig erneuert, in einem ruhigen Moment und nie, während gerade etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, kannst du dich weiterhin anmelden und das Team erfährt davon.

Bei einer gehosteten Machine läuft eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das mit **Braucht dich** angezeigt und du erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und, falls sie nicht bereits verschickt wurde, diese E-Mail. Bis du dich wieder anmeldest, wartet die Hintergrundarbeit.

Bei **Erneut anmelden** gehst du Schritt für Schritt vor: zuerst **Claude öffnen**, dann den angezeigten Code einfügen. Deine Machine stellt Claude eine kurze Frage und zeigt dir, ob die Anmeldung funktioniert. Wenn du mittendrin abbrichst oder der Code abgelehnt wird, bleibt deine bisherige Anmeldung unverändert.

Bei einem persönlichen ChatGPT- oder Claude-Abo können deine Chats standardmäßig zum Training verwendet werden: Über **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** blendest du die Zeile aus.

## Wenn OpenClaw einen Teil der Arbeit übernimmt

Auf einer selbst betriebenen Machine mit aktiviertem OpenClaw erledigt The Machine ihre eigene Arbeit und OpenClaw hilft dabei. Wenn eine Art von Arbeit, zum Beispiel Routinen oder das Lesen neuer Nachrichten, zweimal hintereinander fehlschlägt, übernimmt OpenClaw sie für einen Tag. Unter **Einstellungen**, **Modell** steht dann, um welche Arbeit es geht und wann The Machine es wieder selbst versucht: nach einem Tag oder mit dem nächsten Update.

Ein Nutzungslimit, eine abgelaufene Anmeldung, fehlende Internetverbindung oder dein eigenes **Stoppen** zählt nicht als Fehler. Wenn du `own_loop` selbst in `config.json` aktiviert oder deaktiviert hast, bleibt diese Einstellung so, wie du sie festgelegt hast. Weitere Infos findest du unter [Arbeiten ohne OpenClaw](without-openclaw.md).

## Direkt mit ChatGPT

Mit einem ChatGPT-Abo kannst du dich unter **Einstellungen**, **Modell** auch für The Machine selbst anmelden. Deine Anfragen gehen dann direkt an ChatGPT und werden schneller beantwortet: Antworten, Fragen in „Suche“ und „Hilfe“ sowie Änderungen an einem Entwurf. Wie bisher werden sie auf dein ChatGPT-Abo angerechnet. Das geht nur mit ChatGPT Go, Plus, Pro oder Business, nicht mit einem kostenlosen Abo.

Wenn deine Machine bereits dein ChatGPT-Abo nutzt, kann unter **Aufgaben** eine Karte erscheinen, auf der du gebeten wirst, dich noch einmal anzumelden. Bis dahin läuft alles wie bisher. Mit **Später** blendest du die Karte für eine Woche aus. Das kannst du ein paar Mal tun. Die Schaltfläche bleibt unter **Einstellungen**, **Modell** verfügbar.

Nach der Anmeldung wechselt deine Machine automatisch. Wenn dein Abo kein gewähltes Modell enthält oder deine Familie deiner Machine Fragen stellt, bleibt alles wie bisher. Unter **Einstellungen**, **Modell** steht dann warum.

Wenn ChatGPT die Anmeldung beendet, funktioniert deine Machine wieder wie zuvor und bittet dich, dich erneut anzumelden.

Unter **Auch für Aufgaben, die sie selbst erledigt** legst du fest, ob auch Reviews, Briefings und Entwürfe diese Anmeldung verwenden.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Wenn diese Option aktiviert ist, werden auch die Inhalte, die für Reviews, Briefings und Entwürfe gelesen werden, an OpenAI gesendet. Fragen von jemandem aus deiner Family verwenden diese Anmeldung nie.

Die Anmeldung läuft auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, bist du danach automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnet. Kopiere ihre Adresse und füge sie in das wartende Fenster ein. Schon geschlossen? Über **Anzeigen** unter **Einstellungen**, **Modell** öffnest du es wieder.

Die Anmeldung wird nur auf dem Computer oder Server gespeichert, auf dem deine Machine läuft, und nirgendwo sonst. Sobald du angemeldet bist, kannst du das sehen und dich auf jedem Gerät abmelden.

Für ein ChatGPT Business-Abo ist zuerst eine Einstellung nötig: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Abo verwenden** auf **Erlaubt**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Über **Notiz für sie kopieren** kannst du den passenden Text kopieren und verschicken. Melde dich danach wieder an.

Sobald du angemeldet bist, ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option. Sie ist zunächst deaktiviert und betrifft Reviews, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten gehen an OpenAI.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, was deine Apps verbraucht haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis bei ChatGPT wieder Kontingent verfügbar ist.

Mit **Abmelden** beendest du die Anmeldung dort und auf deinem Computer. Deine andere ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Stufe des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die bei deiner Anmeldung verfügbar sind.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie in die Auswahlliste aufnehmen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung, ob es neue Versionen gibt. Dein aktuelles Modell bleibt ausgewählt, und entfernte Modelle bleiben entfernt. Included AI verwendet weiterhin ihre eigenen Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Abo. **Ultra-Nachdenken** holt bei den schwierigsten Fragen weitere Helfer dazu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**. Das liefert gute Ergebnisse und verbraucht deutlich weniger von deinem Abo. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Eingabefeld auf das Modell oder die Stufe des Nachdenkens. Wähle die Einstellung erneut aus, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Abo Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Abos, wird angezeigt, wie viel du verbraucht hast und wann die Limits jeweils zurückgesetzt werden. Nur nachzusehen verbraucht nichts von deinem Abo.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie wird bei etwa 65 % des 5-Stunden-Limits pausiert. Prüfungen neuer Nachrichten laufen bis etwa 90 % des Wochenlimits weiter. Andere Arbeit verbraucht etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Hintergrundarbeit das neueste verfügbare Sol-Modell desselben Anbieters aus deiner Liste. Falls dort kein Sol-Modell steht, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Hintergrundarbeit weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. In deinen Chats bleibt das von dir gewählte Modell aktiv.

Mit einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 verwendet die Hintergrundarbeit, sofern verfügbar, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht deshalb mehr von deinem Abo.

Vor einer Prüfung sortiert ein kleines Modell, GPT-6 Luna mit ChatGPT oder Haiku mit Claude, Newsletter, Werbung und App-Mitteilungen aus, die offensichtlich nichts erfordern. So verbrauchen Prüfungen weniger von deinem Abo. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für dein ChatGPT-Abo noch Resets verfügbar sind, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, erscheint keine neue Meldung.

Auf einer gehosteten Machine kann deine Machine Resets sehen und nutzen, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin werden unter „Aufgaben“ und „Einstellungen“ **Resets aktivieren** angezeigt. Damit meldest du dich mit einem Code bei Codex an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann an der Stelle fortgesetzt, an der sie unterbrochen wurde. Es geht nichts verloren. Wenn für dein ChatGPT-Abo Resets verfügbar sind, setzt **Einen Reset nutzen** die Limits zurück. Wenn Codex auf einer gehosteten Machine nicht angemeldet ist, meldet dich **Resets aktivieren** zuerst bei Codex an. Andernfalls öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Schlüssel-Kontos aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne auslesbare Nutzungslimits, etwa einem kostenlosen Gemini-Schlüssel, gilt das Limit als erreicht, wenn der Anbieter ihn weiterhin ablehnt. In diesem Fall wartet die Arbeit eine halbe Stunde zwischen den Versuchen.

Die Limits eines Schlüssels mit kostenlosem Tarif sind für deine Machine zu niedrig. Warten ändert daran nichts. Wenn ein Schlüssel mit kostenlosem Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln mit kostenlosem Tarif üblich ist.“ Verwende einen Schlüssel, für den die Abrechnung aktiviert ist. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Klick zu Included.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch gestartet wird, steht unter „Aufgaben“: „Deine KI hat noch nicht geantwortet. Sie versucht es in ein paar Minuten erneut.“ Du musst nichts tun. Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe dein Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, in dem du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Klick zu Included. Sobald der neue Schlüssel einen kurzen Test besteht, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Mit Included AI fortfahren, bis es zurückgesetzt wird?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Unter **KI** steht außerdem: „Deine Anmeldung funktioniert. Das Limit wird um 16:30 zurückgesetzt.“ Wegen eines Limits musst du dich nicht erneut anmelden.

Nachdem du dich wieder bei ChatGPT oder Claude angemeldet hast, prüft **KI** den Zugriff mit einer kurzen Frage. Die Anzeige lautet entweder „Es funktioniert“ oder nennt das Problem. Nach einer ChatGPT-Anmeldung startet deine Machine zuerst neu. Das dauert etwa eine Minute.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell wieder automatisch. Sobald das Included-Monatskontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn das Included-Monatskontingent aufgebraucht ist und du auch bei ChatGPT oder Claude angemeldet bist, übernimmt diese KI die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Das Included AI-Kontingent ist bis zum 1. Jan. aufgebraucht. Bis dahin erledigt dein ChatGPT die Arbeit.“ Danach ist Included AI wieder automatisch verfügbar. Ein API-Schlüssel übernimmt nur dann, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Das gilt auch für die folgenden Monate. Du kannst es unter „Einstellungen“, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deine KI ihr Limit erreicht hat, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Included-AI-Nutzungslimit erreicht. Wird am 1. Jan. zurückgesetzt.“ Die Meldung kann ein oder zwei Minuten verspätet erscheinen.

ChatGPT teilt deiner Machine nicht mit, wann dein Abo wieder verfügbar ist. Deshalb wird dann keine Uhrzeit angezeigt. Deine Anfrage bleibt bestehen. Bei der Aufgabe steht: „Deine KI hat ihr Limit erreicht. Ich mache weiter, sobald wieder Kontingent verfügbar ist.“ Deine Machine prüft etwa alle halbe Stunde erneut und macht automatisch weiter.

Wenn deine ChatGPT- oder Claude-Anmeldung abläuft, wartet eine Aufgabe auf die gleiche Weise und zeigt zum Beispiel: „Du bist bei ChatGPT abgemeldet. Melde dich wieder an, dann mache ich weiter.“ Keine deiner Anfragen geht verloren.

## Mit einem Ersatzmodell

Wenn deine Machine ein Ersatzmodell in einem anderen Abo oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, werden die Pausen wieder aktiviert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, macht die Aufgabe mit einem funktionierenden Ersatzmodell weiter, das du eingerichtet hast, selbst wenn sie bereits begonnen hat, Tools zu verwenden. Wenn kein funktionierendes Ersatzmodell verfügbar ist, wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben starten weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird vom Rest von The Machine verwendet. Auf einer gehosteten Machine änderst du es auf deiner Einrichtungsseite unter „Deine KI“ oder über **KI wechseln** unter dem Modell. Wenn du deine eigene Machine verwendest, findest du weitere Infos unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und im [Modellhandbuch](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
