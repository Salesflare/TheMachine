---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Tariflimits es verbraucht hat.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel mit ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

## Included AI oder deine eigene KI

Wenn dein gehostetes Konto diese Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit wechseln. Für Included brauchst du keine Anmeldung. Dabei kommen kleinere Modelle zum Einsatz, die sich gut für den Alltag eignen: Für Entwürfe wird GPT-6.1 Terra verwendet, für alles andere GPT-6 Luna. Deine eigene KI verwendet die leistungsstärkeren Modelle deines Tarifs. Während Included läuft, zeigt ein Balken, wie viel du diesen Monat bereits verbraucht hast und wann dein Kontingent zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Included werden weniger Aufgaben vorab als Entwürfe erstellt. Die Anzahl ist so abgestimmt, dass dein Monatskontingent nicht aufgebraucht wird.

**Deine eigene** verwendet deine Anmeldung bei ChatGPT, Claude oder einem anderen KI-Anbieter. Über **Eigenes Modell verbinden** öffnest du auf deinem Konto die Seite „Deine KI“, wo du dich anmeldest. Bis du ein eigenes Modell verbindest, läuft Included weiter. Wenn dein monatliches Included-Kontingent aufgebraucht ist, wird auch dort **Eigenes Modell verbinden** angezeigt. Wenn du nach Erreichen des Limits deines eigenen Tarifs zu Included wechselst, kann die Arbeit sofort weitergehen. Die Limits deines Tarifs gelten nicht für Included.

Dein eigenes Modell übernimmt erst, wenn es auf eine Testnachricht antwortet. Falls das nicht klappt, läuft Included weiter und unter **KI** wird der Grund angezeigt, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** wird noch einmal dein eigenes Modell abgefragt.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt. **Erneut anmelden** öffnet „Deine KI“, und mit **Included AI verwenden** kann die Arbeit mit einem Tastendruck weitergehen.

Bei einer gehosteten Machine mit ChatGPT-Anmeldung ist GPT-6.2 Sol das Hauptmodell. Es antwortet schneller als GPT-6.1 Sol, zum selben Preis.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während der Arbeitszeiten benachrichtigt dich deine Machine einmal per Handy-Mitteilung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** wird die Hintergrundarbeit wieder aufgenommen. Für Anmeldungen bei anderen Modellen gilt dieselbe Benachrichtigung.

Wenn The Machine deine ChatGPT-Anmeldung selbst erneuert, steht in der Zeile **Von The Machine angemeldet gehalten**. Die Anmeldung wird rechtzeitig und in einem ruhigen Moment erneuert, nie während gerade etwas läuft. Wenn in der Zeile steht, dass die Erneuerung nicht läuft oder wiederholt fehlschlägt, funktioniert deine Anmeldung weiterhin und das Team wird darüber informiert.

Bei einer gehosteten Machine ist eine Claude-Anmeldung etwa ein Jahr gültig. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf erhältst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, pausiert die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt, und die Arbeit wird sofort wieder aufgenommen.

Bei einem persönlichen ChatGPT- oder Claude-Tarif werden deine Chats möglicherweise standardmäßig zum Trainieren verwendet. Mit **Training mit deinen Daten deaktivieren** öffnest du die entsprechende Einstellung beim Anbieter. Mit **Erledigt** wird die Zeile ausgeblendet.

## Modell und Nachdenken in Chats

Unter **Chats** legst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe fest. Du siehst nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Tarif. **Ultra-Nachdenken** setzt für die schwierigsten Fragen Hilfsmodelle ein und verbraucht am meisten. Bei einer neuen Machine ist standardmäßig **Wenig Nachdenken** eingestellt. Damit bekommst du gute Ergebnisse und verbrauchst deutlich weniger von deinem Tarif. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle erneut die Option „Einstellungen“, damit der Chat den Einstellungen folgt.

Prüfungen, dein Profil und vorab erstellte Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Tarif Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Tarifs, wird angezeigt, wie viel du verbraucht hast und wann die einzelnen Limits zurückgesetzt werden. Das Nachsehen verbraucht nichts von deinem Tarif.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeiten verbrauchen etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, zum Beispiel mit einem API-Schlüssel, wird nie pausiert.

Hintergrundarbeit läuft nie mit GPT-6 Astra. Bei einer ChatGPT-Anmeldung und OpenClaw-Versionen vor 2026.11.10 wird GPT-6.1 Sol verwendet, auch wenn GPT-6.2 Sol dein Hauptmodell ist. GPT-6.2 verwendet dort seine zwischengespeicherten Anweisungen nicht erneut und verbraucht dadurch mehr von deinem Tarif. Ab OpenClaw 2026.11.10 verwendet die Hintergrundarbeit wieder dein Hauptmodell. Für deine Chats bleibt das von dir ausgewählte Modell eingestellt.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna mit ChatGPT, Haiku mit Claude) Newsletter, Werbung und App-Mitteilungen aus, die eindeutig keine Reaktion erfordern. So verbrauchen Prüfungen weniger von deinem Tarif. Die aussortierten Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn dein ChatGPT-Tarif noch Resets hat, wird unter Aufgaben eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung bis zum Zurücksetzen des jeweiligen Limits aus. Wenn du keine Resets hast, wird nichts Neues angezeigt.

Bei einer gehosteten Machine sieht und verwendet deine Machine Resets, sobald Codex auf deiner Machine mit demselben ChatGPT-Konto angemeldet ist. Bis dahin wird unter Aufgaben und Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, ähnlich wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard wird angezeigt, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird anschließend dort fortgesetzt, wo sie aufgehört hat. Es geht nichts verloren. Wenn dein ChatGPT-Tarif Resets hat, werden mit **Einen Reset nutzen** die Limits zurückgesetzt. Wenn bei einer gehosteten Machine Codex nicht angemeldet ist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende ChatGPT-Seite.

Wenn das Limit erreicht wird, bevor du zum ersten Mal nachsiehst, wird das unter Aufgaben angezeigt. Die erste Prüfung startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Konto zu einem API-Schlüssel kein Guthaben mehr hat, lade beim Anbieter Guthaben auf. Die erste Prüfung startet dann innerhalb weniger Minuten automatisch. Bei einem API-Schlüssel ohne auslesbare Nutzungslimits, etwa einem kostenlosen Gemini-Schlüssel, gilt das Konto als eingeschränkt, wenn der Anbieter wiederholt Anfragen ablehnt. Die Arbeit wartet dann zwischen den Versuchen eine halbe Stunde.

Die Limits eines Schlüssels mit kostenlosem Tarif sind für deine Machine zu niedrig. Warten ändert daran nichts. Wenn ein Schlüssel mit kostenlosem Tarif oder ein Gemini-Schlüssel, der eine kurze Testanfrage nicht schafft, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt ständig an sein Limit, wie es bei Schlüsseln mit kostenlosem Tarif üblich ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Bei einer gehosteten Machine öffnet **Wähle deine KI** die Seite „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Tastendruck zu Included.

Wenn dein KI-Anbieter deinen API-Schlüssel ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet die erste Prüfung. Unter **Braucht dich** wird angezeigt: „Dein API-Schlüssel funktioniert nicht mehr. Füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“ Bei einer gehosteten Machine öffnet **Wähle deine KI** die Seite „Deine KI“, wo du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Tastendruck zu Included. Sobald der neue Schlüssel auf eine kurze Testanfrage antwortet, startet die erste Prüfung automatisch.

Bei anderen Limits fragt eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal nach: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen zu Included AI wechseln?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch beim KI-Schritt auf deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell. Included AI springt nur für die Dauer des Limits ein. Im Dashboard wird angezeigt: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 Uhr zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Included-Kontingent aufgebraucht ist, wird das Limit wie zuvor abgewartet.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht ist, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard wird das angezeigt, zum Beispiel: „Das Nutzungslimit für Included AI ist erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen** > **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell aus einem anderen Tarif oder von einem anderen Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Die Arbeit wird nicht pausiert. Oben im Dashboard wird angezeigt: „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird auch vom Rest von The Machine verwendet. Bei einer gehosteten Machine kannst du es auf deiner Einrichtungsseite unter „Deine KI“ ändern oder mit **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Informationen unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
