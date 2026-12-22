---
title: Wear OS-Uhr-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (Experiment) – direkt auf deiner Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
Die Wear OS-Begleit-App ist zusammen mit [The Machine für Android](mobile-app.md) bei Google Play erhältlich (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Du musst die Uhr weder separat koppeln noch dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App. Dein Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben kommen automatisch vom Handy auf die Uhr, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben**, die Zifferblattkomplikation **Aufgaben** und die Kachel **The Machine** hinzu (die kleine Machine weiter unten).

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Tippe darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine das Gesagte als Aufgabe hinzu, wie es auch **Neue Aufgabe** in der App tut. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du die Aufgabe mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, tippe auf **Tastatur**. Beim ersten Mal bittet die Uhr um Zugriff aufs Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als Assistentin für langes Drücken auf deiner Uhr fest. Halte die Taste gedrückt und stell deine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet, anhand der Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** warten und die ersten drei.
- „Was kommt als Nächstes?“: Die erste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Heute fällige oder überfällige Aufgaben.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie es **Aufgabe hinzufügen** tut.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um fortzufahren. Bei allen anderen Fragen startet **Sprechen** sofort. Stell die Frage dann dort noch einmal. Wenn du eine der genannten Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt dass daraus eine Aufgabe wird.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistentin per langem Drücken eine andere Frage stellen. So startest du das vollständige Talk in der Seitenleiste. Es geht die Aufgaben unter **Für dich** eine nach der anderen durch, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für Audio werden das Mikrofon und der Lautsprecher der Uhr verwendet oder, falls verbunden, Bluetooth-Kopfhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, während **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Auf der Uhr werden keine Entwürfe angezeigt und sie werden dort auch nicht als gelesen markiert. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Es ist dieselbe Anzahl wie in der App unter **Für dich**. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der ersten drei Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Aufgaben aus deiner Fleet und alle Aufgaben hinter den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Am Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy beziehungsweise Computer.

Um Akku zu sparen, fragt die Uhr nicht nach einem festen Zeitplan nach neuen Daten. Dein Handy überträgt aktuelle Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Sein LED-Gesicht zeigt, was gerade los ist: ruhig mit einer Anzahl der Dinge, die deine Aufmerksamkeit brauchen, beschäftigt, während er Aufgaben vorbereitet, für die du auf **Ausführen** getippt hast, fröhlich, wenn alles erledigt ist, und schlafend, bis dein Handy angemeldet ist. Tippe darauf, um die Uhren-App zu öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt die Anzahl der Dinge, die deine Aufmerksamkeit brauchen, und funktioniert auf jedem Zifferblatt.

### Das The Machine-Zifferblatt

Unter Wear OS 6 bringt die Uhren-App ihr eigenes Zifferblatt mit. Es erscheint nach der Installation der App in der Zifferblattliste. Dein Zifferblatt ändert sich aber nur, wenn du es auswählst. Um es zu verwenden, tippe unten in der Uhren-App auf **The Machine-Zifferblatt verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du Nein gesagt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du dieses Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt Uhrzeit und Datum, die kleine Machine in der Mitte mit einem Symbol für das, was deine Aufmerksamkeit braucht, sowie den Akkustand am unteren Rand. The Machine ist Teil des Zifferblatts und keine austauschbare Komplikation. Tippe darauf, um die Uhren-App zu öffnen. The Machine winkt, wenn du dein Handgelenk hebst, wird beim Vorbereiten von Aufgaben beschäftigt und jubelt, wenn alles erledigt ist. Nach etwa 15 Sekunden ruht sie sich aus, um Akku zu sparen.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Sie zeigen zunächst das Wetter (oder Schritte, wenn kein Wetter verfügbar ist) und deine Herzfrequenz. Halte das Zifferblatt gedrückt und tippe auf **Anpassen**, um sie zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Über den Ring für die Herzfrequenz öffnest du die Herzfrequenz-App deiner Uhr.

Auf einem ständig eingeschalteten Bildschirm wird das Zifferblatt grau und dunkel angezeigt: ohne Leuchten, Farbe oder Bewegung. Uhrzeit, Akku, Ringe und die Anzahl deiner Aufgaben werden weiterhin aktualisiert.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung daran, den anderen Meeting-Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie ein Symbol auf dem Zifferblatt an. Du kannst bis zu 2 Stunden aufnehmen. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** geht dieselbe Aufnahme weiter.

Ist der Akku der Uhr währenddessen leer geworden, hat sie neu gestartet oder wurde aktualisiert? Die Notizen basieren auf dem, was bis dahin aufgenommen wurde (bis zur letzten halben Minute), sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Meeting im Kalender zu, mit dem es sich überschneidet, und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn sich mehrere Meetings überschneiden, wird ein Meeting mit anderen Personen einem Meeting vorgezogen, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link wird einem Meeting ohne Link vorgezogen. Wenn sich kein eindeutiges Meeting zuordnen lässt, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen aus deiner Aufnahme von 14:02 Uhr** (oder **Notizen aus** dem Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** öffnest du sie. Ein nächster Schritt, um den sich sonst niemand kümmert, ist deine Aufgabe.

Sobald deine Machine den Empfang eines Clips bestätigt, wird das Audio sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Drittanbieter außerhalb des auf deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine einschalten. Es ist nirgendwo sonst verfügbar. Danach erscheint auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören**.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** ganz oben auf dem Hauptbildschirm und ist mit einem roten Punkt markiert. Auf dem Zifferblatt wird das entsprechende Symbol angezeigt. Mit einem Tippen pausierst du die Funktion und schaltest das Mikrofon aus. Über **Zuhören beenden** schaltest du sie aus.

Die Uhr behält nur Stimmen: Geräusche mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Gesprächsabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Fällt ein Abschnitt in ein Meeting im Kalender, wird er zu den Notizen dieses Meetings hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert. Abschnitte, zwischen denen höchstens ein paar Minuten liegen, gehören zu einem Gespräch und werden mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe namens „Notizen aus deiner Aufnahme“. Nur ein echter nächster Schritt wird zu einer Aufgabe, zum Beispiel ein Versprechen von dir oder eine Bitte an dich. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für Abschnitte, in denen nur wenig Sprache zu hören ist, sowie für Musik mit kaum Pausen, wie bei vielen Popsongs. Gespräche aus dem Fernseher oder Gespräche mit leiser Musik im Hintergrund werden gespeichert. Gespräche über Musik, die fast genauso laut ist, werden möglicherweise nicht gespeichert. Sobald deine Machine einen Abschnitt erhalten hat, wird dessen Audio von der Uhr und vom Handy gelöscht.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicher freizugeben, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Benachrichtigungen **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Mit einem Tippen kannst du das Zuhören wieder starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, tastet die Uhr deshalb nur die Umgebung ab: alle 5 Sekunden eine halbe Sekunde lang, während das Mikrofon dazwischen ausgeschaltet und die Uhr im Ruhezustand ist. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Daher werden die ersten 2 oder 3 Sekunden eines Gesprächs meist verpasst, manchmal bis zu etwa 5 Sekunden. Kurze Bemerkungen wären ohnehin nicht gespeichert worden.

Das Mikrofon schaltet sich auch automatisch aus, wenn die Uhr nicht am Handgelenk ist, der Schlafenszeitmodus oder der Kinomodus aktiviert ist. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald die Uhr wieder am Handgelenk ist, hört sie automatisch weiter zu. Nicht jede Uhr informiert Apps darüber, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel der ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während die Uhr lädt, wird es sofort gesendet. Deshalb treffen die Notizen einige Minuten später ein.

Ein zweites Experiment obendrauf, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Abschnitt wird nur einem Meeting zugeordnet, an dem du teilnehmen wirst: niemals einem Meeting, das du abgelehnt hast, einem Meeting einer Kollegin oder eines Kollegen in einem gemeinsamen Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es für dieses Meeting ein eigenes Transkript gibt, etwa von Google Meet, Zoom oder einer anderen Meeting-App, werden die Notizen nach dem Meeting daraus erstellt.

Wenn diese Funktion eingeschaltet ist, erhalten Gespräche außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt einfach „Gespräch“ zu heißen.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet die Sprechenden selbst: Deine Gesprächsbeiträge erscheinen als „Du“, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gegeben hat. Wenn die Meeting-Gäste oder ein laut gesagter Name eine Zuordnung ermöglichen, verwenden die Notizen den Namen.

Deine Machine lernt nur anhand deiner eigenen Spracheingaben, wie du klingst. Verwende die Spracheingabe zunächst insgesamt etwa eine Minute lang. Das Gelernte bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme**, **Löschen** kannst du es löschen. Andere Sprechende werden nur während der Verarbeitung eines Abschnitts erfasst und niemals gespeichert. Dafür verlässt kein Audio deine Machine. Die Zuordnung kann gelegentlich falsch sein, vor allem bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an und anschließend den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit auf dem Ladegerät wird nicht mitgezählt. Die Messung beginnt von vorn, wenn du die Uhr vom Ladegerät nimmst. Nachdem du das Zuhören beendet hast, bleibt der letzte Messwert stehen. Informiere die Menschen um dich herum, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Live **Sprechen** benötigt das Handy und startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie aufgezeichnete Meeting-Clips bleiben privat auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die auf den Versand wartet, wird niemals automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange wartet, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy inzwischen bei einer anderen Machine angemeldet ist, verwirft die Uhr das Element und informiert dich darüber, statt es an diese Machine zu senden.
