---
title: Wear OS-Uhren-App
area: getting-started
summary: Auf einer Wear OS-Uhr Aufgaben per Sprache hinzufügen, sofort Antworten erhalten, mit The Machine sprechen, Meetingnotizen aufnehmen und den ganzen Tag zuhören lassen (ein Experiment).
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die Anmeldung, die auf deinem gekoppelten Android-Handy bereits besteht. Auf der Uhr ist weder eine separate Kopplung noch eine Anmeldung nötig.

Die Uhr speichert niemals die Adresse, Cookies oder Zugangsdaten deiner Machine. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr zur Handy-App. Von dort aus kommuniziert das Handy mit deiner Machine.

## Einrichten

1. Installiere The Machine auf deinem Android-Handy über Google Play und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben**, die Zifferblatt-Komplikation **Aufgaben** und die Kachel **The Machine** hinzu (die kleine Machine, weiter unten).

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie mit **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Möchtest du stattdessen tippen, drück auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine übertragen.

## Sofortige Antworten

Lege The Machine als App für den digitalen Assistenten fest, der durch langes Drücken gestartet wird. Drück dann lange und stell deine Frage. Einige häufige Fragen werden innerhalb von etwa einer Sekunde beantwortet. Die Antworten kommen von Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Anzahl der Aufgaben unter **Für dich** und die ersten drei Aufgaben.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Gibt es etwas Dringendes?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und die Uhrzeit.
- „Füg … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie mit **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Bei allen anderen Fragen startet **Sprechen** sofort. Stell die Frage dort noch einmal. Werden dieselben Fragen über **Aufgabe hinzufügen** gestellt, erhältst du die Antwort, statt eine Aufgabe hinzuzufügen.

## Direkt am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch dem Assistenten, der durch langes Drücken gestartet wird, eine andere Frage stellen. So startest du das vollständige Talk in der Seitenleiste. Es geht deine Aufgaben unter **Für dich** nacheinander durch, liest und ändert Entwürfe, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk, bis du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für den Ton werden Mikrofon und Lautsprecher der Uhr verwendet. Wenn Bluetooth-Ohrhörer verbunden sind, kommen sie stattdessen zum Einsatz. Der Ton wird über dein gekoppeltes Android-Handy übertragen. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Der Ton wird niemals gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm am Laufen. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der vollständige Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Anzahl ist dieselbe wie in der App unter **Für dich**. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der drei obersten Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in der Reihenfolge der App aufgeführt. Anfragen aus deiner Fleet und Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und ihren Fälligkeitstermin zu lesen („Morgen fällig“, „Do., fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Das Senden erfolgt nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nie nach einem festen Zeitplan nach neuen Aufgaben. Deine Machine überträgt aktualisierte Aufgaben, wenn sie ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fordert die Uhr neue Aufgaben von deinem Handy an.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Sein LED-Gesicht zeigt, wie es läuft: entspannt mit einer Anzahl der Dinge, die deine Aufmerksamkeit brauchen, ab und zu nachdenkend, während es eine Aufgabe **Ausführen** soll, fröhlich, wenn alles erledigt ist, und schlafend, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhren-App zu öffnen.

Wenn die kleine Machine einschläft, weil dein Handy nicht geantwortet hat, fragt sie automatisch noch einmal nach und wacht auf, sobald dein Handy antwortet. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt die Anzahl der Dinge, die deine Aufmerksamkeit brauchen, und funktioniert auf jedem Zifferblatt.

### Das Zifferblatt von The Machine

Unter Wear OS 6 bringt die Uhren-App ihr eigenes Zifferblatt mit. Nach der Installation der App wird es in der Zifferblattliste angezeigt. Dein Zifferblatt wird aber nur geändert, wenn du es selbst auswählst. Um es zu verwenden, drück unten in der Uhren-App auf **Zifferblatt von The Machine verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du Nein gesagt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du das Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt Uhrzeit und Datum, die kleine Machine in der Mitte mit einem Abzeichen für Dinge, die deine Aufmerksamkeit brauchen, und unten den Akkustand. Die Machine ist Teil des Zifferblatts und keine Komplikation, die du austauschen kannst. Tippe darauf, um die Uhren-App zu öffnen. Wenn alles erledigt ist, jubelt sie und ruht sich danach aus, um Akku zu sparen.

Solange etwas deine Aufmerksamkeit braucht, zeigt sie jeweils eine Pose und bewegt sich ein wenig, wenn du auf deine Uhr schaust: Sie winkt, liest, streckt sich, trinkt Kaffee oder hört Musik. Alle drei Minuten nimmt sie eine andere Pose ein. Spät am Abend gähnt sie und beschränkt sich auf die entspannten Posen. Am Wochenende kommt ein Schmetterling vorbei.

Während deine Machine eine Aufgabe **Ausführen** soll, arbeitet sie ab und zu: Sie tippt, denkt nach oder liest die Zeitung. Die Anzahl bleibt sichtbar. Sie hört auf, wenn die Arbeit erledigt ist, oder nach 10 Minuten, falls ein Vorgang länger dauert.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Zu Beginn zeigen sie das Wetter (oder Schritte, wenn keine Wetterdaten verfügbar sind) und deine Herzfrequenz. Halte das Zifferblatt gedrückt und tippe auf **Anpassen**, um sie zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Der Herzfrequenzring öffnet die Herzfrequenz-App deiner Uhr.

Auf einem Always-on-Bildschirm wird das Zifferblatt grau und dunkel: ohne Leuchten, Farbe oder Bewegung. Die kleine Machine behält ihre aktuelle Pose und Stimmung bei: entspannt mit ihrer Anzahl, jubelnd oder schlafend. Uhrzeit, Akkustand, Ringe und die Anzahl deiner Aufgaben werden weiterhin aktualisiert.

## Meetingnotizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meetingteilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie ein Symbol für eine laufende Aktivität auf dem Zifferblatt. Die Aufnahme dauert höchstens 2 Stunden. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** geht die Aufnahme weiter.

Ist der Akku der Uhr mitten in der Aufnahme leer geworden, hat sie neu gestartet oder wurde sie aktualisiert? Die Notizen basieren auf dem bis dahin Aufgenommenen, bis zu den letzten 30 Sekunden. Sie werden erstellt, sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um sie sofort zu senden.

Der Ton wird in 30-Sekunden-Abschnitten an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Meeting im Kalender zu, das sich zeitlich damit überschneidet, und erstellt Meetingnotizen und Nachfassaufgaben. Überschneiden sich mehrere Meetings, wird ein Meeting mit anderen Personen gegenüber einem Meeting bevorzugt, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link wird gegenüber einem ohne Link bevorzugt. Lässt sich kein eindeutiges Meeting zuordnen, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen von deiner Aufnahme um 14:02** (oder **Notizen aus** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich niemand sonst gekümmert hat, wird dir zugewiesen.

Der Ton wird von der Uhr und dem Handy gelöscht, sobald deine Machine den Empfang jedes Abschnitts bestätigt. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine einschalten. Es wird sonst nirgends angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, wird **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm angezeigt. Auf dem Zifferblatt erscheint das Symbol für eine laufende Aktivität. Ein Tippen pausiert die Wiedergabe und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr zeichnet nur Stimmen auf: Töne mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Sprachabschnitt wird nach einer Minute Stille oder spätestens nach 10 Minuten an deine Machine gesendet. Ein Abschnitt während eines Kalendermeetings wird den Notizen dieses Meetings hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert. Abschnitte, zwischen denen höchstens ein paar Minuten liegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und den Speicher ein, erstellen aber keine Aufgabe „Notizen von deiner Aufnahme“. Nur echte Nachfassaufgaben werden zu Aufgaben, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient dabei das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, ein gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank sowie kurze Geräusche verlassen die Uhr nie. Das gilt auch für einen Abschnitt, in dem nur wenig Stimme zu hören ist, und für Musik mit kaum Pausen, etwa viele Popsongs. Gespräche aus dem Fernseher oder leise im Hintergrund laufende Musik werden gespeichert. Gespräche über Musik, die fast genauso laut ist, werden möglicherweise nicht gespeichert. Der Ton jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicherplatz zu sparen, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Auf dem Zifferblatt und in den Mitteilungen wird dann **Zuhören nach einem Update beendet** (oder nach einem Neustart) angezeigt. Mit einem Tippen kannst du das Zuhören wieder starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Deshalb nimmt die Uhr in stillen Momenten nur Stichproben auf: Sie hört jede 5 Sekunden eine halbe Sekunde lang zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhezustand. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Deshalb werden die ersten 2 oder 3 Sekunden eines Gesprächs normalerweise nicht aufgenommen, manchmal fehlen bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich auch automatisch aus, wenn die Uhr nicht am Handgelenk getragen wird, der Schlafenszeitmodus aktiv ist oder der Theatermodus eingeschaltet ist. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald du die Uhr wieder trägst, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr meldet Apps, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr den Ton auf etwa ein Zehntel der ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet ihn gebündelt alle paar Minuten statt alle 30 Sekunden. Während des Ladens wird er sofort gesendet. Deshalb kommen die Notizen einige Minuten später.

Ein zweites Experiment, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Abschnitt wird nur einem Meeting zugeordnet, an dem du teilnehmen wirst. Niemals einem Meeting, das du abgelehnt hast, dem Meeting eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es für dieses Meeting ein eigenes Transkript aus Google Meet, Zoom oder einer anderen Meeting-App gibt, werden die Notizen nach Ende des Meetings daraus erstellt.

Wenn dieses Experiment eingeschaltet ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der das Thema beschreibt, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet die Sprechenden selbst: Deine Beiträge werden als „Du“ bezeichnet, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gemacht hat. Wenn die Gäste des Meetings oder ein laut gesagter Name eindeutig sind, verwenden die Notizen diesen Namen.

Deine Machine lernt deine Stimme nur anhand deiner eigenen Spracheingaben. Verwende die Spracheingabe zuerst insgesamt etwa eine Minute lang. Das Gelernte bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme**, **Löschen** kannst du es löschen. Andere Sprechende werden nur während der Verarbeitung eines Abschnitts berücksichtigt und niemals gespeichert. Für diesen Vorgang verlässt kein Ton deine Machine. Die Zuordnungen können gelegentlich falsch sein, vor allem bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit auf dem Ladegerät wird nicht mitgezählt. Die Messung beginnt von vorn, wenn du die Uhr vom Ladegerät nimmst. Wenn du das Zuhören beendest, bleibt der letzte Messwert erhalten. Sag den Menschen um dich herum Bescheid, wenn das Zuhören eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Live-**Sprechen** erfordert ein Handy und startet erst wieder, wenn es verbunden ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgezeichnete Meetingabschnitte werden privat auf der Uhr gespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die noch nicht gesendet wurde, wird niemals automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch aussteht, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du auf deinem Handy inzwischen bei einer anderen Machine angemeldet bist, verwirft die Uhr die ausstehenden Daten und teilt dir das mit, statt sie an diese Machine zu senden.
