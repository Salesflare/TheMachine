---
title: Wear OS-Uhren-App
area: getting-started
summary: Aufgaben per Sprache hinzufügen, sofort Antworten erhalten, mit The Machine sprechen, Meetingnotizen aufnehmen und den ganzen Tag zuhören (experimentell) auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
Die Wear OS-Begleit-App ist zusammen mit [The Machine für Android](mobile-app.md) bei Google Play verfügbar (Wear OS 4 und höher). Sie nutzt die Anmeldung deiner gekoppelten Android-Handy-App. Du musst die Uhr weder separat koppeln noch dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben ankommen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, so wie es **Neue Aufgabe** in der App macht. **Hinzugefügt** zeigt den Titel. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du lieber tippen möchtest, drück auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff aufs Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Leg The Machine als Assistentin-App für langes Drücken auf deiner Uhr fest, drück lange und stell deine Frage. Einige häufige Fragen werden in etwa einer Sekunde beantwortet. Dafür werden die bereits auf deiner Uhr gespeicherten Aufgaben und Meetings verwendet, ohne einen KI-Aufruf:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** warten und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füg … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, so wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzureden. Bei allen anderen Fragen wird sofort **Sprechen** gestartet. Stell deine Frage dort noch einmal. Wenn du dieselben Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt dass daraus eine Aufgabe wird.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistentin durch langes Drücken eine andere Frage stellen. So startest du das vollständige Talk in der Seitenleiste. Es geht deine Aufgaben unter **Für dich** nacheinander durch, liest und ändert Entwürfe, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung werden Mikrofon und Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm am Laufen. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein deutliches Ja löst den Versand aus. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten auf den Bildschirm deines Handys oder Computers.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zum Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Es ist dieselbe Anzahl, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der ersten drei Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgeführt. Fragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und ihren Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und die Bestätigung in Talk oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nicht nach einem festen Zeitplan nach Updates. Dein Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meetingnotizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie einen Hinweis auf dem Zifferblatt an. Die Aufnahme dauert höchstens 2 Stunden. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** wird dieselbe Aufnahme weitergeführt.

Die Audioaufnahme wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), gleicht sie mit dem Kalender-Meeting ab, das zeitlich damit überlappt, und erstellt Meetingnotizen und Nachfassaufgaben. Wenn mehrere Meetings überlappen, hat ein Meeting mit anderen Personen Vorrang vor einem, an dem du allein teilnimmst. Ein Meeting mit einem Zoom-, Meet- oder Teams-Link hat Vorrang vor einem ohne Link. Wenn sich kein eindeutiges Meeting zuordnen lässt, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, wird dir zugewiesen.

Sobald deine Machine den Empfang jedes Clips bestätigt, wird das Audio sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig deaktiviert ist. Du kannst es selbst mit `"wear_listen_all_day": true` in den `config.json` deiner Machine aktivieren. Ansonsten ist es nirgends verfügbar. Danach wird auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören** angezeigt.

Während die Uhr zuhört, wird **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm angezeigt. Auf dem Zifferblatt erscheint außerdem das Symbol für eine laufende Aktivität. Mit einem Tippen pausierst du die Funktion und schaltest das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr speichert nur Stimmen: Töne mit einer Tonhöhe, die zu einer sprechenden Person passt, und einer Tonhöhe, die sich wie eine Stimme verändert. Jeder Sprachabschnitt endet nach einer Minute Stille oder nach 10 Minuten und wird an deine Machine gesendet. Ein Sprachabschnitt während eines Kalender-Meetings wird den Notizen zu diesem Meeting hinzugefügt.

Alle anderen Sprachabschnitte werden unauffällig als Gespräche gespeichert. Abschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe „Notizen von deiner Aufnahme“. Nur eine echte Nachfassaufgabe wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Auch ein Sprachabschnitt mit nur wenig Stimme oder Musik, die kaum Pausen hat, wie viele Popsongs, verlässt die Uhr nicht. Gespräche aus dem Fernseher oder mit leiser Hintergrundmusik werden gespeichert. Gespräche über fast ebenso laute Musik möglicherweise nicht. Sobald deine Machine einen Sprachabschnitt erhalten hat, wird sein Audio von der Uhr und dem Handy gelöscht.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicher freizugeben, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Auf dem Zifferblatt und in den Mitteilungen zeigt die Uhr dann **Zuhören nach Update beendet** (oder nach einem Neustart) an. Mit einem Tippen kannst du das Zuhören wieder starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, nimmt die Uhr deshalb nur Stichproben auf: Alle 5 Sekunden hört sie eine halbe Sekunde lang zu. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhezustand. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Daher fehlen normalerweise die ersten 2 oder 3 Sekunden eines Gesprächs, gelegentlich bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon wird außerdem automatisch ausgeschaltet, wenn die Uhr nicht am Handgelenk ist, der Schlafenszeitmodus oder der Kinomodus aktiv ist. Auf dem Hauptbildschirm wird dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus** angezeigt. Sobald die Uhr wieder am Handgelenk ist, hört sie automatisch weiter zu. Nicht jede Uhr informiert Apps, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner Größe (mit einer aktuellen Handy-App). Sie sendet es alle paar Minuten in Stapeln statt alle 30 Sekunden, beim Laden sofort. Deshalb dauert es einige Minuten, bis die Notizen bereit sind.

Ein zweites Experiment, `"listen_richer_notes": true`, macht die Notizen ausführlicher. Ein Sprachabschnitt wird nur einem Meeting zugeordnet, an dem du teilnehmen wirst. Nie einem Meeting, das du abgelehnt hast, dem Meeting einer Kollegin oder eines Kollegen in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es zu diesem Meeting ein eigenes Transkript aus Google Meet, Zoom oder einer anderen Meeting-App gibt, werden die Notizen nach dem Ende des Meetings anhand dieses Transkripts erstellt.

Wenn diese Funktion aktiviert ist, erhält ein Gespräch außerhalb eines Meetings einen kurzen Titel, der das Thema beschreibt, statt „Gespräch“.

Ein drittes Experiment, `"listen_voice_labels": true`, gibt an, wer was gesagt hat. Deine Machine unterscheidet die sprechenden Personen selbst: Deine Beiträge werden als „Du“ angezeigt, die anderen als „Sprecher 2“, „Sprecher 3“ und so weiter. In den Notizen wird jedes Versprechen der Person zugeordnet, die es gemacht hat. Wenn die Gäste des Meetings oder ein laut ausgesprochener Name eine Zuordnung eindeutig machen, verwenden die Notizen diesen Namen.

Die Erkennung deiner Stimme lernt nur aus deiner eigenen Spracheingabe. Verwende die Spracheingabe zunächst insgesamt etwa eine Minute lang. Was sie gelernt hat, bleibt auf deiner Machine. Über **Einstellungen**, **Allgemein**, **Deine Stimme** und **Löschen** kannst du die erlernten Daten löschen. Andere sprechende Personen werden nur während der Verarbeitung eines Sprachabschnitts erfasst und nie gespeichert. Dafür verlässt kein Audio deine Machine. Die Zuordnungen können gelegentlich falsch sein, vor allem bei kurzen Bemerkungen.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde und dann den Akkustand zu Beginn und jetzt an. Die Zeit auf dem Ladegerät zählt nicht. Die Messung beginnt von vorn, sobald du die Uhr vom Ladegerät nimmst. Nachdem du das Zuhören beendet hast, bleibt der letzte Messwert sichtbar. Informiere die Menschen um dich herum, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** in Echtzeit ist das Handy erforderlich. Talk startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meetingclips bleiben privat in der Warteschlange auf der Uhr und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Versand wird erneut versucht.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die wartenden Elemente und informiert dich darüber, statt sie an diese Machine zu senden.
