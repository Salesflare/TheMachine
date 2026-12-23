---
title: Wear OS App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment) – mit einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
Die Wear OS Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Du musst die Uhr weder separat koppeln noch dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen. Du musst dafür die Handy-App nicht öffnen. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen**, **Aufgaben** und **The Machine** (die kleine Machine weiter unten) sowie die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat auch eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, wie **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als App für den digitalen Assistenten deiner Uhr fest. Halte dann die Taste gedrückt und stell deine Frage. Auf einige häufige Fragen antwortet die Uhr in etwa einer Sekunde. Dafür nutzt sie Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Aufruf:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben in **Für dich** warten und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe in **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um fortzufahren. Alles andere, wonach du fragst, startet sofort **Sprechen**. Stell die Frage dann dort noch einmal. Wenn du dieselben Fragen über **Aufgabe hinzufügen** stellst, erhältst du die Antwort, statt eine Aufgabe hinzuzufügen.

## Direkt am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistenzfunktion nach langem Drücken etwas anderes fragen. Dadurch wird die vollständige Seitenleisten-Funktion „Sprechen“ gestartet. Sie geht die Aufgaben unter **Für dich** einzeln durch, liest und ändert Entwürfe, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt Befehle wie „Ausführen“ und „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet die Funktion „Sprechen“ darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; die Funktion „Sprechen“ in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für Audio werden das Mikrofon und der Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält „Sprechen“ auch bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird die Funktion beendet.

Wenn die Verbindung zum Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Gespräch fort. Wenn „Sprechen“ bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), gesendet wird nur nach einer eindeutigen Bestätigung mit Ja. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Entwürfe werden auf der Uhr weder angezeigt noch als gelesen markiert. Du kannst sie selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zum Zifferblatt hinzu, um zu sehen, wie viele Aufgaben in **Für dich** warten. Die Zahl ist dieselbe wie in **Für dich** in der App. Tippe darauf, um die App auf der Uhr zu öffnen. Die Kachel **Aufgaben** zeigt die drei obersten Titel an. In der App listet die Uhren-App alles unter **Für dich** in derselben Reihenfolge wie die App auf. Fragen aus deiner Fleet und Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und das Fälligkeitsdatum zu lesen („Morgen fällig“, „Do., fällig“). Tippe dann auf **Sprechen**, **Erledigen** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Das Senden erfolgt nur über das Vorlesen und die Bestätigung in „Sprechen“ oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht nach einem Zeitplan nach neuen Aufgaben. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Sein LED-Gesicht zeigt, wie es läuft: gelassen mit einer Anzahl der Dinge, die deine Aufmerksamkeit brauchen, ab und zu nachdenklich, während es etwas **Ausführen**, fröhlich, wenn alles erledigt ist, und schlafend, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhren-App zu öffnen.

Wenn die kleine Machine einschläft, weil dein Handy nicht geantwortet hat, versucht sie es von selbst noch einmal und wacht auf, sobald dein Handy antwortet. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt die Anzahl der Dinge, die deine Aufmerksamkeit brauchen, und funktioniert auf jedem Zifferblatt.

### Das Zifferblatt von The Machine

Unter Wear OS 6 enthält die Uhren-App ein eigenes Zifferblatt. Nach der Installation der App erscheint es in der Zifferblattliste. Dein Zifferblatt ändert sich aber nur, wenn du es auswählst. Um es zu verwenden, tippe unten in der Uhren-App auf **Zifferblatt von The Machine verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du Nein gesagt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du das Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt Uhrzeit und Datum, die kleine Machine in der Mitte mit einem Abzeichen für das, was deine Aufmerksamkeit braucht, und unten deinen Akkustand. The Machine ist Teil des Zifferblatts und keine Komplikation, die du austauschen kannst. Tippe darauf, um die Uhren-App zu öffnen. Wenn alles erledigt ist, freut sie sich und ruht sich dann aus, um Akku zu sparen.

Solange etwas deine Aufmerksamkeit braucht, zeigt die Uhr bei jedem Blick etwa drei Sekunden lang eine andere Bewegung: Sie winkt, schaut sich um, streckt sich oder liest. Morgens trinkt sie Kaffee, spät am Abend gähnt sie und am Wochenende hört sie Musik oder gießt eine Pflanze. Wenn nur noch eine oder zwei Aufgaben übrig sind, wiegt sie sich hin und her. Ab und zu gibt es eine Überraschung.

Während deine Machine etwas **Ausführen**, zeigt etwa jeder dritte oder vierte Blick, wie sie arbeitet: Sie tippt, denkt nach oder liest die Zeitung. Die Anzahl bleibt gleich. Die Animation endet, wenn die Arbeit erledigt ist oder nach 10 Minuten, falls der Vorgang länger dauert.

Die beiden Ringe an den Seiten kannst du anpassen. Am Anfang zeigen sie das Wetter (oder die Schrittzahl, wenn keine Wetterdaten verfügbar sind) und deine Herzfrequenz. Halte das Zifferblatt gedrückt und tippe auf **Anpassen**, um sie zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Der Herzfrequenzring öffnet die Herzfrequenz-App deiner Uhr.

Im Always-on-Modus wird das Zifferblatt grau und dunkel: ohne Leuchten, Farbe oder Bewegung. Die kleine Machine behält ihre aktuelle Stimmung bei und hält in einer ihrer Posen mit der angezeigten Anzahl still, freut sich oder schläft. Uhrzeit, Akku, Ringe und Aufgabenanzahl werden weiterhin aktualisiert.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer sowie die Schaltflächen **Pausieren** und **Stoppen**. Auf dem Zifferblatt wird außerdem ein Symbol für die laufende Aufnahme angezeigt. Du kannst bis zu 2 Stunden aufnehmen. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** läuft dieselbe Aufnahme weiter.

Ist der Akku der Uhr während der Aufnahme leer geworden, hat sie neu gestartet oder wurde sie aktualisiert? Sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist, werden Notizen aus dem bis dahin Aufgenommenen erstellt, bis maximal aus der letzten halben Minute. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Meeting im Kalender zu, das zeitgleich stattfindet, und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn sich mehrere Meetings überschneiden, hat ein Meeting mit anderen Personen Vorrang vor einem, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link hat Vorrang vor einem ohne Link. Wenn sich kein eindeutiges Meeting zuordnen lässt, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, den sonst niemand übernommen hat, wird dir zugewiesen.

Sobald deine Machine den Empfang eines Clips bestätigt, wird das Audio sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Aktiviere es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird außerdem das Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen wird das Zuhören pausiert und das Mikrofon ausgeschaltet. Mit **Zuhören beenden** wird es beendet.

Die Uhr behält nur Stimmen: Geräusche mit der Tonhöhe menschlicher Sprache, die sich so verändert wie eine Stimme. Jeder Sprachabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Ein Abschnitt während eines Meetings im Kalender wird den Notizen dieses Meetings hinzugefügt.

Der Rest wird unauffällig als Gespräche gespeichert: Sprachabschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe namens „Notizen aus deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient dann das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, ein gleichmäßiges Summen wie von einem Ventilator oder Kühlschrank sowie kurze Geräusche verlassen die Uhr nie. Auch ein Abschnitt, in dem nur wenig gesprochen wird, oder Musik, die kaum Pausen hat, wie viel Popmusik, wird nicht übertragen. Gespräche aus dem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Gespräche über Musik, die fast genauso laut ist, werden möglicherweise nicht gespeichert. Sobald deine Machine einen Sprachabschnitt empfangen hat, wird dessen Audio von der Uhr und dem Handy gelöscht.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicher freizugeben, erlaubt Android einer App nicht, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Mitteilungen **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Mit einem Tippen kannst du das Zuhören wieder starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Deshalb nimmt die Uhr bei Stille nur Stichproben auf: Sie hört eine halbe Sekunde lang alle 5 Sekunden zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhemodus. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Deshalb verpasst sie meist die ersten 2 oder 3 Sekunden eines Gesprächs, gelegentlich auch bis zu etwa 5 Sekunden. Kurze Äußerungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn die Uhr nicht am Handgelenk ist, der Schlafenszeitmodus oder der Theatermodus aktiv ist. Dann zeigt der Hauptbildschirm **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus** an. Sobald du die Uhr wieder trägst, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr teilt Apps mit, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner Größe (mit einer aktuellen Handy-App). Sie sendet es alle paar Minuten in Paketen statt alle 30 Sekunden und sofort, wenn die Uhr geladen wird. Deshalb kommen die Notizen einige Minuten später.

Ein zweites Experiment, zusätzlich zu diesem, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Sprachabschnitt wird nur einem Meeting zugeordnet, an dem du teilnimmst, niemals einem, das du abgelehnt hast, dem Meeting einer Kollegin oder eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es ein eigenes Transkript des Meetings gibt, etwa aus Google Meet, Zoom oder einer anderen Meeting-App, werden die Notizen nach dem Meeting daraus erstellt.

Wenn das Experiment aktiv ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt einfach „Gespräch“ zu heißen.

Ein drittes Experiment, `"listen_voice_labels": true`, erkennt, wer was gesagt hat. Deine Machine unterscheidet die sprechenden Personen selbst: Deine Gesprächsbeiträge werden als „Du“ angezeigt, die der anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gegeben hat. Wenn die Gäste des Meetings oder ein laut gesagter Name die Person eindeutig erkennen lassen, verwenden die Notizen den Namen.

Deine Stimme wird nur anhand deiner eigenen Spracheingaben gelernt. Verwende die Spracheingabe zuerst insgesamt etwa eine Minute lang. Das Gelernte bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du es löschen. Andere sprechende Personen werden nur während der Verarbeitung eines Sprachabschnitts berücksichtigt und nie gespeichert. Für diesen Vorgang verlässt kein Audio deine Machine. Die Zuordnungen können gelegentlich falsch sein, vor allem bei kurzen Äußerungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit am Ladegerät zählt nicht mit. Der Messwert wird zurückgesetzt, sobald du die Uhr vom Ladegerät nimmst. Nach dem Beenden des Zuhörens bleibt der letzte Messwert stehen. Informiere die Menschen in deiner Nähe, wenn das Zuhören aktiv ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** in Echtzeit ist das Handy erforderlich. Die Funktion startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Erledigen** und **Zurückstellen** sowie aufgenommene Meeting-Clips werden privat auf der Uhr in eine Warteschlange gestellt und automatisch gesendet, sobald sich dein Handy wieder verbindet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und es wird erneut versucht.

Eine Aufnahme, die noch nicht gesendet wurde, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du auf deinem Handy inzwischen bei einer anderen Machine angemeldet bist, verwirft die Uhr die ausstehenden Inhalte und teilt dir das mit, statt sie an diese Machine zu senden.
