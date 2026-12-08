---
title: Wear OS App für die Uhr
area: getting-started
summary: Füge Aufgaben per Sprache hinzu, sprich mit The Machine, verwalte deine Aufgaben und zeichne Meeting-Notizen mit einer Wear OS Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
Die Wear OS Begleit-App ist in [The Machine für Android](mobile-app.md) auf Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung über dein gekoppeltes Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Anmeldedaten. Jede Anfrage wird über Googles Wearable Data Layer von der Uhr an die Handy-App gesendet. Das Handy kommuniziert dann mit deiner Machine.

## Einrichten

1. Installiere The Machine aus Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben ankommen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kachel **Aufgabe hinzufügen**, die Kachel **Talk**, die Kachel **Aufgaben** und die Komplikation **Aufgaben** zum Zifferblatt hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist: Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie **Neue Aufgabe** in der App. Unter **Hinzugefügt** wird der Titel angezeigt. Einige Minuten lang kannst du sie mit **Rückgängig** entfernen, als wäre sie nie hinzugefügt worden. Wenn du stattdessen tippen möchtest, drücke **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder in der Kachel auf **Talk**. Du kannst The Machine auch als digitale Assistentin deiner Uhr festlegen, die durch langes Drücken gestartet wird. So startest du Talk in der vollständigen Seitenleiste. Talk geht **Für dich** Punkt für Punkt durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht nach Personen, Projekten, Meetings und Versprechen, erinnert sich an frühere Gespräche und unterstützt „ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **Talk** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Talk**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste läuft bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung werden Mikrofon und Lautsprecher der Uhr verwendet oder, falls verbunden, Bluetooth-Ohrhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um Talk zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** angezeigt wird und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk bei ausgeschaltetem Bildschirm aktiv. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt denselben Talk fort. Wenn Talk auf deinem Computer bereits geöffnet ist, bietet die Uhr **Beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zeigt einen Countdown auf dem Bildschirm der Uhr und per Sprache an. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zu deinem Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl entspricht der in der App unter **Für dich** angezeigten Zahl. Tippe darauf, um die App auf der Uhr zu öffnen. Die Kachel **Aufgaben** zeigt die drei wichtigsten Titel an. In der Uhren-App werden alle Aufgaben aus **Für dich** in derselben Reihenfolge wie in der App aufgelistet. Anfragen aus deiner Fleet und alle Aufgaben ab der 101. bleiben auf deinem Handy. Am Ende der Liste wird ihre Anzahl angezeigt.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Fällig morgen“, „Fällig Do.“). Tippe dann auf **Talk**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Du kannst nur über Talk mit Vorlesen und Bestätigen oder auf deinem Handy oder Computer senden.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach Updates. Das Handy überträgt neue Aufgaben, wenn deine Machine ein Update sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, bittet die Uhr dein Handy um neue Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder in der Kachel **Talk** auf **Meeting aufnehmen**. Auf dem Bildschirm erscheint die Erinnerung, den anderen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr einen Live-Timer, die Schaltfläche **Stoppen** und eine laufende Aktivität auf dem Zifferblatt an. Die Aufnahme kann bis zu 2 Stunden dauern.

Das Audio wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert es wie bei der [Spracheingabe](voice-input.md), ordnet es dem Kalender-Meeting zu, das sich zeitlich damit überschneidet (nur wenn genau ein Meeting infrage kommt), und erstellt Meeting-Notizen und Nachfassaufgaben. Überschneidet sich die Aufnahme nicht mit genau einem Meeting, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe **Notizen aus deiner Aufnahme um 14:02** (oder **Notizen aus** dem Namen des Meetings) öffnet sie. Ein nächster Schritt, um den sich sonst niemand kümmert, wird dir zugewiesen.

Das Audio wird sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Es wird ausschließlich an den für deine Machine konfigurierten KI-Anbieter weitergegeben, nicht an andere Dritte.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für Live-**Talk** ist das Handy erforderlich. Talk startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgezeichnete Meeting-Clips werden vertraulich auf der Uhr zwischengespeichert und automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine Aufnahme, die noch auf den Versand wartet, wird nie automatisch gelöscht. Unter **Meeting aufnehmen** wird sie mit **Jetzt senden** und **Verwerfen** aufgeführt.

Alles, was noch aussteht, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die ausstehenden Inhalte und weist dich darauf hin, statt sie an diese Machine zu senden.
