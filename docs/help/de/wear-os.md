---
title: Wear OS-Uhren-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment) auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
Die Begleit-App für Wear OS ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deiner gekoppelten Android-Handy-App. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drück auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff aufs Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder verbunden ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Richte The Machine als App für den digitalen Assistenten deiner Uhr ein, der durch langes Drücken gestartet wird. Drück lange und stell eine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet, anhand der Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** warten, und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eingestellten Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Bei allen anderen Fragen startet **Sprechen** sofort. Stell die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe hinzugefügt zu werden.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch dem Assistenten, den du durch langes Drücken startest, eine andere Frage stellen. So startest du die vollständige Talk-Seitenleiste. Sie geht die Aufgaben unter **Für dich** nacheinander durch, liest und bearbeitet Entwürfe, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt die Befehle „Ausführen“ und „Fehler melden“. Weitere Infos findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Kopfhörer übertragen. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und nicht stummgeschaltet ist. Der Ton wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Talk-Gespräch fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der vollständige Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zeigt den Countdown auf dem Zifferblatt und per Sprache an. Zu lange Entwürfe warten, bis du dein Handy oder deinen Computer verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zum Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die App zeigt unter **Für dich** dieselbe Anzahl an. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der ersten drei Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgeführt. Anfragen aus deiner Fleet und Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Fällig am Do.“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Der Versand ist nur über das Vorlesen und Bestätigen in Talk oder über dein Handy oder deinen Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach Updates. Dein Handy überträgt aktuelle Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als das sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer sowie die Schaltflächen **Pausieren** und **Stoppen** an. Auf dem Zifferblatt erscheint eine Anzeige für die laufende Aufnahme. Du kannst bis zu 2 Stunden aufnehmen. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** läuft dieselbe Aufnahme weiter.

Der Ton wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalender-Meeting zu, das sich zeitlich damit überschneidet (nur, wenn genau ein Meeting infrage kommt), und erstellt Meeting-Notizen und Nachfassaufgaben. Gibt es kein überschneidendes Meeting, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** öffnest du sie. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, wird dir zugewiesen.

Der Ton wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Drittanbieter außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in deiner Machine unter `config.json` einschalten. An anderen Stellen wird es nicht angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen pausierst du die Funktion und schaltest das Mikrofon aus. Mit **Zuhören beenden** beendest du sie.

Die Uhr behält nur Sprache: Geräusche mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Sprachabschnitt endet nach einer Minute Stille oder nach 10 Minuten und wird an deine Machine gesendet. Ein Abschnitt, der während eines Kalender-Meetings aufgenommen wird, wird zu den Notizen des Meetings hinzugefügt.

Alles andere wird unauffällig als Gespräch gespeichert. Sprachabschnitte, die nur wenige Minuten oder weniger auseinanderliegen, werden zu einem Gespräch zusammengeführt, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe „Notizen aus deiner Aufnahme“. Nur ein konkreter nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für Abschnitte, die nur wenig Sprache enthalten. Der Ton jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicher freizugeben, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. In diesem Fall zeigt die Uhr auf dem Zifferblatt und in den Benachrichtigungen **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Mit einem Tippen startest du das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Das Mikrofon bleibt den ganzen Tag eingeschaltet und verbraucht daher Akku. Um den Verbrauch zu senken, komprimiert die Uhr den Ton auf etwa ein Zehntel seiner Größe (mit einer aktuellen Handy-App) und sendet ihn gebündelt alle paar Minuten statt alle 30 Sekunden. Während das Handy geladen wird, sendet sie ihn sofort. Daher sind die Notizen ein paar Minuten später verfügbar.

Unter **Zuhören beenden** zeigt die Uhr den Akkustand zu Beginn des Zuhörens und den aktuellen Akkustand an. Nach 15 Minuten wird auch der stündliche Akkuverbrauch angezeigt. Wenn du das Zuhören beendest, bleibt der letzte Wert stehen. Sag den Personen in deiner Nähe Bescheid, wenn das Zuhören eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Sprechen** ist das Handy erforderlich. Talk startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben geschützt auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Versand wird erneut versucht.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch aussteht, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr es und teilt dir das mit, statt es dorthin zu senden.
