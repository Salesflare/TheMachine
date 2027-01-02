---
title: Wear OS-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Besprechungsnotizen auf und höre den ganzen Tag zu (Experiment) – auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die Anmeldung deiner gekoppelten Android-Uhr, du musst die Uhr also nicht separat koppeln oder dich dort anmelden.

Auf der Uhr werden niemals die Adresse deiner Machine, Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Von dort aus kommuniziert dein Handy mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, wird auf der Uhr **Wird aktualisiert…** angezeigt.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Talk**, die Kachel **Aufgaben**, die Zifferblattkomplikation **Aufgaben** und die Kachel **The Machine** hinzu (die kleine Machine weiter unten).

## Aufgabe per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Tippe darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, tippe auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als Assistentin für langes Drücken auf deiner Uhr fest. Halte die Taste gedrückt und frag etwas. Auf einige häufige Fragen erhältst du in etwa einer Sekunde eine Antwort aus den Aufgaben und Besprechungen, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Anzahl der Aufgaben unter **Für dich** und die ersten drei Aufgaben.
- „Was kommt als Nächstes?“: die oberste Aufgabe unter **Für dich**.
- „Gibt es etwas Dringendes?“: heute fällige oder überfällige Aufgaben.
- „Wann ist meine nächste Besprechung?“: die nächste Besprechung innerhalb der kommenden 24 Stunden und wann sie stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: fügt eine Aufgabe hinzu, genau wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Talk**, um weiterzusprechen. Alles andere, wonach du fragst, startet sofort **Talk**. Stell die Frage dort noch einmal. Wenn du diese Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt dass eine Aufgabe daraus wird.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel auf **Talk**. Du kannst auch der Assistentin, die du per langem Tastendruck öffnest, eine andere Frage stellen. So startest du denselben Talk wie in [Chat](main-chat.md#talk-with-it).

Die letzten Zeilen des Chats stehen darüber in dezenterer Darstellung, auch das, was du in der App, in Slack oder Telegram geschrieben hast. Dreh an der Krone, um sie zu lesen. Beim Start des Sprachchats werden sie vorgelesen. Was während eines Sprachchats anderswo dazukommt, erscheint beim nächsten Mal. Wenn der Sprachchat endet, bleiben die Zeilen sichtbar, bis du ihn schließt. Ein Sprachchat zu einer einzelnen Aufgabe startet ohne diese Zeilen.

Die Assistentin geht die Aufgaben unter **Für dich** nacheinander durch, liest und bearbeitet Entwürfe, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht Personen, Projekte, Meetings und Versprechen heraus und erinnert sich an frühere Gespräche. Außerdem unterstützt sie die Befehle „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Talk** tippst.

Öffne auf der Uhr eine beliebige Aufgabe und tippe auf **Talk**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; der Sprachchat über alles dauert bis zu 30 Minuten und hat in der letzten Minute einen Countdown).

Für die Audioübertragung nutzt die Uhr ihr Mikrofon und ihren Lautsprecher oder, falls verbunden, Bluetooth-Kopfhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird niemals gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Der Roboter zeigt, wer gerade dran ist: Er hört zu, während du sprichst, spricht bei Antworten von The Machine und liest, während er etwas nachschlägt.

Wenn die Verbindung zu deinem Handy kurz abbricht oder der Sprachdienst den Anruf beendet, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wartet beim Ende des Anrufs noch ein Entwurf auf dein Okay, wird er auf der Uhr mit der Schaltfläche **Senden** geöffnet. Wenn Talk auf deinem Computer bereits geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zeigt auf dem Bildschirm der Uhr und per Sprache einen Countdown an. Zu lange Entwürfe warten auf den Bildschirm deines Handys oder Computers.

Auf der Uhr werden Entwürfe weder angezeigt noch als gelesen markiert. Du kannst sie selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl entspricht der, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten 3 Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Anfragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Talk**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach neuen Aufgaben. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach neuen.

## Die kleine Machine

Füge die Kachel **The Machine** hinzu, um den Roboter deiner Machine am Handgelenk zu sehen. Sein LED-Gesicht zeigt, was gerade los ist: Es wirkt entspannt und zeigt an, was deine Aufmerksamkeit braucht, denkt hin und wieder nach, während es an einer Aufgabe mit **Ausführen** arbeitet, freut sich, wenn alles erledigt ist, und schläft, wenn du auf deinem Handy abgemeldet bist oder es noch nicht geantwortet hat. Tippe darauf, um die Uhren-App zu öffnen.

Wenn die kleine Machine einschläft, weil dein Handy nicht geantwortet hat, fragt sie selbst erneut nach und wacht auf, sobald dein Handy reagiert. Du musst die App nicht öffnen.

Auf anderen Zifferblättern heißt unsere Komplikation **Aufgaben**. Sie zeigt an, was deine Aufmerksamkeit braucht, und funktioniert auf jedem Zifferblatt.

### Das Zifferblatt The Machine

Unter Wear OS 6 bringt die Uhren-App ein eigenes Zifferblatt mit. Es erscheint nach der Installation der App in deiner Zifferblattliste, aber dein Zifferblatt ändert sich nicht, solange du es nicht selbst auswählst. Um es zu verwenden, tippe unten in der Uhren-App auf **The Machine-Zifferblatt verwenden** oder halte dein Zifferblatt gedrückt und wähle **The Machine** aus. Wear OS fragt einmal, ob die App dein Zifferblatt ändern darf. Wenn du abgelehnt hast, wähle es stattdessen aus der Liste aus.

Die Schaltfläche wird nur angezeigt, solange das Zifferblatt noch nicht ausgewählt ist.

Das Zifferblatt zeigt die Uhrzeit und das Datum, die kleine Machine in der Mitte mit einer Anzeige für alles, was deine Aufmerksamkeit braucht, und unten den Akkustand. The Machine ist Teil des Zifferblatts und keine austauschbare Komplikation. Tippe darauf, um die Uhren-App zu öffnen. Wenn alles erledigt ist, freut sich die kleine Machine und ruht sich dann aus, um Akku zu sparen.

Solange etwas deine Aufmerksamkeit braucht, nimmt sie jeweils eine Pose ein und bewegt sich ein wenig, wenn du auf die Uhr schaust: Sie winkt, liest, streckt sich, trinkt Kaffee oder hört Musik. Alle drei Minuten nimmt sie eine andere Pose ein. Spät am Abend gähnt sie und bleibt bei den ruhigen Posen. Am Wochenende kommt ein Schmetterling vorbei.

Wenn deine Machine eine Aufgabe mit **Ausführen** bearbeitet, ist sie hin und wieder bei der Arbeit: Sie tippt, denkt nach oder liest die Zeitung. Die angezeigte Anzahl bleibt unverändert. Sobald die Arbeit erledigt ist, hört sie auf. Dauert ein Vorgang länger als 10 Minuten, hört sie nach 10 Minuten auf.

Die beiden Ringe an den Seiten kannst du selbst auswählen. Anfangs zeigen sie das Wetter (oder die Schrittzahl, wenn keine Wetterdaten verfügbar sind) und deine Herzfrequenz an. Halte das Zifferblatt gedrückt und tippe auf **Anpassen**, um sie zu ändern. Tippe auf einen Ring, um die entsprechende App zu öffnen. Der Ring für die Herzfrequenz öffnet die Herzfrequenz-App deiner Uhr.

Direkt nach dem Start zeigt der rechte Ring deine Herzfrequenz oder, bis ein Wert vorliegt, „--“ an, während deine Uhr die ausgewählte Anzeige lädt. Wenn du dort **Leer** ausgewählt hast, wird beim Neustart deiner Uhr wieder deine Herzfrequenz angezeigt.

Auf einem Always-on-Bildschirm wird das Zifferblatt grau und dunkel: ohne Leuchten, Farbe oder Bewegung. Die kleine Machine behält ihre aktuelle Pose und Stimmung bei: entspannt mit ihrer Anzahl, jubelnd oder schlafend. Uhrzeit, Akku, Ringe und die Anzahl deiner Aufgaben werden weiter aktualisiert.

## Besprechungsnotizen aufnehmen

Tippe auf der Uhr auf **Meeting aufnehmen** (oder auf der Kachel **Talk**). Auf dem Bildschirm steht eine Erinnerung, den anderen Personen in der Besprechung mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie ein Symbol für eine laufende Aktivität auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** wird dieselbe Aufnahme weitergeführt.

Ist der Akku der Uhr mittendrin leer, startet sie neu oder wird aktualisiert? Die Notizen werden aus dem bis dahin Aufgenommenen erstellt (bis zur letzten halben Minute), sobald die Uhr wieder eingeschaltet und in der Nähe deines Handys ist. Öffne The Machine auf der Uhr, um die Aufnahme sofort zu senden.

Die Audiodaten werden in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie der Besprechung im Kalender zu, mit der sie sich überschneiden, und erstellt Besprechungsnotizen und Nachfassaufgaben. Wenn sich mehrere Besprechungen überschneiden, hat eine Besprechung mit anderen Personen Vorrang vor einer, an der du allein teilnimmst. Eine Besprechung mit einem Zoom-, Meet- oder Teams-Link hat Vorrang vor einer ohne Link. Gibt es keine eindeutige Besprechung, werden die Notizen als deine eigenen gespeichert.

Wenn die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit der vollständigen Zusammenfassung heißt **Notizen aus deiner 14:02-Aufnahme** (oder **Notizen aus** dem Namen des Meetings). Mit **Notizen lesen** öffnest du die Notizen. Ein nächster Schritt, den niemand sonst übernommen hat, ist deiner. Wenn das Nutzungslimit deiner KI erreicht ist, kommen die Notizen, sobald es wieder aufgehoben ist, innerhalb von 3 Tagen.

Die Audiodaten werden sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine einschalten. Es wird nirgendwo sonst angeboten. Danach wird auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören** angezeigt.

Während des Zuhörens steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird außerdem das Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen pausierst du die Funktion und schaltest das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr behält nur Sprache: Geräusche mit der Tonhöhe einer sprechenden Person, die sich wie die Stimme bewegt. Jeder Gesprächsabschnitt wird an deine Machine gesendet, sobald eine Minute lang Stille herrscht oder nach 10 Minuten. Ein Gesprächsabschnitt während einer Besprechung im Kalender wird zu den Besprechungsnotizen hinzugefügt.

Die übrigen Gesprächsabschnitte werden unauffällig als Gespräche gespeichert: Abschnitte, zwischen denen nur wenige Minuten oder weniger liegen, werden zu einem Gespräch zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und das Gedächtnis ein, erstellen aber keine Aufgabe „Notizen aus deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient das Gespräch.

Jeder Abschnitt erscheint außerdem als dünne Linie in deinem [Kalender](calendar.md#conversations-outside-a-meeting). Dort kannst du ihn öffnen oder löschen. Frag den [Chat](main-chat.md) „Worüber habe ich gestern Abend gesprochen?“ Dann fasst er die Abschnitte zusammen.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für Abschnitte mit nur wenig Sprache sowie für Musik, die kaum Pausen hat, wie viele Popsongs. Gespräche im Fernsehen oder vor leise abgespielter Musik werden gespeichert. Gespräche über Musik, die fast genauso laut ist, werden möglicherweise nicht gespeichert. Der Ton jedes Abschnitts wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicher freizugeben, lässt Android eine App das Mikrofon nicht selbst wieder einschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Mitteilungen **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Mit einem Tippen kannst du wieder zuhören. Wenn du die Funktion pausiert oder beendet hast, bleibt sie so und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es still ist, nimmt die Uhr daher nur kurze Stichproben auf: Sie hört jede 5 Sekunden eine halbe Sekunde lang zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhemodus. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Gesprächsabschnitt endet. Deshalb fehlen normalerweise die ersten 2 oder 3 Sekunden eines Gesprächs, gelegentlich bis zu etwa 5 Sekunden. Kurze Äußerungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn du die Uhr abnimmst oder den Schlafenszeit- oder Theatermodus aktivierst. Auf dem Hauptbildschirm wird dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus** angezeigt. Sobald du die Uhr wieder trägst, hört sie automatisch weiter zu. Nicht jede Uhr informiert Apps darüber, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während die Uhr geladen wird, sendet sie sofort. Daher kommen die Notizen einige Minuten später.

Ein zweites Experiment, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Gesprächsabschnitt wird nur einer Besprechung zugeordnet, an der du teilnimmst, niemals einer, die du abgelehnt hast, einer Besprechung von Kolleginnen oder Kollegen in einem geteilten Kalender, an der du nicht teilnimmst, oder einem Fokusblock. Gibt es für diese Besprechung ein eigenes Transkript, etwa aus Google Meet, Zoom oder einer anderen Besprechungs-App, werden die Notizen nach Ende der Besprechung daraus erstellt.

Ist diese Funktion aktiviert, erhält ein Gespräch außerhalb einer Besprechung einen kurzen Titel, der beschreibt, worum es ging, statt einfach „Gespräch“ zu heißen.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet selbst zwischen den Sprecherinnen und Sprechern: Deine Beiträge erscheinen als „Du“, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gegeben hat. Wenn sich die Namen der Gäste der Besprechung oder ein laut gesagter Name eindeutig zuordnen lassen, verwenden die Notizen den Namen.

Deine Machine lernt deine Stimme nur anhand deiner eigenen Spracheingaben kennen. Verwende die Spracheingabe zunächst insgesamt etwa eine Minute lang. Das Gelernte bleibt auf deiner Machine. Mit **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du es löschen. Andere Sprecherinnen und Sprecher werden nur während der Verarbeitung eines Gesprächsabschnitts berücksichtigt und nie gespeichert. Dafür verlässt kein Audio deine Machine. Die Sprecherkennzeichnungen können gelegentlich falsch sein, vor allem bei kurzen Äußerungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit am Ladegerät zählt nicht dazu. Der Messwert wird zurückgesetzt, sobald du die Uhr vom Ladegerät nimmst. Nach dem Beenden bleibt der letzte Messwert stehen. Sag den Menschen um dich herum Bescheid, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Talk** ist eine Live-Verbindung zum Handy nötig. Talk startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Besprechungsclips werden privat auf der Uhr zwischengespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die noch nicht gesendet wurde, wird niemals automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles in der Warteschlange gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du jetzt auf deinem Handy bei einer anderen Machine angemeldet bist, verwirft die Uhr den Eintrag und weist dich darauf hin, statt ihn dorthin zu senden.
