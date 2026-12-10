---
title: Wear OS-App für deine Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, sprich mit The Machine, verwalte deine Aufgaben und nimm Meeting-Notizen mit einer Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Zugangsdaten. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy auf die Uhr übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, wird auf der Uhr **Wird aktualisiert…** angezeigt.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben** sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Die Uhr hört sofort zu. Sobald du aufhörst zu sprechen, fügt deine Machine den Gesagten als Aufgabe hinzu, genau wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel der Aufgabe an. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, bleibt die Aufgabe auf der Uhr. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Live mit deiner Uhr sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel auf **Sprechen**, oder richte The Machine als digitale Assistentin ein, die sich durch langes Drücken auf deiner Uhr öffnen lässt. So startest du Talk in der Seitenleiste. Talk geht **Für dich** nacheinander durch, liest Entwürfe vor und ändert sie, stellt sie zurück oder markiert sie als erledigt. Außerdem fügt Talk Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Kopfhörer gestreamt. Dafür wird dein gekoppeltes Android-Handy verwendet. Du kannst Talk jederzeit unterbrechen, indem du hineinredest. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Der Ton wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein deutliches Ja löst den Versand aus. **Rückgängig** zeigt auf dem Uhrbildschirm und per Sprache einen Countdown an. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

Die Uhr zeigt keine Entwürfe an und markiert sie nicht als gelesen. Du kannst Entwürfe selbst auf deinem Handy oder Computer lesen.

## Aufgaben auf deiner Uhr

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der ersten drei Aufgaben. In der Uhren-App werden alle Aufgaben unter **Für dich** in derselben Reihenfolge wie in der App angezeigt. Anfragen aus deiner Fleet sowie alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu sehen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur möglich, wenn Talk den Inhalt vorliest und du ihn bestätigst, oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht in festen Abständen nach neuen Aufgaben. Dein Handy überträgt neue Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Meeting-Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr bis zu 2 Stunden lang einen Live-Timer, die Schaltflächen **Pausieren** und **Stoppen** sowie eine Aktivitätsanzeige auf dem Zifferblatt an. **Pausieren** schaltet das Mikrofon aus und hält den Timer an. Mit **Fortsetzen** geht die Aufnahme weiter.

Der Ton wird in 30-Sekunden-Clips an dein Handy gestreamt. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalender-Meeting zu, das sich zeitlich mit der Aufnahme überschneidet (nur wenn es genau eines gibt), und erstellt Meeting-Notizen und Folgeaufgaben. Wenn sich die Aufnahme mit keinem Meeting überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** gefolgt vom Namen des Meetings) öffnet die Notizen. Ein nächster Schritt, um den sich sonst niemand gekümmert hat, gehört dir.

Der Ton wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Sprechen** ist das Handy erforderlich. Talk startet erst wieder, wenn die Verbindung besteht. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren** und **Zurückstellen** sowie Meeting-Aufnahmeclips werden privat auf der Uhr zwischengespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange liegt, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die ausstehenden Inhalte und teilt dir das mit, statt sie an diese Machine zu senden.
