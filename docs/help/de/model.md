---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits es bereits verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
**Einstellungen**, **Modell** zeigt dir, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, zum Beispiel Claude oder ChatGPT, die du mit deiner Machine verbunden hast, sind davon getrennt. Eine KI hinzuzufügen, zu wechseln oder zu entfernen, ändert hier nichts. Weitere Informationen findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wieder wechseln. Für Included brauchst du keine Anmeldung. Es verwendet kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Unter **KI** siehst du, welches Modell gerade arbeitet. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent nicht mehr für die nächste Anfrage ausreicht.

Mit Included werden weniger Aufgaben im Voraus als Entwürfe vorbereitet. Die Nutzung ist so verteilt, dass das Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Dienst. **Eigenes Modell verbinden** öffnet den Bereich „Deine KI“ in deinem Konto, wo du dich anmelden kannst. Solange du keine eigene KI verbunden hast, steht das unter **KI**, und Included funktioniert weiterhin. Wenn dein monatliches Included-Kontingent aufgebraucht ist und du noch keine eigene KI hast, wird dort ebenfalls **Eigenes Modell verbinden** angezeigt.

Wenn du zu Included wechselst, nachdem du das Limit deines eigenen Tarifs erreicht hast, kann die Arbeit sofort weitergehen: Die Limits deines Tarifs gelten nicht für Included.

Deine eigene KI übernimmt erst, wenn sie auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Dein KI-Kontingent ist aufgebraucht.“ Mit **Erneut versuchen** fragst du deine eigene KI noch einmal ab.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das oben unter **Aufgaben** angezeigt: **Erneut anmelden** öffnet „Deine KI“, und mit **Included AI verwenden** kann die Arbeit sofort weitergehen.

Bei einer gehosteten Machine mit einer ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Wenn du diese Machine zuvor mit Included AI verwendet hast, übernimmt sie die Arbeit, bis du dich wieder anmeldest.

Während deiner Arbeitszeiten benachrichtigt dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Bist du drei Tage später immer noch abgemeldet? Dann erhältst du eine weitere E-Mail mit der Anzahl der wartenden Nachrichten. Mit **Erneut anmelden** läuft die Arbeit im Hintergrund wieder an. Dasselbe gilt für Anmeldungen bei anderen Modellen.

Wenn The Machine deine ChatGPT-Anmeldung automatisch erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird frühzeitig und in einem ruhigen Moment erneuert, niemals während etwas läuft. Wenn dort steht, dass die Erneuerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem. Das Team wird darüber informiert.

Bei einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach der Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Wenn die Anmeldung abgelaufen ist, erhältst du eine Benachrichtigung und die E-Mail, falls sie noch nicht versendet wurde. Bis du dich wieder anmeldest, pausiert die Arbeit im Hintergrund. Mit **Erneut anmelden** behebst du das in einem Schritt, und die Arbeit beginnt sofort wieder.

Bei einem persönlichen ChatGPT- oder Claude-Tarif können deine Chats standardmäßig zum Trainieren verwendet werden: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter, und mit **Erledigt** blendest du den Hinweis aus.

## Direkt zu ChatGPT

Mit einem ChatGPT-Tarif kannst du dich unter **Einstellungen**, **Modell** bei ChatGPT für The Machine selbst anmelden. Deine Anfragen gehen dann direkt an ChatGPT, damit du schneller Antworten bekommst: auf Fragen, in der Suche und Hilfe sowie bei Änderungen an einem Entwurf. Wie bisher werden sie auf dein ChatGPT-Kontingent angerechnet. Das ist nur mit ChatGPT Go, Plus, Pro oder Business möglich.

Wenn deine Machine bereits mit deinem ChatGPT-Tarif arbeitet, kann unter **Aufgaben** eine Karte erscheinen, auf der du aufgefordert wirst, dich noch einmal anzumelden. Bis dahin funktioniert alles wie bisher. Mit **Später** blendest du die Karte für eine Woche aus. Das geht einige Male. Die Schaltfläche bleibt unter **Einstellungen**, **Modell** verfügbar.

Nach der Anmeldung wechselt deine Machine automatisch. Wenn dein Tarif kein Modell enthält, das du ausgewählt hast, oder deine Familie deiner Machine Fragen stellt, bleibt sie bei der bisherigen Einstellung. Unter **Einstellungen**, **Modell** steht der Grund dafür.

Wenn deine ChatGPT-Anmeldung abläuft, arbeitet deine Machine wieder wie zuvor und fordert dich auf, dich erneut anzumelden.

Unter **Auch für Aufgaben, die sie selbst erledigt** kannst du auswählen, ob auch Prüfungen, Briefings und Entwürfe diese Anmeldung verwenden.

Deine Frage und die Nachrichten, die für die Antwort benötigt werden, gehen an OpenAI. Wenn die Option aktiviert ist, werden auch die Inhalte, die deine Machine für Prüfungen, Briefings und Entwürfe liest, an OpenAI gesendet. Fragen von Personen aus deiner Family verwenden diese Anmeldung nie.

Die Anmeldung erfolgt auf der ChatGPT-Seite. In der App von The Machine auf deinem Handy oder Computer und auf dem Computer, auf dem deine Machine läuft, wirst du automatisch wieder angemeldet. In einem anderen Browser kopierst du am Ende eine Adresse: Nachdem du zugestimmt hast, wird eine Seite angezeigt, die sich nicht öffnen lässt. Kopiere ihre Adresse und füge sie unter **Einstellungen**, **Modell** ein.

Die Anmeldung wird nur auf dem Computer oder Server gespeichert, auf dem deine Machine läuft. Sonst nirgends. Sobald du angemeldet bist, kannst du sie auf jedem Gerät sehen und dich abmelden.

Bei einem ChatGPT Business-Tarif muss zuerst eine Einstellung geändert werden: Ein globaler Admin öffnet [diese Seite](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) und setzt **ChatGPT-Tarif verwenden** auf **Zulässig**. Bis dahin meldet ChatGPT, dass deine Organisation den Zugriff einschränkt. Bist du nicht der Admin? Mit **Notiz für sie kopieren** kannst du die passende Nachricht kopieren und verschicken. Melde dich danach erneut an.

Nach der Anmeldung ist **Auch für Aufgaben, die sie selbst erledigt** eine zweite Option, die zunächst ausgeschaltet ist. Sie betrifft Prüfungen, Briefings und Entwürfe, die deine Machine vorbereitet. Auch die dafür benötigten Nachrichten gehen an OpenAI.

Mit **Nutzung verwalten** öffnest du die ChatGPT-Einstellungen. Dort siehst du, welche deiner Apps das Kontingent genutzt haben, und kannst für jede ein Limit festlegen. Wenn **Nutzungslimit erreicht** angezeigt wird, warten die Antworten, bis ChatGPT wieder Kapazität hat.

Mit **Abmelden** beendest du die Anmeldung bei ChatGPT und auf deinem Computer. Deine sonstige ChatGPT-Anmeldung bleibt unverändert.

## Modell und Nachdenken für Chats

Unter **Chats** wählst du das Modell und die Intensität des Nachdenkens für deine Aufgaben-Chats und die Hilfe aus. Du siehst nur die Modelle und Stufen, die mit deiner Anmeldung verfügbar sind.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahl hinzufügen. Sie prüft das täglich sowie nach einem Update oder einer Anmeldung. Dein aktuelles Modell bleibt ausgewählt, und ein Modell, das du entfernt hast, bleibt entfernt. Included AI verwendet eigene Modelle.

Mehr Nachdenken verbessert die Antworten auf schwierige Fragen, dauert aber länger und verbraucht mehr von deinem Kontingent. **Ultra-Nachdenken** setzt für die schwierigsten Fragen zusätzliche Helfer ein und verbraucht am meisten. Eine neue Machine beginnt mit **Wenig Nachdenken**. So erhältst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Kontingent. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenk-Stufe. Wähle erneut die Einstellung aus, um wieder den Einstellungen zu folgen.

Prüfungen, dein Profil und im Voraus vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, siehst du, wie viel davon bereits verbraucht ist und wann die Limits zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Kontingent.

## Platz für deine eigenen Chats

Die Arbeit im Hintergrund lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Aufgaben verbrauchen täglich etwa ein Siebtel des Wochenlimits. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, verwendet die Arbeit im Hintergrund das neueste geeignete Sol-Modell aus deiner Liste desselben Anbieters. Wenn die Liste kein Sol-Modell enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol-Modell entfernst, verwendet die Arbeit im Hintergrund weiterhin dein Hauptmodell. Astra wird nicht als Ersatzmodell für die Arbeit im Hintergrund verwendet. Für deine Chats bleibt das ausgewählte Modell eingestellt.

Bei einer ChatGPT-Anmeldung und einer OpenClaw-Version vor 2026.11.10 verwendet die Arbeit im Hintergrund, sofern möglich, GPT-6.1 Sol anstelle von GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht dadurch mehr von deinem Kontingent.

Vor einer Prüfung sortiert ein kleines Modell Newsletter, Werbung und App-Mitteilungen aus, bei denen eindeutig nichts zu tun ist. So verbrauchen Prüfungen weniger von deinem Kontingent. Die Nachrichten lassen sich weiterhin durchsuchen. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, erscheint unter Aufgaben eine kurze Meldung, sobald die Arbeit im Hintergrund langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt, wie viel verbraucht wurde und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. Mit × blendest du die Meldung bis zum Zurücksetzen des Limits aus. Wenn du keine Resets hast, wird nichts angezeigt.

Bei einer gehosteten Machine kann deine Machine Resets sehen und verwenden, sobald Codex auf deiner Machine bei demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit wartet und wird dann dort fortgesetzt, wo sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, setzt **Einen Reset nutzen** die Limits zurück. Bei einer gehosteten Machine, auf der Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die ChatGPT-Seite.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung beginnt automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben eines API-Schlüssels aufgebraucht ist, lade beim Anbieter Guthaben auf. Die erste Prüfung beginnt dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel, bei dem sich Nutzungslimits nicht abfragen lassen, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn immer wieder ablehnt. In diesem Fall wartet die Arbeit zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines kostenlosen Schlüssels sind für deine Machine zu niedrig. Warten hilft nicht. Wenn ein Schlüssel eines kostenlosen Tarifs oder ein Gemini-Schlüssel, der einen kurzen Test nicht ausführen kann, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln kostenloser Tarife üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Klick zu Included.

Wenn deine KI nicht rechtzeitig auf den kurzen Test antwortet oder noch gestartet wird, erscheint unter Aufgaben: „Deine KI hat noch nicht geantwortet. In ein paar Minuten wird es erneut versucht.“ Du musst nichts tun: Der Test wird automatisch wiederholt.

Wenn dein KI-Anbieter deinen API-Schlüssel oder die Abrechnung ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Prüfe das Guthaben, füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“

Bei einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Klick zu Included. Sobald der neue Schlüssel einen kurzen Test besteht, beginnt die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI fortfahren?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Unter **KI** steht außerdem: „Deine Anmeldung funktioniert. Das Limit wird um 16:30 zurückgesetzt.“ Bei einem Limit musst du dich nicht erneut anmelden.

Nachdem du dich wieder bei ChatGPT oder Claude angemeldet hast, testet **KI** die Verbindung mit einer kurzen Frage. Es wird angezeigt, ob „Alles funktioniert“ oder woran es liegt. Nach einer ChatGPT-Anmeldung startet deine Machine zuerst neu. Das dauert etwa eine Minute.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI übernimmt nur, während das Limit gilt. Oben im Dashboard steht dann: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wird das Limit wie bisher wirksam.

Wenn das monatliche Included-Kontingent aufgebraucht ist und du außerdem bei ChatGPT oder Claude angemeldet bist, übernimmt dieser Dienst die Arbeit bis zum Beginn des neuen Monats. Oben im Dashboard steht dann zum Beispiel: „Included AI ist bis zum 1. Jan. aufgebraucht. Bis dahin übernimmt dein ChatGPT die Arbeit.“ Danach ist Included AI automatisch wieder verfügbar. Ein API-Schlüssel übernimmt nur, wenn er zuvor dein Hauptmodell ausgeführt hat.

Mit **ChatGPT nicht mehr verwenden** beendest du das. Die Einstellung bleibt auch in den folgenden Monaten bestehen. Du kannst sie unter Einstellungen, **Modell** wieder aktivieren.

Wenn du keine eigene KI hast oder auch deine eigene KI ihr Limit erreicht hat, wartet die Arbeit. Oben im Dashboard steht dann zum Beispiel: „Das Nutzungslimit von Included AI ist erreicht. Zurücksetzung am 1. Jan.“

## Mit einem Ersatzmodell

Wenn deine Machine ein Ersatzmodell in einem anderen Tarif oder bei einem anderen Anbieter hat, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht. Dein Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

Wenn der KI-Dienst einer Aufgabe überlastet ist oder kurzzeitig nicht antwortet, wird die Aufgabe mit einem funktionierenden Ersatzmodell fortgesetzt, das du eingerichtet hast, auch wenn sie bereits Werkzeuge verwendet. Ohne ein funktionierendes Ersatzmodell wartet die Aufgabe und versucht es bis zu sechs Stunden lang erneut. Neue Aufgaben beginnen weiterhin mit deinem üblichen Modell.

## Hauptmodell ändern

Das Hauptmodell wird vom Rest von The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder mit **KI wechseln** unter dem Modell. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
