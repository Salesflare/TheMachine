---
title: Wear OS-App für die Uhr
area: getting-started
summary: Füge per Sprache eine Aufgabe hinzu, erhalte sofort Antworten, sprich mit The Machine, verwalte deine Aufgaben und nimm Meetingnotizen mit einer Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel „**Aufgabe hinzufügen**“, die Kachel „**Sprechen**“, die Kachel „**Aufgaben**“ und die Zifferblattkomplikation „**Aufgaben**“ hinzu.

## Aufgaben per Sprache hinzufügen

„**Aufgabe hinzufügen**“ ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie „**Neue Aufgabe**“ in der App. **Hinzugefügt** zeigt den Titel der Aufgabe an. Einige Minuten lang kannst du sie mit „**Rückgängig**“ entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drück auf „**Tastatur**“. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Sofortige Antworten

Leg The Machine als App für den digitalen Assistenten deiner Uhr fest, der per langem Tastendruck geöffnet wird. Halte die Taste gedrückt und stell eine Frage. Auf einige häufige Fragen gibt die Uhr in etwa einer Sekunde eine Antwort. Dafür nutzt sie die Aufgaben und Meetings, die bereits auf deiner Uhr sind, ganz ohne KI-Anfrage:

- „Was steht auf meiner Liste?“: Anzahl der Aufgaben unter **Für dich** und die ersten drei Aufgaben.
- „Was kommt als Nächstes?“: die oberste Aufgabe unter **Für dich**.
- „Gibt es etwas Dringendes?“: heute fällige oder überfällige Aufgaben.
- „Wann ist mein nächstes Meeting?“: das nächste Meeting innerhalb der kommenden 24 Stunden und die Uhrzeit.
- „Füge … zu meiner Liste hinzu“ oder „Erinnere mich daran, …“: Fügt eine Aufgabe hinzu, genau wie „**Aufgabe hinzufügen**“.

Die Uhr erkennt diese Fragen in ihrer eigenen Sprache. Tippe in der Antwort auf eine Aufgabe, um sie zu öffnen, oder auf „**Sprechen**“, um fortzufahren. Bei allen anderen Fragen wird sofort „**Sprechen**“ geöffnet. Stell die Frage dort noch einmal. Wenn du eine der oben genannten Fragen über „**Aufgabe hinzufügen**“ stellst, erhältst du eine Antwort, statt eine Aufgabe hinzuzufügen.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel „**Sprechen**“ auf „**Sprechen**“. Du kannst auch dem Assistenten, den du per langem Tastendruck öffnest, eine andere Frage stellen. Dadurch wird das vollständige Sprechen in der Seitenleiste gestartet. Es geht deine Aufgaben unter **Für dich** eine nach der anderen durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu und sucht nach Personen, Projekten, Meetings und Versprechen. Es erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf „**Sprechen**“ tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf „**Sprechen**“, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung nutzt die App das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird die Sitzung beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dieselbe Unterhaltung fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr „**Beenden und hier starten**“ an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein klares Ja löst den Versand aus. „**Rückgängig**“ zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Auf der Uhr werden keine Entwürfe angezeigt und sie werden nicht als gelesen markiert. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben am Handgelenk

Füge die Komplikation „**Aufgaben**“ zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Es ist dieselbe Anzahl, die **Für dich** in der App anzeigt. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel „**Aufgaben**“ zeigt die Titel der drei obersten Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgeführt. Fragen aus deiner Fleet und alle Aufgaben hinter den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Am Do. fällig“). Tippe dann auf „**Sprechen**“, „**Als erledigt markieren**“ oder „**Zurückstellen**“. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Sprechen oder auf deinem Handy oder Computer.

Um Akku zu sparen, fragt die Uhr nie nach einem festen Zeitplan nach neuen Aufgaben. Das Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist. Das gilt auch, wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meetingnotizen aufnehmen

Tippe auf der Uhr oder auf der Kachel „**Sprechen**“ auf „**Meeting aufnehmen**“. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meetingteilnehmern mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf „**Aufnahme starten**“ drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltflächen „**Pausieren**“ und „**Stoppen**“ sowie eine Aktivitätsanzeige auf dem Zifferblatt an. Die Aufnahme kann bis zu 2 Stunden dauern. Mit „**Pausieren**“ wird das Mikrofon ausgeschaltet und der Timer angehalten. Mit „**Fortsetzen**“ läuft dieselbe Aufnahme weiter.

Die Audiodaten werden in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie dem Kalender-Meeting zu, mit dem sie sich zeitlich überschneiden, sofern es genau ein passendes Meeting gibt, und erstellt Meetingnotizen und Nachfassaufgaben. Wenn sich die Aufnahme mit keinem Meeting überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen des Meetings) öffnet sie. Ein nächster Schritt, den sonst niemand übernommen hat, gehört dir.

Die Audiodaten werden sowohl auf der Uhr als auch auf dem Handy gelöscht, sobald deine Machine den Erhalt jedes Clips bestätigt. Nichts wird an Dritte außerhalb des für deine Machine konfigurierten KI-Anbieters gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-„**Sprechen**“ wird das Handy benötigt. Die Funktion startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie „**Aufgabe hinzufügen**“, „**Als erledigt markieren**“ und „**Zurückstellen**“ sowie aufgenommene Meetingclips bleiben privat auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald die Verbindung zu deinem Handy wiederhergestellt ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter „**Meeting aufnehmen**“ wird sie mit den Optionen „**Jetzt senden**“ und „**Verwerfen**“ aufgeführt.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der du auf deinem Handy angemeldet warst, als du es erstellt hast. Wenn du auf deinem Handy jetzt bei einer anderen Machine angemeldet bist, verwirft die Uhr den Eintrag und teilt dir das mit, statt ihn an diese Machine zu senden.
