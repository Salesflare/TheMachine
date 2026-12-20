---
title: Wear OS-App für deine Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) – alles auf deiner Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deiner gekoppelten Android-Handy-App. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Von dort aus wird deine Machine kontaktiert.

## Einrichten

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, steht auf der Uhr **Wird aktualisiert…**.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben** sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Um stattdessen zu tippen, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als digitale Assistentin fest, die sich per langem Drücken auf deiner Uhr öffnen lässt. Drücke dann lange und frag etwas. Auf einige häufige Fragen gibt die Uhr in etwa einer Sekunde eine Antwort. Dafür nutzt sie Aufgaben und Meetings, die bereits auf deiner Uhr sind, und ruft keine KI auf:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** anstehen und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Heute fällige oder überfällige Aufgaben.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Alles andere, wonach du fragst, startet sofort **Sprechen**. Stell die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe hinzugefügt.

## Live am Handgelenk sprechen

Tippe auf **Sprechen** auf dem Hauptbildschirm oder auf die Kachel **Sprechen**. Du kannst auch der Assistentin, die sich per langem Drücken öffnet, etwas anderes fragen. Dadurch wird das vollständige Sprechen in der Seitenleiste gestartet. Es geht mit **Für dich** die Aufgaben der Reihe nach durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Tu es“ und „Melde einen Fehler“. Weitere Infos findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für Audio werden das Mikrofon und der Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach darüber, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird es beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** und setzt dasselbe Gespräch fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Hier beenden und starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** anstehen. Die Zahl ist dieselbe wie in der App unter **Für dich**. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die drei obersten Aufgabentitel. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App angezeigt. Fragen aus deiner Fleet und Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht, wie viele es sind.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur über das Vorlesen und Bestätigen in Sprechen oder auf deinem Handy oder Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach neuen Aufgaben. Dein Handy überträgt aktuelle Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, selbst wenn die Handy-App geschlossen ist. Wenn Aufgaben älter sind, fragt das Öffnen der Uhren-App, der Kachel oder der Komplikation dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf **Meeting aufnehmen** auf der Uhr oder auf der Kachel **Sprechen**. Auf dem Bildschirm wirst du daran erinnert, den anderen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Aktivitätsanzeige auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht dieselbe Aufnahme weiter.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das zeitlich damit überlappt (nur wenn es genau ein solches Meeting gibt), und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn sich kein Meeting damit überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen von deiner Aufnahme um 14:02** (oder **Notizen aus** gefolgt vom Namen des Meetings) öffnet sie. Ein nächster Schritt, um den sich sonst niemand kümmert, gehört dir.

Das Audio wird von der Uhr und dem Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Es geht an keine Dritten außer an den für deine Machine konfigurierten KI-Anbieter.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in `config.json` deiner Machine aktivieren. Es ist sonst nirgends verfügbar. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Ein Tippen pausiert das Zuhören und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird es beendet.

Die Uhr behält nur Sprache: Geräusche mit der Tonhöhe einer sprechenden Person. Jeder Sprachabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird wie eine Meeting-Aufnahme an deine Machine gesendet. Ein Abschnitt während eines Kalender-Meetings wird zu dessen Notizen hinzugefügt. Für alle anderen Abschnitte werden eigene Notizen und Aufgaben erstellt.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr sowie kurze Töne verlassen die Uhr nie. Das Audio jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine es erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicher freizugeben, lässt Android eine App das Mikrofon nicht selbst wieder einschalten. Auf dem Zifferblatt und in den Benachrichtigungen zeigt die Uhr dann **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Ein Tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Das Mikrofon bleibt den ganzen Tag eingeschaltet und verbraucht dadurch Akku. Unter **Zuhören beenden** zeigt die Uhr den Akkustand zu Beginn des Zuhörens und jetzt sowie nach 15 Minuten den Verbrauch pro Stunde an. Nachdem du das Zuhören beendet hast, bleibt der letzte Messwert stehen. Informiere die Menschen um dich herum, wenn das Zuhören aktiv ist.

## Wenn dein Handy nicht da ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** live ist das Handy erforderlich. Es startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben privat auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald sich dein Handy wieder verbindet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und versuchen es erneut.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy inzwischen bei einer anderen Machine angemeldet ist, verwirft die Uhr den Inhalt und teilt dir das mit, statt ihn dorthin zu senden.
