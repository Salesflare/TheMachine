---
title: Wear OS-Uhren-App
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, erhalte sofort Antworten, sprich mit The Machine, nimm Meeting-Notizen auf und höre den ganzen Tag zu (ein Experiment), alles auf einer Wear OS-Uhr.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Auf der Uhr ist weder eine separate Kopplung noch eine Anmeldung nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Anmeldedaten. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy auf die Uhr übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff aufs Mikrofon.

Ist dein Handy nicht in der Nähe, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Sofortige Antworten

Lege The Machine als Assistentin fest, die sich bei langem Drücken der Taste auf deiner Uhr öffnet. Halte die Taste gedrückt und frag etwas. Einige häufige Fragen werden in etwa einer Sekunde beantwortet, anhand der Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Wie viele Aufgaben in **Für dich** warten und die ersten drei.
- „Was kommt als Nächstes?“: Die oberste Aufgabe unter **Für dich**.
- „Ist etwas dringend?“: Aufgaben, die heute fällig oder überfällig sind.
- „Wann ist mein nächstes Meeting?“: Das nächste Meeting innerhalb der kommenden 24 Stunden und der Zeitpunkt.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, wie **Aufgabe hinzufügen**.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf **Sprechen**, um weiterzumachen. Bei allen anderen Fragen startet **Sprechen** sofort. Stell die Frage dort noch einmal. Wenn du dieselben Fragen über **Aufgabe hinzufügen** stellst, erhältst du eine Antwort, statt eine Aufgabe hinzuzufügen.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst auch der Assistentin, die sich bei langem Drücken der Taste öffnet, eine andere Frage stellen. So startest du das vollständige Sprechen in der Seitenleiste. Es führt dich Schritt für Schritt durch **Für dich**, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „mach es“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für die Audioübertragung nutzt die App das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach darüber, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird es beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dieselbe Unterhaltung fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der ganze Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst das Senden aus. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gesehen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie in der App unter **Für dich**. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der drei obersten Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Fragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu sehen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur über das Vorlesen und Bestätigen in Sprechen oder auf deinem Handy oder Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach neuen Aufgaben. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als das sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine laufende Aktivitätsanzeige auf dem Zifferblatt an. Du kannst bis zu 2 Stunden aufnehmen. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** wird dieselbe Aufnahme weitergeführt.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das sich zeitlich damit überschneidet (nur wenn genau ein Meeting infrage kommt), und erstellt Meeting-Notizen und Nachfassaufgaben. Überschneidet sich die Aufnahme mit keinem Meeting, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen des Meetings) enthält die vollständige Zusammenfassung. Über **Notizen lesen** kannst du sie öffnen. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, gehört dir.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Den ganzen Tag zuhören

Ein Experiment, das standardmäßig ausgeschaltet ist. Du kannst es selbst mit `"wear_listen_all_day": true` in deiner Machine unter `config.json` aktivieren. Es wird sonst nirgends angeboten. Danach wird auf dem Hauptbildschirm der Uhr **Den ganzen Tag zuhören** angezeigt.

Während die Uhr zuhört, steht **Hört den ganzen Tag zu** mit einem roten Punkt ganz oben auf dem Hauptbildschirm. Auf dem Zifferblatt wird das Symbol für eine laufende Aktivität angezeigt. Ein Tippen pausiert die Aufnahme und schaltet das Mikrofon aus. Über **Zuhören beenden** wird sie beendet.

Die Uhr speichert nur Stimmen: Geräusche mit der Tonhöhe einer sprechenden Person, die sich wie eine Stimme verändert. Jeder Sprachabschnitt, der nach einer Minute Stille oder spätestens nach 10 Minuten endet, wird an deine Machine gesendet. Sprachabschnitte während eines Kalender-Meetings werden zu den Notizen dieses Meetings hinzugefügt.

Alles andere wird unauffällig als Unterhaltung gespeichert. Sprachabschnitte, zwischen denen nur wenige Minuten oder weniger liegen, werden zu einer Unterhaltung zusammengefasst, mit einem Transkript und einem Satz Notizen. Sie fließen wie deine anderen Quellen in die Suche, deinen Graph und das Gedächtnis ein, erstellen aber keine Aufgabe namens „Notizen von deiner Aufnahme“. Nur ein echter nächster Schritt wird zu einer Aufgabe, etwa etwas, das du versprochen hast oder worum dich jemand gebeten hat. Als Quelle dient die Unterhaltung.

Stille, Geräusche wie Rascheln, Schritte oder Verkehr, ein gleichmäßiges Summen wie von einem Ventilator oder Kühlschrank und kurze Geräusche verlassen die Uhr nie. Das gilt auch für Sprachabschnitte mit nur wenig Sprache und für Musik, die kaum Pausen hat, wie viele Popsongs. Gespräche aus dem Fernseher oder Gespräche mit leiser Hintergrundmusik werden gespeichert. Gespräche über fast genauso laute Musik möglicherweise nicht. Jeder Sprachabschnitt wird von der Uhr und dem Handy gelöscht, sobald deine Machine ihn erhalten hat.

Nach einer App-Aktualisierung, einem Neustart der Uhr oder wenn die Uhr die App beendet, um Speicherplatz freizugeben, darf Android Apps das Mikrofon nicht selbst wieder einschalten lassen. Auf dem Zifferblatt und in den Mitteilungen zeigt die Uhr dann **Zuhören nach einer Aktualisierung beendet** (oder nach einem Neustart) an. Tippe einmal, um das Zuhören wieder zu starten. Wenn du es pausiert oder beendet hast, bleibt es dabei und es wird nichts angezeigt.

Ein eingeschaltetes Mikrofon verbraucht Akku. Wenn es ruhig ist, hört die Uhr deshalb nur kurz hin: Alle 5 Sekunden ist das Mikrofon eine halbe Sekunde lang eingeschaltet, dazwischen ist es aus und die Uhr im Ruhemodus. Sobald die Uhr etwas hört, das eine Stimme sein könnte, bleibt das Mikrofon eingeschaltet, bis der Sprachabschnitt endet. Deshalb werden die ersten 2 oder 3 Sekunden einer Unterhaltung meist verpasst, gelegentlich bis zu etwa 5 Sekunden. Kurze Äußerungen wurden ohnehin nie gespeichert.

Das Mikrofon schaltet sich außerdem automatisch aus, wenn die Uhr nicht am Handgelenk getragen wird oder der Schlafenszeit- oder Theatermodus aktiv ist. Auf dem Hauptbildschirm steht dann **Nicht am Handgelenk: Mikrofon aus** oder **Schlafenszeit: Mikrofon aus**. Sobald du die Uhr wieder trägst, wird das Zuhören automatisch fortgesetzt. Nicht jede Uhr teilt Apps mit, wenn sie abgenommen wird.

Um weniger Daten zu übertragen, komprimiert die Uhr das Audio auf etwa ein Zehntel seiner ursprünglichen Größe (mit einer aktuellen Handy-App). Sie sendet es alle paar Minuten in Paketen statt alle 30 Sekunden, beim Aufladen sofort. Deshalb kommen die Notizen einige Minuten später.

Unter **Zuhören beenden** zeigt die Uhr nach 15 Minuten den Akkuverbrauch pro Stunde an, danach den Akkustand zu Beginn des Zuhörens und den aktuellen Stand. Die Zeit am Ladegerät wird nicht mitgezählt. Sobald du die Uhr vom Ladegerät nimmst, beginnt die Messung von vorn. Nach dem Beenden bleibt der letzte Messwert stehen. Sag den Menschen um dich herum Bescheid, wenn das Zuhören aktiv ist.

## Wenn dein Handy nicht in der Nähe ist

Ist dein Handy nicht in der Nähe, zeigt die Uhr **Handy nicht verbunden** an. Live-**Sprechen** benötigt das Handy und startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie aufgenommene Meeting-Clips bleiben privat in der Warteschlange auf der Uhr. Sie werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und versuchen es erneut.

Eine Aufnahme, die noch auf das Senden wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du jetzt auf deinem Handy bei einer anderen Machine angemeldet bist, verwirft die Uhr den Eintrag und teilt dir das mit, statt ihn an diese Machine zu senden.
