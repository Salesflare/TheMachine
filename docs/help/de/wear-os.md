---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment), direkt von deiner Wear OS-Uhr aus.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
Die Wear OS-Begleit-App ist zusammen mit [The Machine für Android](mobile-app.md) bei Google Play erhältlich (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deiner gekoppelten Android-Handy-App. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Dein Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy auf die Uhr übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben ankommen, wird auf der Uhr **Wird aktualisiert…** angezeigt.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben**, die Zifferblatt-Komplikation **Aufgaben** und die Kachel **The Machine** hinzu (die kleine Machine weiter unten).

## Aufgabe per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, so wie **Neue Aufgabe** in der App. Unter **Hinzugefügt** siehst du den Titel. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drück auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff aufs Mikrofon.

Wenn dein Handy nicht in der Nähe ist, behält die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als App für den digitalen Assistenten auf deiner Uhr fest. Halte die Taste lange gedrückt und frag etwas. Einige häufige Fragen werden in etwa einer Sekunde beantwortet. Dafür werden Aufgaben und Meetings verwendet, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben in **Für dich** warten, und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe in **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting in den kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Alles andere, wonach du fragst, startet sofort **Sprechen**. Frag dort einfach noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe gespeichert.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch den Assistenten durch langes Drücken etwas anderes fragen. So startest du die vollständige Seitenleisten-Version von Talk. Sie geht **Für dich** Aufgabe für Aufgabe durch, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer gestreamt. Das Streaming läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, während **Live** aktiv und nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zeigt auf dem Bildschirm der Uhr und per Sprache einen Countdown an. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Auf der Uhr werden Entwürfe weder angezeigt noch als gelesen markiert. Du kannst sie selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben in **Für dich** warten. Es wird dieselbe Anzahl angezeigt wie bei **Für dich** in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten drei Aufgaben. In der Uhren-App werden alle Aufgaben aus **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Anfragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste wird angezeigt, wie viele es sind.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig automatisch nach Updates. Dein Handy sendet neue Aufgaben, wenn deine Machine ein Update schickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, selbst wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, wird dein Handy nach neuen gefragt.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. An ihrem LED-Gesicht erkennst du, was los ist: Sie ist ruhig und zeigt an, was deine Aufmerksamkeit braucht, denkt hin und wieder nach, während sie **Ausführen** bearbeitet, freut sich, wenn alles erledigt ist, und schläft, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhren-App zu öffnen.

Wenn sie einschläft, weil dein Handy nicht geantwortet hat, fragt sie von selbst noch einmal nach und wacht auf, sobald dein Handy antwortet. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt an, was deine Aufmerksamkeit braucht, und funktioniert auf jedem Zifferblatt.

### Zifferblatt von The Machine

Unter Wear OS 6 bringt die Uhren-App ihr eigenes Zifferblatt mit. Es erscheint nach der Installation der App in deiner Zifferblattliste. Dein Zifferblatt ändert sich aber nur, wenn du es auswählst. Um es zu verwenden, drück unten in der Uhren-App auf **Zifferblatt von The Machine verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du Nein gesagt hast, wähl es stattdessen in der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du das Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt Uhrzeit und Datum, die kleine Machine in der Mitte mit einem Abzeichen für das, was deine Aufmerksamkeit braucht, und unten den Akkustand. The Machine ist Teil des Zifferblatts und keine austauschbare Komplikation. Tippe auf sie, um die Uhren-App zu öffnen. Wenn alles erledigt ist, jubelt sie und ruht sich dann aus, um Akku zu sparen.

Solange etwas deine Aufmerksamkeit braucht, bewegt sie sich, wenn du auf deine Uhr schaust: Sie winkt, liest, streckt sich oder jongliert. Beim nächsten Blick macht sie dort weiter, wo sie aufgehört hat. Morgens trinkt sie Kaffee, am späten Abend gähnt sie und am Wochenende hört sie Musik oder gießt eine Pflanze.

Während deine Machine **Ausführen** bearbeitet, ist sie ab und zu bei der Arbeit: Sie tippt, denkt nach oder liest die Zeitung. Die Anzahl bleibt stehen. Sie hört auf, wenn die Arbeit erledigt ist, oder nach 10 Minuten, falls ein Vorgang länger dauert.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Am Anfang zeigen sie das Wetter (oder die Schritte, wenn keine Wetterdaten verfügbar sind) und deine Herzfrequenz. Halte das Zifferblatt gedrückt und drück auf **Anpassen**, um sie zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Der Herzfrequenzring öffnet die Herzfrequenz-App deiner Uhr.

Auf einem Always-on-Bildschirm wird das Zifferblatt grau und dunkler: ohne Leuchten, Farbe oder Bewegung. Die kleine Machine behält ihre Stimmung bei: ruhig mit ihrer Anzahl, jubelnd oder schlafend. Uhrzeit, Akku, Ringe und die Anzahl deiner Aufgaben werden weiterhin aktualisiert.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Aktivitätsanzeige auf dem Zifferblatt. Du kannst bis zu 2 Stunden aufnehmen. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** wird dieselbe Aufnahme fortgeführt.

Ist der Akku der Uhr mitten in der Aufnahme leer geworden, hat sie neu gestartet oder wurde sie aktualisiert? Die Notizen enthalten dann alles, was bis dahin aufgenommen wurde (bis zur letzten halben Minute), sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Das Audio wird in 30-Sekunden-Clips an dein Handy gestreamt. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Meeting im Kalender zu, das zeitlich damit überlappt, und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn sich mehrere Meetings überschneiden, wird ein Meeting mit anderen Personen einem Meeting vorgezogen, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link wird einem Meeting ohne Link vorgezogen. Gibt es kein eindeutiges Meeting, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** öffnest du sie. Ein nächster Schritt, den sonst niemand übernommen hat, ist deiner.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in deiner Machine unter `config.json` einschalten. Es wird sonst nirgendwo angeboten. Danach wird auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören** angezeigt.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Ein Tippen pausiert die Aufnahme und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr nimmt nur Stimmen auf: Geräusche mit der Tonhöhe einer sprechenden Person und mit einer Tonhöhe, die sich wie eine Stimme verändert. Jeder Gesprächsabschnitt endet nach einer Minute Stille oder nach 10 Minuten und wird an deine Machine gesendet. Ein Gesprächsabschnitt während eines Kalender-Meetings wird zu den Notizen dieses Meetings hinzugefügt.

Die übrigen Aufnahmen werden unauffällig als Gespräche gespeichert. Gesprächsabschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und den Speicher ein, erstellen aber keine Aufgabe mit dem Titel „Notizen aus deiner Aufnahme“. Nur ein echter nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Auch Gesprächsabschnitte mit nur wenig Sprache und Musik, die kaum Pausen hat, wie viel Popmusik, werden nicht gesendet. Gespräche aus dem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Gespräche über Musik, die fast genauso laut ist, möglicherweise nicht. Das Audio jedes Gesprächsabschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine es erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicherplatz zu sparen, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Benachrichtigungen **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Mit einem Tippen wird das Zuhören wieder gestartet. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Deshalb nimmt die Uhr bei Stille nur kurze Proben auf: alle 5 Sekunden eine halbe Sekunde lang. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr schläft. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Daher werden die ersten 2 oder 3 Sekunden eines Gesprächs normalerweise verpasst, manchmal bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon wird auch automatisch ausgeschaltet, wenn die Uhr nicht am Handgelenk ist oder der Schlafenszeit- oder Kinomodus aktiv ist. Auf dem Hauptbildschirm wird dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus** angezeigt. Sobald die Uhr wieder am Handgelenk ist, hört sie von selbst weiter zu. Nicht jede Uhr teilt Apps mit, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während die Uhr geladen wird, sendet sie sofort. Deshalb kommen die Notizen einige Minuten später.

Ein zweites Experiment, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Gesprächsabschnitt wird nur einem Meeting zugeordnet, an dem du teilnimmst. Nie einem Meeting, das du abgelehnt hast, einem Meeting einer Kollegin oder eines Kollegen in einem gemeinsamen Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es für das Meeting ein eigenes Transkript gibt, etwa aus Google Meet, Zoom oder einer anderen Meeting-App, werden die Notizen nach Ende des Meetings daraus erstellt.

Wenn das Experiment aktiviert ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der beschreibt, worum es ging, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet die Sprecherinnen und Sprecher selbst: Deine Wortbeiträge werden als „Du“ angezeigt, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gemacht hat. Wenn die Gäste des Meetings oder ein laut ausgesprochener Name klar erkennen lassen, um wen es geht, verwenden die Notizen den Namen.

Deine Machine lernt deine Stimme nur über deine eigene Spracheingabe kennen. Verwende sie zuerst insgesamt etwa eine Minute lang. Was sie dabei lernt, bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du es löschen. Andere Sprecherinnen und Sprecher werden nur verarbeitet, nicht gespeichert. Dafür verlässt kein Audio deine Machine. Die Zuordnung kann gelegentlich falsch sein, vor allem bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an. Außerdem wird der Akkustand zu Beginn des Zuhörens und jetzt angezeigt. Die Zeit am Ladegerät zählt nicht mit. Der Messwert wird zurückgesetzt, wenn du die Uhr vom Ladegerät nimmst. Wenn du das Zuhören beendest, bleibt der letzte Messwert stehen. Sag den Menschen in deiner Nähe Bescheid, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Live-**Sprechen** erfordert das Handy und startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben sicher auf der Uhr in der Warteschlange. Sobald dein Handy wieder verbunden ist, werden sie automatisch gesendet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und versuchen es erneut.

Eine Aufnahme, die noch nicht gesendet wurde, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du jetzt auf deinem Handy bei einer anderen Machine angemeldet bist, verwirft die Uhr die Aufnahme und teilt dir das mit, statt sie dorthin zu senden.
