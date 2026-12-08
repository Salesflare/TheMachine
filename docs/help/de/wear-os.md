---
title: Wear OS App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprachbefehl hinzu, sprich mit The Machine, bearbeite deine wichtigsten Aufgaben und nimm Meetingnotizen mit einer Wear OS Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
Die Begleit-App für Wear OS ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Du musst die Uhr nicht separat koppeln oder dich dort anmelden.

Auf der Uhr werden weder die Adresse deiner Machine noch Cookies oder Anmeldedaten gespeichert. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App. Von dort aus kommuniziert die App mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Sprechen**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprachbefehl hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Tippe darauf und sag, was zu tun ist. Deine Machine fügt es als Aufgabe hinzu, genau wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Live am Handgelenk mit The Machine sprechen

Tippe auf dem Hauptbildschirm oder auf der Kachel **Sprechen** auf **Sprechen**. Du kannst The Machine auch als digitale Assistentin für langes Drücken auf deiner Uhr festlegen, um die vollständige Talk-Funktion in der Seitenleiste zu starten. Sie geht deine Aufgaben unter **Für dich** nacheinander durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ sowie „einen Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk, bis du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt im letzten Moment einen Countdown an).

Der Ton wird über Mikrofon und Lautsprecher der Uhr oder über verbundene Bluetooth-Kopfhörer übertragen, falls vorhanden. Die Übertragung läuft über dein gekoppeltes Android-Handy. Du kannst Talk jederzeit durch Sprechen unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Wiedergabe nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dieselbe Unterhaltung fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprachbefehl gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), nur ein eindeutiges Ja löst das Senden aus, der Countdown für **Rückgängig** wird auf dem Uhrbildschirm und per Sprachbefehl angezeigt, und zu lange Entwürfe warten, bis du dein Handy oder deinen Computer verwendest.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zum Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl ist dieselbe wie unter **Für dich** in der App. Tippe darauf, um die App auf der Uhr zu öffnen. Die Kachel **Aufgaben** zeigt die drei wichtigsten Titel.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Am Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Senden ist nur möglich, nachdem Talk den Inhalt vorgelesen hat und du ihn bestätigt hast, oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach neuen Aufgaben. Deine Machine sendet Aktualisierungen an dein Handy, wenn sie eine Aktualisierung verschickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die App, die Kachel oder die Komplikation öffnest und die Aufgaben älter als 15 Minuten sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Meetingnotizen aufnehmen

Tippe auf der Uhr oder auf der Kachel **Sprechen** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Teilnehmenden mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** tippst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltfläche **Stoppen** und eine Anzeige auf dem Zifferblatt. Die Aufnahme kann bis zu 2 Stunden dauern.

Der Ton wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert ihn wie bei der [Spracheingabe](voice-input.md), ordnet ihn dem Kalendermeeting zu, das sich zeitlich damit überschneidet (nur wenn genau ein Meeting passt), und erstellt Meetingnotizen und Nachfassaufgaben. Wenn sich kein Meeting zeitlich damit überschneidet, werden die Notizen als deine eigenen gespeichert.

Der Ton wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Drittanbieter außerhalb des für deine Machine konfigurierten KI-Anbieters gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** im Live-Modus ist das Handy erforderlich. Die Funktion startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgenommene Meeting-Clips bleiben privat auf der Uhr gespeichert und werden automatisch gesendet, sobald sich dein Handy wieder verbindet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange wartet, gehört zu der Machine, bei der dein Handy zum Zeitpunkt der Erstellung angemeldet war. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Inhalte und teilt dir das mit, anstatt sie dorthin zu senden.
