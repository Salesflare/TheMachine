---
title: Wear OS-App für Smartwatches
area: getting-started
summary: Füge per Sprache eine Aufgabe hinzu, sprich mit The Machine, erledige deine wichtigsten Aufgaben und nimm Besprechungsnotizen mit einer Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
Die Wear OS-Begleit-App ist in [The Machine für Android](mobile-app.md) bei Google Play enthalten (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung deiner gekoppelten Android-Handy-App. Auf der Uhr brauchst du weder eine separate Kopplung noch eine Anmeldung.

Die Uhr speichert niemals die Adresse, Cookies oder Zugangsdaten deiner Machine. Jede Anfrage geht von der Uhr über Googles Wearable Data Layer an die Handy-App. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Deine Aufgaben werden automatisch vom Handy übertragen, ohne dass du die Handy-App öffnen musst. Bis die ersten Aufgaben eintreffen, zeigt die Uhr **Wird aktualisiert…** an.
4. Optional: Füge die Kacheln **Aufgabe hinzufügen**, **Sprechen** und **Aufgaben** sowie die Zifferblatt-Komplikation **Aufgaben** hinzu.

## Aufgaben per Sprache hinzufügen

**Aufgabe hinzufügen** ist die erste Schaltfläche auf dem Hauptbildschirm der Uhr und hat eine eigene Kachel. Drücke darauf und sag, was zu tun ist. Deine Machine fügt es als Aufgabe hinzu, wie bei **Neue Aufgabe** in der App. **Hinzugefügt** zeigt den Titel an. Du kannst die Aktion einige Minuten lang mit **Rückgängig** rückgängig machen.

Wenn dein Handy nicht in der Nähe ist, speichert die Uhr die Aufgabe und sendet sie an deine Machine, sobald dein Handy wieder da ist.

## Direkt am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder in der Kachel auf **Sprechen** oder lege The Machine als App für den digitalen Assistenten fest, die durch langes Drücken auf deiner Uhr geöffnet wird. So startest du das vollständige Sprechen in der Seitenleiste. Dabei werden die Einträge unter **Für dich** nacheinander durchgegangen, Entwürfe vorgelesen und geändert, Aufgaben zurückgestellt oder als erledigt markiert, Aufgaben hinzugefügt, Personen, Projekte, Besprechungen und Versprechen gesucht und frühere Gespräche berücksichtigt. Außerdem werden die Sprachbefehle „Ausführen“ und „Fehler melden“ unterstützt. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Kopfhörer übertragen. Die Übertragung läuft über dein gekoppeltes Android-Handy. Du kannst sprechen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und der Ton nicht stummgeschaltet ist. Audio wird niemals gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Bildschirm am Laufen. Wenn du dich verabschiedest, wird die Sitzung beendet.

Wird die Verbindung zu deinem Handy kurz unterbrochen, zeigt die Uhr **Verbindung wird wiederhergestellt…** an und setzt dasselbe Gespräch fort. Wenn Sprechen bereits auf deinem Computer geöffnet ist, bietet die Uhr **Dort beenden und hier starten** an.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird laut vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text). Nur ein eindeutiges Ja löst den Versand aus. Der Countdown für **Rückgängig** läuft auf dem Uhrbildschirm und per Sprache. Zu lange Entwürfe warten, bis du den Bildschirm deines Handys oder Computers verwendest.

## Aufgaben am Handgelenk

Füge deinem Zifferblatt die Komplikation **Aufgaben** hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Zahl entspricht der Anzeige unter **Für dich** in der App. Tippe darauf, um die Uhren-App zu öffnen. Die Kachel **Aufgaben** zeigt die Titel der drei wichtigsten Aufgaben.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu sehen („Morgen fällig“, „Do. fällig“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Schaltfläche zum Senden. Gesendet wird nur über das Vorlesen und Bestätigen in Sprechen oder über dein Handy oder deinen Computer.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig nach neuen Aufgaben. Das Handy überträgt aktuelle Aufgaben, wenn deine Machine eine Aktualisierung sendet, nach einer Aktion und alle 15 Minuten, solange eine Uhr gekoppelt ist, auch wenn die Handy-App geschlossen ist. Wenn du die Uhren-App, die Kachel oder die Komplikation öffnest und die Aufgaben älter sind, fragt die Uhr dein Handy nach aktuellen Aufgaben.

## Besprechungsnotizen aufnehmen

Tippe auf der Uhr oder in der Kachel **Sprechen** auf **Besprechung aufnehmen**. Auf dem Bildschirm erscheint der Hinweis, den anderen Personen in der Besprechung mitzuteilen, dass die Aufnahme läuft. Die Aufnahme beginnt erst, wenn du **Aufnahme starten** drückst.

Während der Aufnahme zeigt die Uhr bis zu 2 Stunden lang einen Live-Timer, die Schaltfläche **Stoppen** und eine Aktivitätsanzeige auf dem Zifferblatt an.

Die Audiodaten werden in 30-Sekunden-Clips an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie der Kalenderbesprechung zu, mit der sie sich überschneiden (nur wenn genau eine Besprechung infrage kommt), und erstellt Besprechungsnotizen und Folgeaufgaben. Wenn sich keine einzelne überlappende Besprechung finden lässt, werden die Notizen als deine eigenen gespeichert.

Sobald die Notizen fertig sind, zeigen dein Handy und deine Uhr **Notizen sind bereit** an. Die Aufgabe **Notizen von deiner Aufnahme um 14:02** (oder **Notizen von** gefolgt vom Namen der Besprechung) öffnet sie. Ein nächster Schritt, den sonst niemand übernommen hat, wird dir zugewiesen.

Die Audiodaten werden sowohl von der Uhr als auch vom Handy gelöscht, sobald deine Machine den Empfang jedes Clips bestätigt. Nichts wird an Dritte außerhalb des von deiner Machine konfigurierten KI-Anbieters gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** ist das Handy erforderlich. Die Sitzung startet erst, wenn die Verbindung wiederhergestellt ist. Aktionen wie **Aufgabe hinzufügen**, **Als erledigt markieren**, **Zurückstellen** und aufgezeichnete Besprechungsclips werden privat auf der Uhr in eine Warteschlange gestellt und automatisch gesendet, sobald sich dein Handy wieder verbindet. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und es wird erneut versucht.

Eine Aufnahme, die noch auf den Versand wartet, wird niemals automatisch gelöscht. Unter **Besprechung aufnehmen** wird sie mit den Optionen **Jetzt senden** und **Verwerfen** angezeigt.

Alles, was in der Warteschlange wartet, gehört zu der Machine, bei der dein Handy angemeldet war, als du es erstellt hast. Wenn dein Handy jetzt bei einer anderen Machine angemeldet ist, verwirft die Uhr den Eintrag und weist dich darauf hin, statt ihn an diese Machine zu senden.
