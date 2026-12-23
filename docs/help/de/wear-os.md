---
title: Wear OS-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment) mit einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die Anmeldung deines gekoppelten Android-Handys. Du musst die Uhr nicht separat koppeln oder dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine auf deinem Android-Handy über Google Play und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben kommen automatisch von deinem Handy, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben ankommen, steht auf der Uhr **Wird aktualisiert…**.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen**, **Aufgaben** und **The Machine** (die kleine Machine weiter unten) sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, behält die Uhr die Aufgabe. Sie wird an deine Machine gesendet, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als Assistenz-App für langes Drücken auf deiner Uhr fest. Drücke dann lange und stell deine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet. Dafür nutzt die Uhr die Aufgaben und Meetings, die bereits auf ihr gespeichert sind, und ruft keine KI auf:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** warten und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder tippe auf **Sprechen**, um weiterzumachen. Bei allen anderen Fragen startest du sofort **Sprechen**. Stelle die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe gespeichert zu werden.

## Direkt am Handgelenk sprechen

Tippe auf **Sprechen** auf dem Hauptbildschirm oder auf die Kachel **Sprechen**. Du kannst auch der Assistenz-App beim langen Drücken eine andere Frage stellen. So startest du das vollständige Talk in der Seitenleiste. Es geht Aufgabe für Aufgabe durch **Für dich**, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht Personen, Projekte, Meetings und Versprechen heraus, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer übertragen. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um Talk zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wird die Verbindung zu deinem Handy kurz unterbrochen, zeigt die Uhr **Verbindung wird wiederhergestellt…** und setzt dasselbe Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe auf deinem Handy oder Computer selbst lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie bei **Für dich** in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die drei obersten Titel. In der Uhren-App werden alle Aufgaben aus **Für dich** in der Reihenfolge der App aufgelistet. Anfragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und das Fälligkeitsdatum zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht nach einem festen Zeitplan nach neuen Aufgaben. Dein Handy sendet aktualisierte Aufgaben, wenn deine Machine eine Aktualisierung schickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Ihr LED-Gesicht zeigt, wie es läuft: ruhig mit einer Anzahl der Aufgaben, die deine Aufmerksamkeit brauchen, beschäftigt, wenn sie Aufgaben vorbereitet, für die du **Ausführen** gedrückt hast, fröhlich, wenn alles erledigt ist, und schlafend, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhren-App zu öffnen.

Wenn sie einschläft, weil dein Handy nicht geantwortet hat, fragt sie selbstständig erneut nach und wacht auf, sobald dein Handy antwortet. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt die Anzahl der Aufgaben, die deine Aufmerksamkeit brauchen, und funktioniert auf jedem Zifferblatt.

### Das Zifferblatt von The Machine

Unter Wear OS 6 bringt die Uhren-App ein eigenes Zifferblatt mit. Es erscheint nach der Installation der App in deiner Zifferblattliste, aber dein Zifferblatt ändert sich nicht, bis du es auswählst. Um es zu verwenden, drücke unten in der Uhren-App auf **Zifferblatt von The Machine verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du Nein gesagt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du das Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt die Uhrzeit und das Datum, die kleine Machine in der Mitte mit einem Hinweis auf die Aufgaben, die deine Aufmerksamkeit brauchen, sowie unten den Akkustand. The Machine ist Teil des Zifferblatts und keine Komplikation, die du austauschen kannst. Tippe darauf, um die Uhren-App zu öffnen. The Machine winkt, wenn du dein Handgelenk hebst, wird beim Vorbereiten von Aufgaben beschäftigt und freut sich, wenn alles erledigt ist. Nach etwa 15 Sekunden ruht sie sich aus, um Akku zu sparen.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Zuerst zeigen sie das Wetter (oder die Schrittzahl, wenn kein Wetter verfügbar ist) und deine Herzfrequenz. Halte das Zifferblatt gedrückt und drücke auf **Anpassen**, um die Ringe zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Der Ring zur Herzfrequenz öffnet die Herzfrequenz-App deiner Uhr.

Auf einem ständig eingeschalteten Bildschirm wird das Zifferblatt grau und dunkel angezeigt: ohne Leuchten, Farbe oder Bewegung. Die kleine Machine behält ihre Stimmung bei: ruhig mit ihrer Anzahl, beim Nachdenken, jubelnd oder schlafend. Uhrzeit, Akku, Ringe und die Anzahl deiner Aufgaben werden weiterhin aktualisiert.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint die Erinnerung, den anderen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie einen Aktivitätsindikator auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** läuft dieselbe Aufnahme weiter.

Ist der Akku der Uhr währenddessen leer geworden, wurde sie neu gestartet oder aktualisiert? Die Notizen enthalten dann das bis dahin Aufgenommene, bis zu den letzten 30 Sekunden, sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Der Ton wird in 30-Sekunden-Abschnitten an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), gleicht ihn mit dem Kalender-Meeting ab, das sich zeitlich mit der Aufnahme überschneidet, und erstellt Meeting-Notizen und Nachfassaufgaben. Überschneiden sich mehrere Meetings, wird zuerst ein Meeting mit anderen Personen berücksichtigt und danach eines, bei dem du allein bist. Ein Meeting mit Zoom-, Meet- oder Teams-Link wird einem Meeting ohne Link vorgezogen. Lässt sich kein eindeutiges Meeting ermitteln, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen von deiner Aufnahme um 14:02 Uhr** (oder **Notizen aus** dem Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, den sonst niemand übernommen hat, ist deine Aufgabe.

Der Ton wird von der Uhr und dem Handy gelöscht, sobald deine Machine den Empfang jedes Abschnitts bestätigt. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine aktivieren. Es wird nirgendwo sonst angeboten. Danach erscheint auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören**.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Einmal tippen pausiert das Zuhören und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird es beendet.

Die Uhr behält nur Sprache: Geräusche mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Gesprächsabschnitt wird nach einer Minute Stille oder spätestens nach 10 Minuten beendet und an deine Machine gesendet. Ein Abschnitt während eines Kalender-Meetings wird den Notizen dieses Meetings hinzugefügt.

Die übrigen Aufnahmen werden unauffällig als Gespräche gespeichert: Abschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch zusammengeführt, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und das Gedächtnis ein, erzeugen aber keine Aufgabe mit dem Titel „Notizen aus deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, etwa etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, ein gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für einen Abschnitt mit nur wenig Sprache sowie für Musik mit kaum Pausen, etwa viele Pop-Songs. Gespräche aus dem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Gespräche über Musik, die fast genauso laut ist, möglicherweise nicht. Der Ton jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn Android das Zuhören beendet, um Speicher zu sparen, darf die App das Mikrofon nicht selbst wieder einschalten. Dann zeigt die Uhr auf dem Zifferblatt und in Benachrichtigungen **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Einmal tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, nimmt die Uhr deshalb nur stichprobenartig auf: Alle 5 Sekunden hört sie eine halbe Sekunde lang zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhezustand. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Deshalb werden die ersten 2 oder 3 Sekunden eines Gesprächs meistens nicht erfasst, manchmal bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon wird auch automatisch ausgeschaltet, wenn du die Uhr abnimmst, den Schlafenszeitmodus oder den Theatermodus aktivierst. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald die Uhr wieder an deinem Handgelenk ist, hört sie automatisch weiter zu. Nicht jede Uhr teilt Apps mit, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr den Ton auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Version der Handy-App) und sendet ihn alle paar Minuten in Paketen statt alle 30 Sekunden. Während des Ladens wird er sofort gesendet. Deshalb kommen die Notizen einige Minuten später.

Ein zweites Experiment obendrauf, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Abschnitt wird nur einem Meeting hinzugefügt, an dem du teilnimmst. Nie einem, das du abgelehnt hast, dem Meeting einer Kollegin oder eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es für das Meeting ein eigenes Transkript gibt, etwa von Google Meet, Zoom oder einer anderen Meeting-App, werden die Notizen nach dem Meeting daraus erstellt.

Wenn das Experiment aktiviert ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, zeigt, wer was gesagt hat. Deine Machine unterscheidet die Stimmen selbst: Deine Gesprächsbeiträge werden als „Du“ angezeigt, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gemacht hat. Wenn sich die Person anhand der Gäste des Meetings oder eines laut ausgesprochenen Namens eindeutig erkennen lässt, verwenden die Notizen diesen Namen.

Deine Machine lernt deine Stimme nur anhand deiner eigenen Spracheingaben kennen. Verwende die Spracheingabe zuerst insgesamt etwa eine Minute lang. Was sie dabei lernt, bleibt auf deiner Machine. Unter **Einstellungen**, **Allgemein**, **Deine Stimme**, **Löschen** kannst du es löschen. Andere Stimmen werden nur während der Verarbeitung eines Abschnitts gespeichert und danach nie behalten. Für diesen Vorgang verlässt kein Audio deine Machine. Die Zuordnung kann gelegentlich falsch sein, vor allem bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde und danach den Akkustand zu Beginn des Zuhörens und jetzt an. Die Zeit am Ladegerät wird nicht mitgezählt: Der Messwert wird zurückgesetzt, wenn du die Uhr vom Ladegerät nimmst. Nach dem Beenden bleibt der letzte Messwert erhalten. Sag den Personen in deiner Nähe Bescheid, wenn das Zuhören aktiviert ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** in Echtzeit ist das Handy erforderlich. Talk startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie aufgenommene Meeting-Abschnitte bleiben privat auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die noch gesendet werden muss, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange liegt, gehört zu der Machine, bei der dein Handy zum Zeitpunkt der Erstellung angemeldet war. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Aufnahme und teilt dir das mit, statt sie dorthin zu senden.
