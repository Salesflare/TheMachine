---
title: Wear OS-Uhren-App
area: getting-started
summary: Füge per Sprachbefehl eine Aufgabe hinzu, sprich mit The Machine, verwalte deine Aufgaben und nimm Meeting-Notizen auf deiner Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deines gekoppelten Android-Handys. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Die Uhr speichert weder die Adresse deiner Machine noch Cookies oder Zugangsdaten. Jede Anfrage geht über Googles Wearable Data Layer von der Uhr an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch von deinem Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **„Aufgabe hinzufügen“**, **„Sprechen“** und **Aufgaben** sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Per Sprachbefehl eine Aufgabe hinzufügen

**„Aufgabe hinzufügen“** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drück darauf und sag, was erledigt werden muss. Die Uhr hört sofort zu. Wenn du aufhörst zu sprechen, fügt deine Machine es als Aufgabe hinzu, genau wie mit **„Neue Aufgabe“** in der App. **Hinzugefügt** zeigt den Titel an. Einige Minuten lang kannst du die Aktion mit **Rückgängig** zurücknehmen. Wenn du stattdessen tippen möchtest, drück auf **Tastatur**. Beim ersten Mal fragt die Uhr nach Zugriff auf das Mikrofon.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe. Sobald dein Handy wieder da ist, wird sie an deine Machine gesendet.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder in der Kachel **„Sprechen“** auf **„Sprechen“**. Oder leg The Machine als digitale Assistentin deiner Uhr fest, die sich durch langes Drücken öffnen lässt. So startest du das vollständige Talk-Erlebnis in der Seitenleiste. Es geht die Einträge unter **Für dich** nacheinander durch, liest Entwürfe vor und ändert sie, stellt Aufgaben zurück oder markiert sie als erledigt, fügt Aufgaben hinzu, sucht Personen, Projekte, Meetings und Versprechen heraus, erinnert sich an frühere Gespräche und unterstützt die Befehle „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Talk darauf, dass du auf **„Sprechen“** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **„Sprechen“**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Talk in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown an).

Für die Audioübertragung nutzt die Uhr ihr Mikrofon und ihren Lautsprecher oder verbundene Bluetooth-Kopfhörer. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um Talk zu unterbrechen. Das Uhrenmikrofon ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird nie gespeichert. Eine laufende Aktivität hält Talk auch bei ausgeschaltetem Bildschirm aufrecht. Wenn du dich verabschiedest, wird Talk beendet.

Wenn die Verbindung zu deinem Handy kurz abbricht, zeigt die Uhr **„Verbindung wird wiederhergestellt…“** an und setzt denselben Talk fort. Wenn Talk bereits auf deinem Computer geöffnet ist, bietet die Uhr **„Hier beenden und starten“** an.

Beim Senden per Sprachbefehl gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. **Rückgängig** zeigt auf dem Uhrenbildschirm und per Sprachansage einen Countdown an. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl entspricht der unter **Für dich** in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die drei obersten Titel. In der Uhren-App werden alle Einträge unter **Für dich** in derselben Reihenfolge wie in der App angezeigt. Anfragen aus deiner Fleet und alle Aufgaben nach den ersten 100 bleiben auf deinem Handy. Am Ende der Liste steht ihre Anzahl.

Tippe auf eine beliebige Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu sehen („Fällig morgen“, „Fällig Do.“). Tippe dann auf **„Sprechen“**, **„Als erledigt markieren“** oder **„Zurückstellen“**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Du kannst nur über Talk mit Vorlesen und Bestätigung oder auf deinem Handy oder Computer senden.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig per Timer nach neuen Aufgaben. Dein Handy sendet neue Aufgaben, wenn deine Machine ein Update schickt, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach neuen Aufgaben.

## Meeting-Notizen aufnehmen

Tippe auf der Uhr oder in der Kachel **„Sprechen“** auf **„Meeting aufnehmen“**. Auf dem Bildschirm erscheint eine Erinnerung, den anderen Personen im Meeting mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du auf **„Aufnahme starten“** tippst.

Während der Aufnahme zeigt die Uhr einen laufenden Timer, die Schaltfläche **Stoppen** und einen Aktivitätsindikator auf dem Zifferblatt an. Die Aufnahme kann bis zu 2 Stunden dauern.

Die Audioaufnahme wird in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie dem Kalender-Meeting zu, das sich zeitlich damit überschneidet (nur wenn genau ein Meeting infrage kommt), und erstellt Meeting-Notizen sowie Aufgaben zur Nachverfolgung. Überschneidet sich kein einzelnes Meeting mit der Aufnahme, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen bereit sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Eine Aufgabe namens **„Notizen aus deiner Aufnahme um 14:02“** (oder **„Notizen aus“** gefolgt vom Namen des Meetings) öffnet sie. Ein nächster Schritt, den sonst niemand übernommen hat, gehört dir.

Sobald deine Machine bestätigt, dass sie jeden Clip erhalten hat, wird das Audio sowohl von der Uhr als auch vom Handy gelöscht. Es wird nichts an Drittanbieter außerhalb des von dir eingerichteten KI-Anbieters deiner Machine gesendet.

## Wenn dein Handy nicht da ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **„Handy nicht verbunden“** an. Für Talk im **Live**-Modus wird das Handy benötigt. Talk startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **„Aufgabe hinzufügen“**, **„Als erledigt markieren“**, **„Zurückstellen“** und aufgenommene Meeting-Clips bleiben sicher auf der Uhr gespeichert und werden automatisch gesendet, sobald sich dein Handy wieder verbindet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und der Sendeversuch wird wiederholt.

Eine Aufnahme, die auf den Versand wartet, wird nie automatisch gelöscht. Unter **„Meeting aufnehmen“** kannst du sie mit **Jetzt senden** verschicken oder mit **Verwerfen** löschen.

Alles, was in der Warteschlange steht, gehört zu der Machine, bei der dein Handy zum Zeitpunkt der Erstellung angemeldet war. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr die Einträge und informiert dich, statt sie an diese Machine zu senden.
