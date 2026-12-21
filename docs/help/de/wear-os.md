---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und hör den ganzen Tag zu (ein Experiment) auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung über dein gekoppeltes Android-Handy. Du musst die Uhr weder separat koppeln noch dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Zugangsdaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr zur Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy auf die Uhr übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr „**Wird aktualisiert…**“ an.
4. Optional: Füge die Kachel „**Aufgabe hinzufügen**“, die Kachel „**Sprechen**“, die Kachel „**Aufgaben**“ und die Zifferblatt-Komplikation „**Aufgaben**“ hinzu.

## Aufgabe per Sprache hinzufügen

„**Aufgabe hinzufügen**“ ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genauso wie „**Neue Aufgabe**“ in der App. „**Hinzugefügt**“ zeigt den Titel an. Einige Minuten lang kannst du sie mit „**Rückgängig**“ entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke auf „**Tastatur**“. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als Assistentin für langes Drücken auf deiner Uhr fest, halte die Taste gedrückt und frag sie etwas. Einige häufige Fragen werden in etwa einer Sekunde beantwortet. Die Antworten stammen aus den Aufgaben und Meetings, die bereits auf deiner Uhr sind. Dafür wird keine KI aufgerufen:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben in „**Für dich**“ warten und die ersten drei.
- „Was kommt als Nächstes?“: Die erste Aufgabe in „**Für dich**“.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie „**Aufgabe hinzufügen**“.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf „**Sprechen**“, um fortzufahren. Bei allen anderen Fragen wird sofort „**Sprechen**“ gestartet. Stell die Frage dort noch einmal. Wenn du diese Fragen in „**Aufgabe hinzufügen**“ stellst, erhältst du eine Antwort, statt eine Aufgabe hinzuzufügen.

## Live am Handgelenk sprechen

Tippe auf „**Sprechen**“ auf dem Hauptbildschirm oder auf die Kachel „**Sprechen**“. Du kannst auch der Assistentin für langes Drücken eine andere Frage stellen. So startest du das vollständige Sprechen in der Seitenleiste. Es geht Aufgaben in „**Für dich**“ nacheinander durch, liest Entwürfe vor und bearbeitet sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf „**Sprechen**“ tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf „**Sprechen**“, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer übertragen. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn „**Live**“ aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm am Laufen. Wenn du dich verabschiedest, wird es beendet.

Wenn die Verbindung zum Handy kurz abbricht, zeigt die Uhr „**Verbindung wird wiederhergestellt…**“ an und setzt dasselbe Gespräch fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr „**Beenden und hier starten**“ an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), und gesendet wird nur nach einem eindeutigen Ja. „**Rückgängig**“ zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation „**Aufgaben**“ hinzu, um zu sehen, wie viele Aufgaben in „**Für dich**“ warten. Die Zahl ist dieselbe wie in der App unter „**Für dich**“. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel „**Aufgaben**“ zeigt die drei obersten Titel. In der Uhren-App werden alle Aufgaben aus „**Für dich**“ in der Reihenfolge der App angezeigt. Anfragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf „**Sprechen**“, „**Als erledigt markieren**“ oder „**Zurückstellen**“. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur über das Vorlesen und Bestätigen in Sprechen oder auf deinem Handy oder Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht in regelmäßigen Abständen nach Aktualisierungen. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel „**Sprechen**“ auf „**Meeting aufnehmen**“. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meeting-Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf „**Aufnahme starten**“ drückst.

Während der Aufnahme zeigt die Uhr bis zu 2 Stunden lang einen Live-Timer, die Schaltflächen „**Pausieren**“ und „**Stoppen**“ sowie einen Hinweis auf dem Zifferblatt an. Mit „**Pausieren**“ wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit „**Fortsetzen**“ läuft dieselbe Aufnahme weiter.

Der Ton wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalender-Meeting zu, mit dem er sich überschneidet (nur wenn es genau eines gibt), und erstellt Meeting-Notizen und Nachfassaufgaben. Wenn es kein Meeting gibt, mit dem sich die Aufnahme überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen Handy und Uhr „**Notizen sind bereit**“ an. Eine Aufgabe mit dem Titel „**Notizen von deiner Aufnahme um 14:02**“ (oder „**Notizen von**“ gefolgt vom Meeting-Namen) enthält die vollständige Zusammenfassung. Mit „**Notizen lesen**“ kannst du sie öffnen. Ein nächster Schritt, um den sich sonst niemand kümmert, wird dir zugewiesen.

Der Ton wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des konfigurierten KI-Anbieters deiner Machine gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es nur selbst mit `"wear_listen_all_day": true` in deiner Machine unter `config.json` aktivieren. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr „**Den ganzen Tag zuhören**“ an.

Während des Zuhörens steht „**Hört den ganzen Tag zu**“ mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Das Zifferblatt zeigt ein Symbol für eine laufende Aktivität an. Ein Tippen pausiert das Zuhören und schaltet das Mikrofon aus. Mit „**Zuhören beenden**“ wird es beendet.

Die Uhr behält nur Stimmen: Töne mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Sprachabschnitt endet nach einer Minute Stille oder nach 10 Minuten und wird an deine Machine gesendet. Fällt ein Abschnitt während eines Kalender-Meetings an, wird er zu den Notizen dieses Meetings hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert. Abschnitte, die nur wenige Minuten oder weniger auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und das Gedächtnis ein, erstellen aber keine Aufgabe „Notizen von deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient das Gespräch.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Töne verlassen die Uhr nie. Das gilt auch für einen Abschnitt, der nur wenige Sprachlaute enthält, und für Musik mit kaum Pausen, wie viele Popsongs. Gespräche aus dem Fernseher oder mit leiser Musik im Hintergrund werden gespeichert. Gespräche über fast gleich laute Musik möglicherweise nicht. Jeder Abschnitt wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr das Zuhören beendet, um Speicherplatz zu sparen, kann Android einer App nicht erlauben, das Mikrofon selbst wieder einzuschalten. Auf dem Zifferblatt und in den Benachrichtigungen erscheint dann „**Zuhören nach einem Update beendet**“ (oder nach einem Neustart). Ein Tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, nimmt die Uhr deshalb nur Stichproben auf: alle 5 Sekunden eine halbe Sekunde lang. Dazwischen ist das Mikrofon ausgeschaltet und die Uhr im Ruhemodus. Sobald die Uhr etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Daher werden die ersten 2 oder 3 Sekunden eines Gesprächs normalerweise verpasst, manchmal bis zu etwa 5 Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon wird außerdem automatisch ausgeschaltet, wenn du die Uhr nicht am Handgelenk trägst oder sie sich im Schlafenszeit- oder Kinomodus befindet. Auf dem Hauptbildschirm steht dann „**Nicht am Handgelenk: Mikrofon aus**“ oder „**Schlafenszeit: Mikrofon aus**“. Sobald du die Uhr wieder trägst, wird automatisch weiter zugehört. Nicht jede Uhr meldet Apps, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr den Ton auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App). Sie sendet ihn alle paar Minuten in Paketen statt alle 30 Sekunden, während des Ladens jedoch sofort. Daher sind die Notizen einige Minuten später verfügbar.

Ein zweites Experiment, `"listen_richer_notes": true`, sorgt für ausführlichere Notizen. Ein Abschnitt wird nur einem Meeting zugeordnet, an dem du teilnimmst, niemals einem abgelehnten Meeting, dem Meeting einer Kollegin in einem geteilten Kalender, an dem du nicht teilnimmst, oder einem Fokusblock. Wenn es für das Meeting ein eigenes Transkript aus Google Meet, Zoom oder einer anderen Meeting-App gibt, werden die Notizen nach dem Meeting daraus erstellt.

Unter „**Zuhören beenden**“ zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit am Ladegerät wird nicht mitgerechnet. Sobald du die Uhr vom Ladegerät nimmst, beginnt die Messung von vorn. Wenn du das Zuhören beendest, bleibt der letzte Messwert erhalten. Informiere die Menschen um dich herum, wenn das Zuhören eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr „**Handy nicht verbunden**“ an. Für „**Sprechen**“ live ist das Handy erforderlich. Die Funktion startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie „**Aufgabe hinzufügen**“, „**Als erledigt markieren**“, „**Zurückstellen**“ und aufgenommene Meeting-Clips bleiben privat in der Warteschlange auf der Uhr. Sie werden automatisch gesendet, sobald die Verbindung zu deinem Handy wiederhergestellt ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch gesendet werden muss, wird nie automatisch gelöscht. Unter „**Meeting aufnehmen**“ wird sie mit den Optionen „**Jetzt senden**“ und „**Verwerfen**“ angezeigt.

Alles, was in der Warteschlange liegt, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die ausstehenden Inhalte und informiert dich darüber, statt sie dorthin zu senden.
