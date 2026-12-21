---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) – direkt über eine Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Auf der Uhr brauchst du weder eine separate Kopplung noch eine Anmeldung.

Auf der Uhr werden niemals die Adresse deiner Machine, Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was erledigt werden muss. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, wie es auch **Neue Aufgabe** in der App tut. Unter **Hinzugefügt** wird der Titel angezeigt. **Rückgängig** entfernt sie für ein paar Minuten, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal bittet die Uhr um Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, behält die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als Assistenten-App für langes Drücken auf deiner Uhr fest. Drücke lange und stell deine Frage. Auf einige häufige Fragen gibt es in etwa einer Sekunde eine Antwort. Sie basiert auf den Aufgaben und Meetings, die bereits auf deiner Uhr sind, und benötigt keinen KI-Aufruf:

- „Was steht auf meiner Liste?“: Anzahl der Aufgaben unter **Für dich** und die ersten drei Aufgaben.
- „Was kommt als Nächstes?“: die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: das nächste Meeting innerhalb der kommenden 24 Stunden und der Zeitpunkt.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer jeweiligen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um fortzufahren. Alles andere, wonach du fragst, startet sofort **Sprechen**. Stell die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe gespeichert zu werden.

## Direkt am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder in der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistentin für langes Drücken eine andere Frage stellen. So startest du Talk in der Seitenleiste mit allen Funktionen. Talk führt dich nacheinander durch **Für dich**, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung werden Mikrofon und Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird niemals gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm am Laufen. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Wird erneut verbunden…** an und setzt denselben Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Auf der Uhr werden keine Entwürfe angezeigt und sie werden dort auch nicht als gesehen markiert. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie in der App unter **Für dich**. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der ersten 3 Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in der Reihenfolge der App aufgelistet. Fragen aus deinem Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do., fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und die Bestätigung in Talk oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht in festen Zeitabständen nach Updates. Wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, sendet das Handy aktuelle Aufgaben an die Uhr. Das passiert auch, wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder in der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erinnert dich ein Hinweis daran, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie einen laufenden Hinweis auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht die Aufnahme weiter.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das sich damit überschneidet (nur wenn es genau ein solches Meeting gibt), und erstellt Meeting-Notizen und Nachfassaufgaben. Gibt es kein einziges Meeting, das sich mit der Aufnahme überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** öffnest du sie. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, gehört dir.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des auf deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in `config.json` deiner Machine aktivieren. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das entsprechende Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen pausierst du die Aufnahme und schaltest das Mikrofon aus. Mit **Zuhören beenden** stoppst du sie.

Die Uhr erfasst nur Stimmen: Geräusche mit der Tonhöhe einer sprechenden Person, deren Tonhöhe sich wie eine Stimme verändert. Jeder Gesprächsabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Ein Abschnitt während eines Kalender-Meetings wird den Notizen dieses Meetings hinzugefügt.

Alle übrigen Abschnitte werden unauffällig als Gespräche gespeichert: Abschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und das Gedächtnis ein. Es wird aber keine Aufgabe „Notizen von deiner Aufnahme“ erstellt. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für Abschnitte mit nur wenig Stimme und für Musik mit kaum Pausen, wie viel Popmusik. Gespräche aus einem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Bei Gesprächen über Musik, die fast genauso laut ist, klappt das möglicherweise nicht. Jeder Abschnitt wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn Android die App zum Speichersparen beendet, darf die App das Mikrofon nicht selbst wieder einschalten. Auf dem Zifferblatt und in den Benachrichtigungen zeigt die Uhr dann **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Mit einem Tippen startest du das Zuhören erneut. Wenn du es selbst pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Deshalb nimmt die Uhr bei Stille nur Stichproben auf: eine halbe Sekunde lang alle 5 Sekunden, dazwischen sind das Mikrofon ausgeschaltet und die Uhr im Ruhezustand. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Daher werden die ersten 2 oder 3 Sekunden eines Gesprächs meistens nicht aufgenommen, gelegentlich fehlen bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn die Uhr nicht am Handgelenk getragen wird oder der Schlafenszeit- oder Kinomodus aktiv ist. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald du die Uhr wieder trägst, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr meldet Apps, wenn sie abgenommen wird.

Um beim Senden Daten zu sparen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während die Uhr geladen wird, sendet sie die Daten sofort. Deshalb treffen die Notizen erst einige Minuten später ein.

Ein weiteres Experiment, `"listen_richer_notes": true`, sorgt für ausführlichere Notizen. Ein Abschnitt wird nur einem Meeting zugeordnet, an dem du teilnimmst. Nicht einem Meeting, das du abgelehnt hast, einem Termin eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Gibt es zu diesem Meeting ein eigenes Transkript, etwa aus Google Meet, Zoom oder einer anderen Meeting-App, werden die Notizen nach Ende des Meetings daraus erstellt.

Wenn diese Funktion aktiviert ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt einfach „Gespräch“ zu heißen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit auf dem Ladegerät zählt nicht mit. Die Messung beginnt von vorn, sobald du die Uhr vom Ladegerät nimmst. Wenn du das Zuhören beendest, bleibt der letzte Messwert erhalten. Sag den Menschen in deiner Nähe Bescheid, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht da ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Sprechen** ist das Handy erforderlich. Talk startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben privat auf der Uhr gespeichert und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Versand wird erneut versucht.

Eine Aufnahme, die noch auf den Versand wartet, wird niemals automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch auf den Versand wartet, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy inzwischen bei einer anderen Machine angemeldet ist, verwirft die Uhr die Daten und weist dich darauf hin, statt sie an diese Machine zu senden.
