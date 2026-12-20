---
title: Wear OS-Uhren-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) mit einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
Die Wear OS-Begleit-App ist Teil von [The Machine für Android](mobile-app.md) bei Google Play (Wear OS 4 und höher). Sie verwendet die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Du musst die Uhr weder separat koppeln noch dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, wird auf der Uhr **Wird aktualisiert…** angezeigt.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, so wie mit **Neue Aufgabe** in der App. Unter **Hinzugefügt** siehst du den Titel. Einige Minuten lang kannst du die Aufgabe mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Ist dein Handy nicht in der Nähe, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als Assistentinnen-App für langes Drücken auf deiner Uhr fest. Drücke lange und frag etwas. Auf einige häufige Fragen erhältst du in etwa einer Sekunde eine Antwort, basierend auf den Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** liegen und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Heute fällige oder überfällige Aufgaben.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Für dich**, um fortzufahren. Bei allen anderen Fragen startet **Sprechen** sofort. Stell deine Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe hinzugefügt zu werden.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistentin, die du durch langes Drücken aufrufst, eine andere Frage stellen. Dadurch wird das vollständige Sprechen in der Seitenleiste gestartet. Es geht die Aufgaben unter **Für dich** nacheinander durch, liest Entwürfe vor und bearbeitet sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht Personen, Projekte, Meetings und Versprechen heraus, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für Audio werden das Mikrofon und der Lautsprecher der Uhr verwendet oder, falls verbunden, Bluetooth-Kopfhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen auch bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird die Sitzung beendet.

Wird die Verbindung zu deinem Handy kurz unterbrochen, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Gespräch fort. Ist Sprechen bereits auf deinem Computer geöffnet, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Zifferblatt und per Sprache herunter. Zu lange Entwürfe warten auf den Bildschirm deines Handys oder Computers.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** liegen. Die Zahl ist dieselbe, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die ersten drei Aufgabentitel. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Anfragen aus deiner Fleet und Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und die Bestätigung in Sprechen oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach Updates. Dein Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Öffnest du die Uhren-App, die Kachel oder die Komplikation für Aufgaben, die älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint die Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr bis zu zwei Stunden lang einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Aktivitätsanzeige auf dem Zifferblatt. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht dieselbe Aufnahme weiter.

Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, mit dem es sich überschneidet (nur wenn genau ein Meeting infrage kommt), und erstellt Meeting-Notizen und Nachfassaufgaben. Gibt es kein einziges überschneidendes Meeting, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen von deiner Aufnahme um 14:02** (oder **Notizen aus** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Über **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich noch niemand gekümmert hat, wird dir zugewiesen.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des von dir für deine Machine eingerichteten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Dies ist ein Experiment und standardmäßig deaktiviert. Du kannst es selbst mit `"wear_listen_all_day": true` in deiner Machine unter `config.json` aktivieren. Es wird nirgendwo sonst angeboten. Danach erscheint auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören**.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen pausierst du die Funktion und schaltest das Mikrofon aus. Mit **Zuhören beenden** beendest du sie.

Die Uhr erfasst nur Sprache: Geräusche mit der Tonhöhe menschlicher Sprache. Jeder Sprachabschnitt wird an deine Machine gesendet, sobald eine Minute Stille vergangen ist oder nach 10 Minuten. Fällt ein Sprachabschnitt in die Zeit eines Kalender-Meetings, wird er zu dessen Notizen hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert: Sprachabschnitte, die nur wenige Minuten oder kürzer auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengeführt. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe namens „Notizen von deiner Aufnahme“. Nur tatsächliche Nachfassaktionen werden zu Aufgaben, etwa etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr und kurze Töne verlassen die Uhr nie. Der Ton jedes Sprachabschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicherplatz freizugeben, erlaubt Android einer App nicht, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Mitteilungen **Zuhören nach einem Update beendet** (oder nach einem Neustart beendet) an. Mit einem Tippen startest du das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Das Mikrofon bleibt den ganzen Tag eingeschaltet und verbraucht dadurch Akku. Unter **Zuhören beenden** zeigt die Uhr den Akkustand zu Beginn des Zuhörens und den aktuellen Akkustand an. Nach 15 Minuten zeigt sie außerdem den Akkuverbrauch pro Stunde an. Wenn du das Zuhören beendest, bleibt der letzte Wert sichtbar. Sag den Menschen in deiner Nähe Bescheid, wenn das Mikrofon eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Ist dein Handy nicht in der Nähe, zeigt die Uhr **Handy nicht verbunden** an. Live **Sprechen** benötigt das Handy und startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben privat in der Warteschlange auf der Uhr und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Ist deine Machine nicht erreichbar, bleiben sie in der Warteschlange und die Uhr versucht es erneut.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange wartet, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Bist du auf deinem Handy inzwischen bei einer anderen Machine angemeldet, verwirft die Uhr die Einträge und teilt dir das mit, statt sie dorthin zu senden.
