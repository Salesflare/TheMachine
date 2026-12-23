---
title: Wear OS-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und hör den ganzen Tag zu (ein Experiment) mit einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die Anmeldung deiner gekoppelten Android-Handy-App. Du musst die Uhr also nicht separat koppeln oder dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Dein Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben kommen automatisch von deinem Handy an, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen**, **Aufgaben** und **The Machine** (die kleine Machine weiter unten) sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgabe per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Tippe darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine das Gesagte als Aufgabe hinzu, so wie **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, tippe auf **Tastatur**. Beim ersten Mal bittet die Uhr um Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sie wird an deine Machine gesendet, sobald dein Handy wieder erreichbar ist.

## Sofortige Antworten

Lege The Machine als Assistant-App fest, die bei langem Drücken der Uhr geöffnet wird. Drücke lange und stell deine Frage. Auf einige häufige Fragen gibt die Uhr in etwa einer Sekunde eine Antwort. Dafür nutzt sie Aufgaben und Meetings, die bereits auf deiner Uhr sind, ohne eine KI-Anfrage zu senden:

- „Was steht auf meiner Liste?“: Anzahl der Aufgaben unter **Für dich** und die ersten drei Aufgaben.
- „Was kommt als Nächstes?“: die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Was ist mein nächstes Meeting?“: das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: fügt eine Aufgabe hinzu, so wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder tippe auf **Sprechen**, um weiterzusprechen. Bei allen anderen Fragen startet **Sprechen** sofort. Stell die Frage dort noch einmal. Wenn du dieselben Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt dass daraus eine Aufgabe wird.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistant-App, die bei langem Drücken geöffnet wird, eine andere Frage stellen. So startest du das vollständige Sprechen in der Seitenleiste. Es geht die Aufgaben unter **Für dich** der Reihe nach durch, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer übertragen. Er wird über dein gekoppeltes Android-Handy gestreamt. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird die Sitzung beendet.

Wenn die Verbindung zu deinem Handy kurz unterbrochen wird, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Gespräch fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie bei deiner Machine: Der vollständige Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja sendet ihn. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gesehen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhr-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der drei obersten Aufgaben. In der Uhr-App werden alle Aufgaben unter **Für dich** in der Reihenfolge der App aufgelistet. Fragen aus deiner Fleet und Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und die Bestätigung in Sprechen oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht nach einem festen Zeitplan nach neuen Aufgaben. Dein Handy sendet neue Aufgaben, wenn deine Machine ein Update schickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhr-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Sein LED-Gesicht zeigt, was gerade los ist: Es wirkt gelassen und zeigt an, was deine Aufmerksamkeit braucht, denkt ab und zu nach, während es **Ausführen** bearbeitet, freut sich, wenn alles erledigt ist, und schläft, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhr-App zu öffnen.

Wenn es einschläft, weil dein Handy nicht geantwortet hat, versucht es von selbst erneut und wacht auf, sobald dein Handy antwortet. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt an, was deine Aufmerksamkeit braucht, und funktioniert auf jedem Zifferblatt.

### The Machine-Zifferblatt

Unter Wear OS 6 bringt die Uhr-App ein eigenes Zifferblatt mit. Es erscheint nach der Installation der App in der Zifferblattliste. Dein Zifferblatt ändert sich aber nur, wenn du es selbst auswählst. Um es zu verwenden, tippe unten in der Uhr-App auf **The Machine-Zifferblatt verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine**. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du das abgelehnt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange du das Zifferblatt noch nicht verwendest.

Das Zifferblatt zeigt Uhrzeit und Datum, die kleine Machine in der Mitte mit einem Hinweis darauf, was deine Aufmerksamkeit braucht, und unten den Akkustand. The Machine ist Teil des Zifferblatts und keine austauschbare Komplikation. Tippe darauf, um die Uhr-App zu öffnen. Wenn alles erledigt ist, freut sie sich und ruht sich dann aus, um Akku zu sparen.

Solange etwas deine Aufmerksamkeit braucht, nimmt sie jeweils eine Pose ein und bewegt sich ein wenig, wenn du auf die Uhr schaust: Sie winkt, liest oder trinkt Kaffee. Einige Minuten später findest du sie in einer anderen Pose. Morgens streckt sie sich, am späten Abend gähnt sie und am Wochenende hört sie Musik oder gießt eine Pflanze.

Während deine Machine **Ausführen** bearbeitet, ist sie ab und zu bei der Arbeit: Sie tippt, denkt nach oder liest die Zeitung. Die Anzahl bleibt stehen. Sie hört auf, wenn die Arbeit erledigt ist, oder nach 10 Minuten, wenn ein Vorgang länger dauert.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Standardmäßig zeigen sie das Wetter (oder die Schrittzahl, wenn kein Wetter verfügbar ist) und die Herzfrequenz. Halte das Zifferblatt gedrückt und tippe auf **Anpassen**, um die Ringe zu ändern. Tippe auf einen Ring, um die zugehörige App zu öffnen. Der Ring für die Herzfrequenz öffnet die Herzfrequenz-App deiner Uhr.

Auf einem Always-on-Bildschirm ist das Zifferblatt grau und abgedunkelt: Es leuchtet nicht, hat keine Farben und bewegt sich nicht. Die kleine Machine behält ihre aktuelle Pose und Stimmung bei: gelassen mit angezeigter Anzahl, jubelnd oder schlafend. Uhrzeit, Akku, Ringe und Aufgabenanzahl werden weiterhin aktualisiert.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm wirst du daran erinnert, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Während der Aufnahme zeigt die Uhr einen Live-Timer sowie die Schaltflächen **Pausieren** und **Stoppen** an. Auf dem Zifferblatt wird außerdem ein Symbol für die laufende Aufnahme angezeigt. Du kannst bis zu 2 Stunden aufnehmen. Mit **Pausieren** wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit **Fortsetzen** geht die Aufnahme weiter.

Ist der Akku der Uhr während der Aufnahme leer geworden, wurde sie neu gestartet oder aktualisiert? Die Notizen werden aus dem aufgenommenen Material erstellt, bis zu den letzten 30 Sekunden. Das passiert, sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Das Audio wird in 30-Sekunden-Abschnitten an dein Handy gestreamt. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das sich zeitlich damit überschneidet, und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn sich mehrere Meetings überschneiden, kommt ein Meeting mit anderen Personen vor einem, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link kommt vor einem ohne Link. Lässt sich kein eindeutiges Meeting zuordnen, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen von deiner Aufnahme um 14:02 Uhr** (oder **Notizen von** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, gehört dir.

Sobald deine Machine den Empfang eines Audioabschnitts bestätigt, wird er sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine aktivieren. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird außerdem das Symbol für eine laufende Aktivität angezeigt. Tippe einmal, um das Zuhören zu pausieren und das Mikrofon auszuschalten. Mit **Zuhören beenden** wird es beendet.

Die Uhr behält nur Sprache: Töne mit der Tonhöhe einer sprechenden Person, die sich so verändert wie eine Stimme. Jeder Gesprächsabschnitt, der nach einer Minute Stille oder nach 10 Minuten endet, wird an deine Machine gesendet. Ein Abschnitt während eines Kalender-Meetings wird den Notizen dieses Meetings hinzugefügt.

Alles andere wird unauffällig als Gespräch gespeichert. Abschnitte, zwischen denen höchstens ein paar Minuten liegen, werden zu einem Gespräch zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe „Notizen von deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, ein gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Auch Abschnitte mit nur wenig Sprache und Musik, die kaum Pausen hat, etwa viel Popmusik, verlassen die Uhr nicht. Gespräche aus dem Fernseher oder mit leise im Hintergrund laufender Musik werden gespeichert. Gespräche über Musik, die fast genauso laut ist, werden möglicherweise nicht gespeichert. Der Ton jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicherplatz zu sparen, kann Android einer App nicht erlauben, das Mikrofon selbstständig wieder einzuschalten. Auf dem Zifferblatt und in den Benachrichtigungen zeigt die Uhr dann **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Tippe einmal, um das Zuhören wieder zu starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird keine Meldung angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, nimmt die Uhr deshalb nur Stichproben auf: Alle 5 Sekunden hört sie eine halbe Sekunde lang zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhezustand. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Deshalb werden die ersten 2 oder 3 Sekunden eines Gesprächs normalerweise verpasst, gelegentlich bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn die Uhr nicht am Handgelenk ist, im Schlafenszeitmodus oder im Theatermodus. Auf dem Hauptbildschirm erscheint dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald die Uhr wieder am Handgelenk ist, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr teilt Apps mit, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während des Ladens sendet sie es sofort. Deshalb treffen die Notizen einige Minuten später ein.

Ein weiteres Experiment, `"listen_richer_notes": true`, sorgt für ausführlichere Notizen. Ein Abschnitt wird nur einem Meeting zugeordnet, an dem du teilnimmst. Niemals einem, das du abgelehnt hast, an dem eine Kollegin oder ein Kollege in einem geteilten Kalender teilnimmt, du selbst aber nicht, oder einem Fokuszeitraum. Wenn es für das Meeting ein eigenes Transkript aus Google Meet, Zoom oder einer anderen Meeting-App gibt, werden die Notizen daraus erstellt, sobald das Meeting vorbei ist.

Wenn das Experiment aktiviert ist, erhalten Gespräche außerhalb eines Meetings einen kurzen Titel, der das Thema beschreibt, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet die Stimmen selbst: Deine Beiträge erscheinen als „Du“, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gemacht hat. Wenn sich die Namen der Meeting-Gäste oder ein laut gesagter Name eindeutig zuordnen lassen, werden die Namen in den Notizen verwendet.

Deine Machine lernt nur anhand deiner eigenen Spracheingaben, wie du klingst. Verwende die Spracheingabe zuerst insgesamt etwa eine Minute lang. Die gelernten Daten bleiben auf deiner Machine. Unter **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du sie entfernen. Andere Sprecher werden nur während der Verarbeitung eines Abschnitts gespeichert und nie dauerhaft aufbewahrt. Für diesen Vorgang wird kein Audio von deiner Machine übertragen. Die Zuordnung kann gelegentlich falsch sein, vor allem bei kurzen Äußerungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an. Danach wird der Akkustand zu Beginn und zum aktuellen Zeitpunkt angezeigt. Die Zeit am Ladegerät zählt nicht mit. Die Messung beginnt von vorn, wenn du die Uhr vom Ladegerät nimmst. Nach dem Beenden wird der letzte Messwert weiterhin angezeigt. Sag den Personen in deiner Umgebung Bescheid, wenn das Zuhören aktiv ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Sprechen** ist das Handy erforderlich. Es startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie aufgenommene Meeting-Abschnitte bleiben privat auf der Uhr gespeichert und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und es wird erneut versucht.

Eine Aufnahme, die noch gesendet werden muss, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie zusammen mit **Jetzt senden** und **Verwerfen** angezeigt.

Alle ausstehenden Inhalte gehören zu der Machine, bei der dein Handy angemeldet war, als du sie erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr sie und teilt dir das mit, statt sie dorthin zu senden.
