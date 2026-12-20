---
title: Wear OS-Uhr-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment) mit einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
Die Begleit-App für Wear OS ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung in der Android-App auf deinem gekoppelten Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Talk** und **Aufgaben** sowie die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Per Sprache eine Aufgabe hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke sie und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, so wie es **Neue Aufgabe** in der App tut. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Zum Tippen drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als App für den digitalen Assistenten fest, der durch langes Drücken aufgerufen wird. Halte die Taste gedrückt und frag etwas. Auf einige häufige Fragen erhältst du in etwa einer Sekunde eine Antwort, basierend auf den Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Abfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben unter **Für dich** warten und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Talk**, um weiterzusprechen. Alles andere, wonach du fragst, startet sofort **Talk**. Stell die Frage dort noch einmal. Dieselben Fragen, die du über **Aufgabe hinzufügen** stellst, werden beantwortet, statt als Aufgabe gespeichert zu werden.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Talk** oder frag den Assistenten per langem Tastendruck etwas anderes, um Talk in der Seitenleiste zu starten. Talk geht die Aufgaben unter **Für dich** nacheinander durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Talk** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Talk**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste läuft bis zu 30 Minuten und zählt in der letzten Minute herunter).

Für Audio nutzt die Uhr ihr Mikrofon und ihren Lautsprecher oder verbundene Bluetooth-Ohrhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wenn Talk auf deinem Computer bereits geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der ganze Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), nur ein eindeutiges Ja sendet ihn. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie bei **Für dich** in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten 3 Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Fragen von deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Talk**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur nach dem Vorlesen und der Bestätigung in Talk oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht nach einem festen Zeitplan nach neuen Aufgaben. Das Handy sendet aktuelle Aufgaben, wenn deine Machine eine Aktualisierung schickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als das sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Talk** auf **Meeting aufnehmen**. Auf dem Bildschirm erinnert dich ein Hinweis daran, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr bis zu 2 Stunden lang einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie einen Hinweis auf die laufende Aufnahme auf dem Zifferblatt. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** läuft dieselbe Aufnahme weiter.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, mit dem es sich überschneidet (nur wenn es genau ein solches Meeting gibt), und erstellt Meeting-Notizen und Nachfassaufgaben. Gibt es kein einziges Meeting, mit dem sich die Aufnahme überschneidet, werden die Notizen als deine eigenen gespeichert.

Wenn die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Mit **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich sonst niemand kümmert, wird dir zugewiesen.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des von dir für deine Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in `config.json` deiner Machine einschalten. Es wird nirgendwo sonst angeboten. Danach zeigt der Hauptbildschirm der Uhr **Den ganzen Tag zuhören** an.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Mit einem Tippen pausierst du und schaltest das Mikrofon aus. Mit **Zuhören beenden** stoppst du die Funktion.

Die Uhr speichert nur Stimmen: Geräusche mit der Tonhöhe menschlicher Sprache und deren typischen Tonhöhenverlauf. Jeder Sprachabschnitt endet nach einer Minute Stille oder nach 10 Minuten und wird an deine Machine gesendet. Fällt ein Abschnitt in ein Kalender-Meeting, wird er zu dessen Notizen hinzugefügt.

Die übrigen Abschnitte werden unauffällig als Gespräche gespeichert: Abschnitte, die nur wenige Minuten auseinanderliegen, werden zu einem Gespräch mit einem Transkript und einem Satz Notizen zusammengefasst. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und dein Gedächtnis ein, erstellen aber keine Aufgabe „Notizen von deiner Aufnahme“. Nur ein tatsächlicher nächster Schritt wird zu einer Aufgabe, zum Beispiel etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle wird das Gespräch angegeben.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, gleichmäßiges Brummen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Dasselbe gilt für einen Abschnitt, der nur wenig Sprache enthält. Das Audio jedes Abschnitts wird von der Uhr und vom Handy gelöscht, sobald deine Machine es erhalten hat.

Nach einem App-Update, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicher zu sparen, erlaubt Android einer App nicht, das Mikrofon selbst wieder einzuschalten. Dann zeigt die Uhr auf dem Zifferblatt und in den Benachrichtigungen **Zuhören nach einem Update beendet** (oder nach einem Neustart) an. Ein Tippen startet das Zuhören erneut. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es still ist, nimmt die Uhr deshalb nur kurze Stichproben auf: Eine halbe Sekunde lang hört sie alle 2,5 Sekunden zu, dazwischen ist das Mikrofon ausgeschaltet. Sobald sie etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Deshalb wird normalerweise etwa die erste Sekunde eines Gesprächs verpasst, gelegentlich auch ein paar Sekunden. Kurze Bemerkungen wurden ohnehin nie gespeichert.

Das Mikrofon wird außerdem automatisch ausgeschaltet, wenn du die Uhr nicht am Handgelenk trägst oder der Schlafenszeit- oder Theatermodus aktiv ist. Dann zeigt der Hauptbildschirm **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus** an. Sobald du die Uhr wieder trägst, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr informiert Apps, wenn sie abgenommen wird.

Um beim Senden weniger Daten zu verbrauchen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Version der Handy-App) und sendet es alle paar Minuten in Paketen statt alle 30 Sekunden. Während des Ladens wird es sofort gesendet. Deshalb sind die Notizen erst einige Minuten später verfügbar.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Akkustand. Die Zeit am Ladegerät wird nicht mitgerechnet. Der Messwert wird zurückgesetzt, sobald du die Uhr vom Ladegerät nimmst. Wenn du das Zuhören beendest, bleibt der letzte Messwert erhalten. Informiere die Personen in deiner Umgebung, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Talk** live ist das Handy erforderlich. Talk startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips werden privat auf der Uhr gespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben die Aktionen in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch auf den Versand wartet, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Inhalte und zeigt dir den Grund an, statt sie dorthin zu senden.
