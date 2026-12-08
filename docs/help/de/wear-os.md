---
title: Wear OS-App
area: getting-started
summary: Füge per Sprache Aufgaben hinzu, sprich mit The Machine, verwalte deine Aufgaben und nimm Meeting-Notizen auf deiner Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 229bf4a85c0a9134
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Zugangsdaten. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App, und das Handy kommuniziert mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben** sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was erledigt werden muss. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie über **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du die Aufgabe mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal bittet die Uhr um Zugriff aufs Mikrofon.

Wenn dein Handy nicht in der Nähe ist, behält die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst The Machine auch als digitale Assistentin deiner Uhr festlegen, die du durch langes Drücken startest. So öffnest du die vollständige Talk-Seitenleiste. Sie geht **Für dich** der Reihe nach durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „mach es“ und „einen Fehler melden“. Weitere Infos findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer wiedergegeben und über dein gekoppeltes Android-Handy übertragen. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dieselbe Talk-Sitzung fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Hier beenden und starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), gesendet wird nur nach einer eindeutigen Bestätigung. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten auf den Bildschirm deines Handys oder Computers.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Es ist dieselbe Anzahl wie in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der obersten 3 Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Anfragen aus deiner Fleet und Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Do., fällig“). Tippe dann auf **Sprechen**, **Erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur über das Vorlesen und Bestätigen in Talk oder auf deinem Handy oder Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach Updates. Das Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meeting-Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer sowie die Schaltflächen **Pausieren** und **Stoppen** an. Auf dem Zifferblatt erscheint außerdem eine Anzeige für die laufende Aufnahme. Die Aufnahme kann bis zu 2 Stunden dauern. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht die Aufnahme weiter.

Der Ton wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalender-Meeting zu, das sich zeitlich damit überschneidet (nur wenn es genau ein solches Meeting gibt), und erstellt Meeting-Notizen sowie Nachfassaufgaben. Wenn sich kein Meeting mit der Aufnahme überschneidet, werden die Notizen als deine eigenen gespeichert.

Wenn die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe mit dem Titel **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Meeting-Namen) öffnet sie. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, gehört dir.

Sobald deine Machine bestätigt, dass sie einen Clip empfangen hat, wird das Audio sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des von dir konfigurierten KI-Anbieters deiner Machine gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Sprechen** ist das Handy erforderlich. Die Funktion startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben geschützt auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch nicht gesendet wurde, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was in der Warteschlange liegt, gehört zu der Machine, bei der dein Handy zum Zeitpunkt der Erstellung angemeldet war. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Inhalte und weist dich darauf hin, statt sie an diese Machine zu senden.
