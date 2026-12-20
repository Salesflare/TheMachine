---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) – alles auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App, und das Handy kommuniziert mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, auch wenn du die Handy-App nicht öffnest. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was erledigt werden muss. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie über **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sie wird an deine Machine gesendet, sobald dein Handy wieder verbunden ist.

## Sofortige Antworten

Lege The Machine als digitale Assistentinnen-App fest, die bei langem Drücken auf deiner Uhr gestartet wird. Drücke lange und stell deine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet, basierend auf den Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Aufruf:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** offen sind und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie über **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzusprechen. Alles andere, wonach du fragst, startet sofort **Sprechen**. Stell die Frage dann dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe hinzugefügt zu werden.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Oder frag die Assistentin beim langen Drücken etwas anderes, um das vollständige Sprechen in der Seitenleiste zu starten. Es geht die Aufgaben unter **Für dich** nacheinander durch, liest Entwürfe und bearbeitet sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt Befehle wie „mach es“ und „einen Fehler melden“. Weitere Infos findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für Audio werden das Mikrofon und der Lautsprecher der Uhr verwendet oder, falls verbunden, Bluetooth-Ohrhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird es beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Gespräch fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** offen sind. Es ist dieselbe Anzahl, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die drei obersten Aufgabentitel an. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Fragen aus deiner Fleet und Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Am Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Sprechen oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht in festen Abständen nach Aktualisierungen. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meeting-Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Aktivitätsanzeige auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht die Aufnahme weiter.

Das Audio wird in 30-Sekunden-Abschnitten an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das zeitgleich stattfindet (aber nur, wenn es genau ein solches Meeting gibt), und erstellt Meeting-Notizen und Nachfassaufgaben. Gibt es kein einziges zeitgleich stattfindendes Meeting, werden die Notizen als deine eigenen gespeichert.

Wenn die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Namen des Meetings) öffnet sie. Ein nächster Schritt, um den sich noch niemand gekümmert hat, wird dir zugewiesen.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Abschnitts bestätigt. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Aktiviere es selbst mit `"wear_listen_all_day": true` in `config.json` deiner Machine. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird außerdem das Symbol für eine laufende Aktivität angezeigt. Ein Tippen pausiert die Funktion und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr erfasst nur Sprache: Geräusche mit der Tonhöhe menschlicher Stimmen. Jeder Sprachabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Findet er während eines Kalender-Meetings statt, wird er zu den Notizen dieses Meetings hinzugefügt.

Alles andere wird im Hintergrund als Gespräch gespeichert. Sprachabschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengeführt. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und den Speicher ein, erstellen aber keine Aufgabe „Notizen aus deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast, oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr und kurze Töne verlassen die Uhr nie. Die Audiodaten jedes Abschnitts werden von der Uhr und dem Handy gelöscht, sobald deine Machine sie erhalten hat.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicher freizugeben, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Benachrichtigungen **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Ein Tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Das Mikrofon bleibt den ganzen Tag eingeschaltet und verbraucht dadurch Akku. Unter **Zuhören beenden** zeigt die Uhr den Akkustand zu Beginn des Zuhörens, den aktuellen Stand und nach 15 Minuten den Akkuverbrauch pro Stunde an. Wenn du das Zuhören beendest, bleibt der letzte Wert stehen. Sag den Menschen in deiner Nähe Bescheid, wenn es eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Live-**Sprechen** benötigt das Handy und startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Abschnitte werden sicher auf der Uhr zwischengespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben die Daten in der Warteschlange und die Uhr versucht es erneut.

Eine Aufnahme, die noch gesendet werden muss, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange liegt, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Daten und teilt dir das mit, statt sie dorthin zu senden.
