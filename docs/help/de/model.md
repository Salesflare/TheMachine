---
title: Modell
area: settings
summary: Welches KI-Modell für dich antwortet, wie intensiv es nachdenkt und wie viel deines Nutzungslimits bereits verbraucht ist.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
Unter **Einstellungen** > **Modell** siehst du, welche KI-Modelle deine Aufgaben erledigen und wie du angemeldet bist, zum Beispiel bei ChatGPT. In der Zeile jedes Modells steht, wofür es verwendet wird: **Lesen und Aufgaben**, **Entwürfe** oder **Lesen, Aufgaben und Entwürfe**, wenn ein Modell alles übernimmt.

Die KIs, mit denen du chattest, etwa Claude oder ChatGPT, die mit deiner Machine verbunden sind, sind davon unabhängig. Wenn du eine hinzufügst, wechselst oder entfernst, ändert sich hier nichts. Weitere Infos findest du unter [KI wechseln oder hinzufügen](ai-connections.md#switch-or-add-an-ai).

## Included AI oder deine eigene KI

Wenn dein gehostetes Konto die Option anbietet, kannst du unter **KI** zwischen **Inklusive** und **Deine eigene** wählen und jederzeit zurückwechseln. Für Inklusive brauchst du keine Anmeldung. Die Option nutzt kleinere Modelle, die sich gut für den Alltag eignen: Für Entwürfe kommt GPT-6.1 Terra zum Einsatz, für alles andere GPT-6 Luna. Deine eigene KI nutzt die leistungsstärkeren Modelle deines Plans. Während Inklusive läuft, zeigt ein Balken, wie viel du diesen Monat bereits genutzt hast und wann dein Limit zurückgesetzt wird.

Der Balken ist voll, sobald das verbleibende Monatskontingent für die nächste Anfrage nicht mehr ausreicht.

Mit Inklusive werden weniger Aufgaben vorab als Entwürfe vorbereitet. So wird das Monatskontingent nicht aufgebraucht.

**Deine eigene** nutzt deine Anmeldung bei ChatGPT, Claude oder einer anderen KI. **Eigenes Modell verbinden** öffnet unter deinem Konto den Bereich „Deine KI“, in dem du dich anmeldest. Bis du eine eigene KI verbunden hast, läuft Inklusive weiter. Wenn dein Inklusivkontingent für den Monat aufgebraucht ist, wird **Eigenes Modell verbinden** ebenfalls angezeigt. Wenn du zu Inklusive wechselst, nachdem du das Limit deines eigenen Plans erreicht hast, kann die Arbeit sofort weitergehen: Die Limits deines Plans gelten nicht für Inklusive.

Deine eigene KI übernimmt erst, nachdem sie auf eine Testnachricht geantwortet hat. Falls das nicht klappt, läuft Inklusive weiter und unter **KI** steht der Grund, zum Beispiel „Deine KI hat nicht rechtzeitig geantwortet.“ oder „Deine KI hat ihr Nutzungslimit erreicht.“ Mit **Erneut versuchen** fragst du deine eigene KI noch einmal an.

Wenn eine gehostete Machine keine funktionierende KI hat, zum Beispiel weil die Anmeldung bei ChatGPT oder Claude nicht abgeschlossen wurde, wird das unter **Braucht dich** angezeigt: **Erneut anmelden** öffnet „Deine KI“ und mit **Included AI verwenden** kannst du die Arbeit mit einem Tastendruck fortsetzen.

Auf einer gehosteten Machine ist GPT-6.2 Sol das Hauptmodell, wenn du bei ChatGPT angemeldet bist. Es antwortet schneller als GPT-6.1 Sol und kostet genauso viel.

Wenn deine ChatGPT-Anmeldung abläuft, wird das unter **Braucht dich** angezeigt. Während deiner Arbeitszeiten informiert dich deine Machine außerdem einmal per Handy-Benachrichtigung, Telegram und E-Mail, je nach deinen Einstellungen. Mit **Erneut anmelden** läuft die Hintergrundarbeit wieder. Für Anmeldungen bei anderen Modellen gilt dieselbe Benachrichtigung.

Wenn The Machine deine ChatGPT-Anmeldung selbst verlängert, steht in der Zeile **Von The Machine angemeldet gehalten**. Sie verlängert die Anmeldung frühzeitig in einem ruhigen Moment, nie während etwas läuft. Wenn dort steht, dass die Verlängerung nicht läuft oder immer wieder fehlschlägt, funktioniert deine Anmeldung trotzdem und das Team wird informiert.

Auf einer gehosteten Machine gilt eine Claude-Anmeldung etwa ein Jahr. Mit `claude auth login` läuft sie etwa vier Wochen nach deiner Anmeldung ab. Drei Tage vorher wird das unter **Braucht dich** angezeigt und du erhältst eine E-Mail. Nach Ablauf bekommst du eine Benachrichtigung und, falls sie noch nicht verschickt wurde, auch diese E-Mail. Bis du dich erneut anmeldest, pausiert die Hintergrundarbeit. Mit **Erneut anmelden** behebst du das in einem Schritt und die Arbeit läuft sofort weiter.

Bei einem persönlichen ChatGPT- oder Claude-Plan kann standardmäßig mit deinen Chats trainiert werden: **Training mit deinen Daten deaktivieren** öffnet die entsprechende Einstellung beim Anbieter und **Erledigt** blendet die Zeile aus.

## Modell und Nachdenken in Chats

Unter **Chats** wählst du das Modell und die Nachdenkstufe für deine Aufgaben-Chats und die Hilfe aus. Angezeigt werden nur die Modelle und Stufen, die deine Anmeldung unterstützt.

Wenn eine neuere Version eines Modells aus deiner Liste erscheint, kann deine Machine sie zur Auswahlliste hinzufügen. Sie prüft täglich sowie nach einem Update oder einer Anmeldung, ob es neue Versionen gibt. Dein aktuelles Modell bleibt ausgewählt und ein Modell, das du entfernst, bleibt entfernt. Included AI behält seine eigenen Modelle.

Mehr Nachdenken hilft bei schwierigen Fragen, dauert aber länger und verbraucht mehr von deinem Plan. **Ultra-Nachdenken** holt bei den schwierigsten Fragen weitere Helfer dazu und verbraucht am meisten. Eine neue Machine startet mit **Wenig Nachdenken**: gute Ergebnisse bei deutlich geringerem Verbrauch deines Plans. Eine Änderung gilt ab der nächsten Nachricht.

Wenn du die Einstellung nur für einen Chat ändern möchtest, tippe unter dem Nachrichtenfeld auf das Modell oder die Nachdenkstufe. Wähle die Einstellung aus „Einstellungen“ erneut aus, damit der Chat wieder den Einstellungen folgt.

Prüfungen, dein Profil und vorab vorbereitete Entwürfe verwenden weiterhin ihr eigenes Modell.

## Limits

Wenn dein Plan Nutzungslimits hat, zum Beispiel die 5-Stunden- und Wochenlimits eines ChatGPT- oder Claude-Plans, siehst du, wie viel du verbraucht hast und wann die Limits jeweils zurückgesetzt werden. Nachsehen verbraucht nichts von deinem Plan.

## Platz für deine eigenen Chats

Die Hintergrundarbeit lässt Platz für deine eigenen Chats. Sie pausiert bei etwa 65 % des 5-Stunden-Limits. Die Prüfung neuer Nachrichten läuft bis etwa 90 % des Wochenlimits weiter. Andere Arbeit nutzt etwa ein Siebtel des Wochenlimits pro Tag. Eine Anmeldung ohne Limits, etwa mit einem API-Schlüssel, wird nie pausiert.

Wenn GPT Astra dein Hauptmodell ist, nutzt die Hintergrundarbeit das neueste geeignete Sol aus deiner Liste desselben Anbieters. Wenn die Liste kein Sol enthält, fügt deine Machine eines hinzu, sobald sie ein geeignetes Modell findet. Bis dahin oder wenn du das einzige Sol entfernst, läuft die Hintergrundarbeit weiterhin mit deinem Hauptmodell. Astra wird nicht als Ersatzmodell für die Hintergrundarbeit verwendet. Für deine Chats bleibt das von dir gewählte Modell eingestellt.

Wenn du bei ChatGPT angemeldet bist und OpenClaw älter als 2026.11.10 ist, verwendet die Hintergrundarbeit, sofern möglich, GPT-6.1 Sol statt GPT-6.2 Sol. In dieser Version verwendet GPT-6.2 Sol seine zwischengespeicherten Anweisungen nicht wieder und verbraucht daher mehr von deinem Plan.

Vor einer Prüfung sortiert ein kleines Modell (GPT-6 Luna bei ChatGPT, Haiku bei Claude) Newsletter, Werbung und App-Benachrichtigungen aus, die ganz offensichtlich keine Aufmerksamkeit erfordern. So verbrauchen Prüfungen weniger von deinem Plan. Die Nachrichten bleiben durchsuchbar. Nachrichten von Personen, Rechnungen, Sicherheitswarnungen und Anmeldecodes werden immer geprüft.

## Bevor ein Limit erreicht ist

Wenn für deinen ChatGPT-Plan noch Resets verfügbar sind, wird unter „Aufgaben“ eine kurze Meldung angezeigt, sobald die Hintergrundarbeit langsamer wird: bei etwa 65 % des 5-Stunden-Limits oder 90 % des Wochenlimits. Sie zeigt an, wie viel du verbraucht hast und wie viele Resets noch übrig sind. Mit **Einen Reset nutzen** werden die Limits nach deiner Bestätigung zurückgesetzt. × blendet die Meldung aus, bis das jeweilige Limit zurückgesetzt wird. Wenn keine Resets verfügbar sind, wird nichts Neues angezeigt.

Auf einer gehosteten Machine sieht und nutzt deine Machine Resets, sobald Codex auf deiner Machine beim selben ChatGPT-Konto angemeldet ist. Bis dahin wird unter „Aufgaben“ und in den Einstellungen **Resets aktivieren** angezeigt. Damit öffnest du den Codex-Schritt auf deiner Einrichtungsseite. Dort meldest du dich mit einem Code an, wie bei deiner ChatGPT-Anmeldung.

## Wenn ein Limit erreicht ist

Oben im Dashboard steht, welches Limit erreicht wurde und wann es zurückgesetzt wird. Die Arbeit pausiert und wird anschließend an der Stelle fortgesetzt, an der sie aufgehört hat. Es geht nichts verloren. Wenn für deinen ChatGPT-Plan Resets verfügbar sind, werden mit **Einen Reset nutzen** die Limits zurückgesetzt. Wenn du auf einer gehosteten Machine nicht bei Codex angemeldet bist, öffnet **Resets aktivieren** stattdessen deine Einrichtungsseite. Andernfalls öffnet **Resets in ChatGPT ansehen** die entsprechende Seite in ChatGPT.

Wird das Limit erreicht, bevor du zum ersten Mal nachsiehst, wird das unter „Aufgaben“ angezeigt. Der erste Durchgang startet automatisch, sobald das Limit zurückgesetzt wird. Wenn das Guthaben des Kontos für einen API-Schlüssel aufgebraucht ist, lade beim Anbieter Guthaben auf. Der erste Durchgang startet dann innerhalb weniger Minuten automatisch. Ein API-Schlüssel ohne auslesbare Nutzungslimits, zum Beispiel ein kostenloser Gemini-Schlüssel, gilt als limitiert, wenn der Anbieter ihn wiederholt ablehnt: Die Arbeit wartet dann zwischen den Versuchen jeweils eine halbe Stunde.

Die Limits eines Schlüssels aus einem kostenlosen Tarif sind für deine Machine zu niedrig. Daran ändert auch Warten nichts. Wenn ein Schlüssel aus einem kostenlosen Tarif oder ein Gemini-Schlüssel, der einen kurzen Test nicht besteht, sein Limit erreicht, wird unter **Braucht dich** angezeigt: „Dein KI-Schlüssel stößt immer wieder an seine Limits, wie es bei Schlüsseln aus kostenlosen Tarifen der Fall ist.“ Verwende einen Schlüssel mit aktivierter Abrechnung. Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“. Mit **Included AI verwenden** wechselst du mit einem Tastendruck.

Wenn dein KI-Anbieter deinen API-Schlüssel ablehnt, bevor du zum ersten Mal nachsiehst, zum Beispiel weil der Schlüssel gelöscht wurde, wartet der erste Durchgang. Unter **Braucht dich** steht dann: „Dein API-Schlüssel funktioniert nicht mehr. Füge einen neuen Schlüssel hinzu oder verwende eine andere KI.“ Auf einer gehosteten Machine öffnet **Wähle deine KI** den Bereich „Deine KI“, in dem du einen neuen Schlüssel einfügst. Mit **Included AI verwenden** wechselst du mit einem Tastendruck. Sobald der neue Schlüssel einen kurzen Test besteht, startet der erste Durchgang automatisch.

Bei anderen Limits fragt dich eine gehostete Machine, die Included AI anbietet, nach Erreichen des Limits einmal: „Dein ChatGPT-Limit ist erreicht. Bis zum Zurücksetzen mit Included AI weitermachen?“ Mit **Included AI verwenden** kann deine Arbeit sofort weitergehen. Dieselbe Meldung wird auch im KI-Schritt deiner Einrichtungsseite angezeigt.

Dein eigenes Modell bleibt dein Hauptmodell: Included AI springt nur ein, solange das Limit gilt. Im Dashboard steht dann zum Beispiel: „Included AI wird verwendet, bis dein ChatGPT-Limit um 18:30 zurückgesetzt wird.“ Nach dem Zurücksetzen übernimmt dein eigenes Modell automatisch wieder. Sobald das monatliche Inklusivkontingent aufgebraucht ist, wartet die Arbeit wie zuvor.

Wenn Included AI dein Hauptmodell ist und das Monatskontingent aufgebraucht wurde, wartet die Arbeit bis zum neuen Monat. Oben im Dashboard steht dann zum Beispiel: „Nutzungslimit für Included AI erreicht. Wird am 1. Jan. zurückgesetzt.“ Wechsle unter **Einstellungen** > **Modell** zu deinem eigenen Modell, um vorher weiterzuarbeiten.

## Mit einem Ersatzmodell

Wenn für deine Machine ein Ersatzmodell mit einem anderen Plan oder Anbieter eingerichtet ist, übernimmt es, sobald ein Limit erreicht ist. Es muss nichts warten. Oben im Dashboard steht dann: „ChatGPT-Limit erreicht, Ersatzmodell wird verwendet.“ Wenn das Ersatzmodell nicht mehr funktioniert, wird die Arbeit wieder pausiert.

## Hauptmodell ändern

Das Hauptmodell wird für den Rest von The Machine verwendet. Auf einer gehosteten Machine änderst du es auf deiner Einrichtungsseite unter „Deine KI“ oder mit **Anmeldung ändern** unter **KI**. Auf deinem eigenen Computer findest du weitere Infos unter [ChatGPT](chatgpt.md), [Mistral](mistral.md) und in der [Modellübersicht](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
