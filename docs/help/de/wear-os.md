---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprachbefehl hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meetingnotizen auf und höre den ganzen Tag zu (ein Experiment) – direkt von einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Zugangsdaten. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App, und das Handy kommuniziert mit deiner Machine.

## Einrichten

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy auf die Uhr übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, wird **Wird aktualisiert…** angezeigt.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben** sowie die Zifferblattkomplikation **Aufgaben** hinzu.

## Aufgaben per Sprachbefehl hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie über **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Um stattdessen zu tippen, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Lege The Machine als App für den digitalen Assistenten deiner Uhr fest, die sich durch langes Drücken öffnen lässt. Drücke lange und stell eine Frage. Auf einige häufige Fragen erhältst du in etwa einer Sekunde eine Antwort, die auf den Aufgaben und Meetings basiert, die bereits auf deiner Uhr sind. Dafür ist kein KI-Aufruf nötig:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben auf **Für dich** warten, und die ersten drei davon.
- „Was kommt als Nächstes?“: Die oberste Aufgabe auf **Für dich**.
- „Ist etwas dringend?“: Heute fällige oder überfällige Aufgaben.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und wann es stattfindet.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, genau wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe auf eine Aufgabe in der Antwort, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Alles andere, wonach du fragst, startet sofort **Sprechen**. Stell die Frage dort noch einmal. Wenn du dieselben Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt dass daraus eine Aufgabe wird.

## Live am Handgelenk sprechen

Tippe auf **Sprechen** auf dem Hauptbildschirm oder auf die Kachel **Sprechen**. Du kannst auch dem digitalen Assistenten, der sich durch langes Drücken öffnet, eine andere Frage stellen. So startest du das vollständige Sprechen in der Seitenleiste. Es geht die Aufgaben unter **Für dich** einzeln durch, liest Entwürfe und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „mach das“ und „melde einen Fehler“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung werden Mikrofon und Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird die Sitzung beendet.

Wenn die Verbindung zu deinem Handy kurz unterbrochen wird, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dieselbe Sprechsitzung fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der vollständige Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), nur ein eindeutiges Ja löst den Versand aus, **Rückgängig** zählt auf dem Uhrenbildschirm und per Sprache herunter, und zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe auf deinem Handy oder Computer selbst lesen.

## Aufgaben am Handgelenk

Füge die Zifferblattkomplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben auf **Für dich** warten. Die Zahl entspricht der, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten 3 Aufgaben. Die Uhren-App führt alle Aufgaben unter **Für dich** in derselben Reihenfolge wie die App auf. Anfragen aus deiner Fleet und Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste steht, wie viele es sind.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und ihr Fälligkeitsdatum zu lesen („Morgen fällig“, „Fällig Do.“). Tippe dann auf **Sprechen**, **Erledigen** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Sprechen oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach Updates. Das Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Zifferblattkomplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach neuen.

## Meetingnotizen aufnehmen

Tippe auf **Meeting aufnehmen** auf der Uhr oder auf der Kachel **Sprechen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine Aktivitätsanzeige auf dem Zifferblatt. Die Aufnahme dauert höchstens 2 Stunden. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht die Aufnahme weiter.

Die Audioaufnahme wird in 30-Sekunden-Abschnitten an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie dem Kalender-Meeting zu, mit dem sie sich überschneidet (nur wenn es genau ein solches Meeting gibt), und erstellt Meetingnotizen und Nachfassaufgaben. Gibt es kein Meeting, mit dem sie sich überschneidet, werden die Notizen als deine eigenen gespeichert.

Wenn die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Die Aufgabe **Notizen aus deiner Aufnahme von 14:02** (oder **Notizen aus** dem Namen des Meetings) öffnet sie. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, wird dir zugewiesen.

Sobald deine Machine den Empfang jedes Audioabschnitts bestätigt, wird er sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des auf deiner Machine eingerichteten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst über `"wear_listen_all_day": true` in deiner Machine unter `config.json` aktivieren. An anderer Stelle wird es nicht angeboten. Danach erscheint **Den ganzen Tag zuhören** auf dem Hauptbildschirm der Uhr.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auch auf dem Zifferblatt wird das entsprechende Aktivitätssymbol angezeigt. Ein Tippen pausiert die Funktion und schaltet das Mikrofon aus. Mit **Zuhören beenden** wird sie beendet.

Die Uhr speichert nur Sprache. Jeder Gesprächsabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird wie eine Meetingaufnahme an deine Machine gesendet. Ein Abschnitt während eines Kalender-Meetings wird zu den Notizen dieses Meetings hinzugefügt. Für die übrigen Abschnitte werden eigene Notizen und Aufgaben erstellt. Kurze Geräusche und Stille verlassen die Uhr nie. Der Audioabschnitt wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Das Mikrofon bleibt den ganzen Tag eingeschaltet, was Akku verbraucht. Unter **Zuhören beenden** zeigt die Uhr den Akkustand zu Beginn des Zuhörens und jetzt sowie nach 15 Minuten den Akkuverbrauch pro Stunde an. Nachdem du die Funktion beendet hast, bleibt der letzte Messwert sichtbar. Sag den Personen in deiner Nähe Bescheid, wenn die Funktion eingeschaltet ist.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. **Sprechen** mit Live-Audio erfordert das Handy und startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Erledigen**, **Zurückstellen** und aufgenommene Meetingabschnitte bleiben privat auf der Uhr vorgemerkt und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie vorgemerkt und die Uhr versucht es erneut.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** angezeigt.

Alle vorgemerkten Inhalte gehören zu der Machine, bei der dein Handy angemeldet war, als du sie erstellt hast. Wenn du jetzt auf deinem Handy bei einer anderen Machine angemeldet bist, verwirft die Uhr die Inhalte und teilt dir das mit, statt sie an diese Machine zu senden.
