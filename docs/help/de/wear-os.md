---
title: Wear OS-Uhren-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deines gekoppelten Android-Handys. Auf der Uhr ist weder eine separate Kopplung noch eine Anmeldung nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr zur Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke sie und sage, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, behält die Uhr die Aufgabe und überträgt sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als Assistentin-App fest, die durch langes Drücken auf deiner Uhr geöffnet wird. Drücke lange und stell deine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet, anhand der Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** offen sind und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, genau wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Jede andere Frage startet sofort **Sprechen**. Stell die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe hinzugefügt zu werden.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm auf **Sprechen** oder auf die Kachel **Sprechen**. Du kannst auch der Assistentin durch langes Drücken eine andere Frage stellen. So startest du den vollständigen Talk in der Seitenleiste. Er geht die Aufgaben unter **Für dich** einzeln durch, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer gestreamt. Dabei läuft die Übertragung über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um Talk zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und nicht stummgeschaltet ist. Der Ton wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Display aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der ganze Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Uhrendisplay und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Entwürfe werden auf der Uhr weder angezeigt noch als gelesen markiert. Du kannst sie selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** offen sind. Es ist dieselbe Zahl, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten 3 Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App angezeigt. Anfragen von deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht, wie viele es sind.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do., fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Das geht nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig automatisch nach Updates. Das Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint die Erinnerung, den anderen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Anzeige auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** läuft dieselbe Aufnahme weiter.

Ist der Akku der Uhr während der Aufnahme leer geworden oder wurde sie neu gestartet oder aktualisiert? Die Notizen enthalten dann alles, was bis dahin aufgenommen wurde (bis zur letzten halben Minute), sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Der Ton wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalender-Meeting zu, das sich zeitlich mit der Aufnahme überschneidet, und erstellt Meeting-Notizen und Nachfassaufgaben. Überschneiden sich mehrere Meetings, wird ein Meeting mit anderen Personen einem Meeting vorgezogen, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link wird einem Meeting ohne Link vorgezogen. Wenn sich kein eindeutiges Meeting zuordnen lässt, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Über **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, den sonst niemand übernommen hat, wird dir zugewiesen.

Der Ton wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine aktivieren. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt an erster Stelle auf dem Hauptbildschirm. Auf dem Zifferblatt ist das Symbol für eine laufende Aktivität zu sehen. Ein Tippen pausiert das Zuhören und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird es beendet.

Die Uhr behält nur Sprache: Töne mit der Tonhöhe einer sprechenden Person, deren Tonhöhe sich wie eine Stimme verändert. Jeder Sprachabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Ein Sprachabschnitt während eines Kalender-Meetings wird zu dessen Notizen hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert. Abschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und den Speicher ein, erstellen aber keine Aufgabe mit dem Titel „Notizen aus deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel ein Versprechen von dir oder eine Bitte an dich. Als Quelle dient das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Töne verlassen die Uhr nie. Das gilt auch für Abschnitte, in denen nur wenig gesprochen wird, und für Musik mit kaum Pausen, wie bei viel Popmusik. Gespräche aus dem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Gespräche über fast genauso laute Musik möglicherweise nicht. Sobald deine Machine einen Sprachabschnitt erhalten hat, wird dessen Ton von der Uhr und dem Handy gelöscht.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicherplatz zu sparen, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Auf dem Zifferblatt und in den Benachrichtigungen zeigt die Uhr dann **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Ein Tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Deshalb hört die Uhr bei Stille nur kurz hin: eine halbe Sekunde lang alle 5 Sekunden. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhemodus. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Deshalb gehen die ersten 2 oder 3 Sekunden eines Gesprächs meist verloren, gelegentlich bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn du die Uhr abnimmst, den Schlafenszeitmodus oder den Kinomodus aktivierst. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald die Uhr wieder an deinem Handgelenk ist, hört sie automatisch weiter zu. Nicht jede Uhr meldet Apps, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr den Ton auf etwa ein Zehntel der Größe (mit einer aktuellen Handy-App) und sendet ihn alle paar Minuten in Paketen statt alle 30 Sekunden. Wenn die Uhr geladen wird, sendet sie sofort. Deshalb treffen die Notizen einige Minuten später ein.

Ein zweites Experiment, `"listen_richer_notes": true`, sorgt für ausführlichere Notizen. Ein Sprachabschnitt wird nur einem Meeting zugeordnet, an dem du teilnehmen wirst, niemals einem Meeting, das du abgelehnt hast, dem Meeting einer Kollegin oder eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn für das Meeting bereits ein eigenes Transkript aus Google Meet, Zoom oder einer anderen Meeting-App vorliegt, werden die Notizen nach dem Meeting daraus erstellt.

Wenn die Funktion aktiviert ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, ordnet zu, wer was gesagt hat. Deine Machine unterscheidet die sprechenden Personen selbst: Deine Gesprächsbeiträge erscheinen als „Du“, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gegeben hat. Wenn die Teilnehmenden des Meetings oder ein laut gesagter Name eindeutig sind, verwenden die Notizen den Namen.

Deine Machine lernt deinen Klang nur anhand deiner eigenen Spracheingaben. Verwende die Spracheingabe zunächst insgesamt etwa eine Minute lang. Das Gelernte bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du es entfernen. Andere Stimmen werden nur während der Verarbeitung eines Sprachabschnitts berücksichtigt und nie gespeichert. Für diesen Vorgang wird kein Ton von deiner Machine übertragen. Die Zuordnung kann gelegentlich falsch sein, besonders bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an und anschließend den Akkustand zu Beginn des Zuhörens und jetzt. Die Zeit am Ladegerät zählt nicht mit. Die Messung beginnt von vorn, sobald du die Uhr vom Ladegerät nimmst. Nachdem du das Zuhören beendet hast, bleibt der letzte Messwert zu sehen. Sag den Menschen in deiner Umgebung Bescheid, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Live-**Sprechen** benötigt das Handy und startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie aufgezeichnete Meeting-Clips werden privat auf der Uhr zwischengespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben die Inhalte in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch nicht gesendet wurde, wird niemals automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch aussteht, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr den Inhalt und weist dich darauf hin, statt ihn dorthin zu senden.
