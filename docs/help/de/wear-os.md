---
title: Wear OS-App für die Uhr
area: getting-started
summary: Sprich mit The Machine, erledige deine wichtigsten Aufgaben und zeichne Besprechungsnotizen mit einer Wear OS-Uhr auf.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
Die Wear OS-Begleit-App ist zusammen mit [The Machine für Android](mobile-app.md) bei Google Play erhältlich (Wear OS 4 und höher). Sie nutzt die bestehende Anmeldung auf deinem gekoppelten Android-Handy. Eine separate Kopplung oder Anmeldung auf der Uhr ist nicht nötig.

Auf der Uhr werden niemals die Adresse deiner Machine, Cookies oder Anmeldedaten gespeichert. Jede Anfrage wird über Googles Wearable Data Layer von der Uhr an die Handy-App gesendet. Das Handy kommuniziert dann mit deiner Machine.

## Einrichtung

1. Installiere The Machine über Google Play auf deinem Android-Handy und melde dich an.
2. Öffne Google Play auf deiner Wear OS-Uhr und installiere The Machine unter „Apps auf deinem Handy“.
3. Öffne The Machine einmal auf der Uhr. Deine Aufgaben werden automatisch vom Handy übertragen.
4. Optional: Füge die Kachel **Sprechen**, die Kachel **Aufgaben** und die **Aufgaben**-Komplikation zum Zifferblatt hinzu.

## Live am Handgelenk sprechen

Tippe auf dem Hauptbildschirm oder in der Kachel **Sprechen** auf **Sprechen**. Oder lege The Machine als App für den digitalen Assistenten fest, die sich durch langes Drücken auf deiner Uhr öffnet. So startest du das vollständige Sprechen in der Seitenleiste. Es geht die Einträge unter **Für dich** nacheinander durch, liest Entwürfe vor und ändert sie, stellt sie zurück, markiert sie als erledigt, fügt Aufgaben hinzu, sucht Personen, Projekte, Besprechungen und Versprechen heraus, erinnert sich an frühere Gespräche und unterstützt „Ausführen“ und „Fehler melden“. Weitere Informationen findest du unter [Live sprechen](talk-live.md#on-your-watch).

Wenn eine andere App The Machine öffnet, wartet Sprechen darauf, dass du auf **Sprechen** tippst.

Öffne eine beliebige Aufgabe auf der Uhr und tippe auf **Sprechen**, um nur über diese Aufgabe zu sprechen (bis zu 10 Minuten; das Sprechen in der Seitenleiste dauert bis zu 30 Minuten und zeigt in der letzten Minute einen Countdown).

Für die Audioübertragung werden das Mikrofon und der Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer verwendet. Die Übertragung läuft über dein gekoppeltes Android-Handy. Sprich einfach dazwischen, um zu unterbrechen. Das Mikrofon der Uhr ist nur eingeschaltet, wenn **Live** aktiv und die Stummschaltung aus ist. Audio wird niemals gespeichert. Eine laufende Aktivität hält Sprechen bei ausgeschaltetem Display aktiv. Wenn du dich verabschiedest, wird die Sitzung beendet.

Beim Senden per Sprache gelten dieselben Regeln wie auf deiner Machine: Der gesamte Entwurf wird vorgelesen (Empfänger, Cc, Bcc, Betreff, Dateien und Text), gesendet wird nur nach einer eindeutigen Bestätigung, **Rückgängig** zählt auf dem Uhrendisplay und per Sprache herunter, und zu lange Entwürfe warten auf dein Handy oder deinen Computerbildschirm.

## Aufgaben am Handgelenk

Füge die Komplikation **Aufgaben** zum Zifferblatt hinzu, um zu sehen, wie viele Aufgaben unter **Für dich** warten. Die Kachel **Aufgaben** zeigt die drei wichtigsten Titel.

Tippe auf eine Aufgabe, um ihren Titel, eine einzeilige Zusammenfassung und den Fälligkeitstermin zu lesen („Morgen fällig“, „Fällig am Do.“). Tippe dann auf **Sprechen**, **Als erledigt markieren** oder **Zurückstellen**. Auf der Uhr gibt es keine direkte Senden-Schaltfläche. Senden ist nur über das Vorlesen und Bestätigen in Sprechen oder über dein Handy oder deinen Computer möglich.

Um Akku zu sparen, fragt die Uhr nicht regelmäßig automatisch nach neuen Aufgaben. Das Handy überträgt aktuelle Aufgaben, wenn Benachrichtigungen eingehen, nach einer Aktion und höchstens alle 15 Minuten, solange eine Uhr gekoppelt ist.

## Besprechungsnotizen aufzeichnen

Tippe auf der Uhr oder in der Kachel **Sprechen** auf **Besprechung aufzeichnen**. Auf dem Display wirst du daran erinnert, den anderen Personen in der Besprechung mitzuteilen, dass die Aufzeichnung läuft. Die Aufzeichnung beginnt erst, wenn du auf **Aufzeichnung starten** tippst.

Während der Aufzeichnung zeigt die Uhr einen Live-Timer, die Schaltfläche **Stoppen** und eine laufende Aktivitätsanzeige auf dem Zifferblatt. Die Aufzeichnung kann bis zu 2 Stunden dauern.

Die Audioaufnahme wird in 30-Sekunden-Abschnitten an dein Handy übertragen. Deine Machine transkribiert sie wie bei der [Spracheingabe](voice-input.md), ordnet sie der Kalenderbesprechung zu, mit der sie sich überschneidet (nur wenn es genau eine gibt), und erstellt Besprechungsnotizen und Nachfassaufgaben. Gibt es keine einzelne Besprechung, mit der sich die Aufnahme überschneidet, werden die Notizen als deine eigenen gespeichert.

Sobald deine Machine den Empfang eines Abschnitts bestätigt, wird die Audioaufnahme sowohl von der Uhr als auch vom Handy gelöscht. Nichts wird an Dritte außerhalb des auf deiner Machine konfigurierten KI-Anbieters gesendet.

## Wenn dein Handy nicht in der Nähe ist

Wenn dein Handy nicht in der Nähe ist, zeigt die Uhr **Handy nicht verbunden** an. Für **Sprechen** in Echtzeit ist das Handy erforderlich. Die Funktion startet erst wieder, wenn die Verbindung hergestellt ist. Aktionen wie **Als erledigt markieren**, **Zurückstellen** und aufgezeichnete Besprechungsabschnitte bleiben privat auf der Uhr in der Warteschlange und werden automatisch gesendet, sobald dein Handy wieder verbunden ist. Wenn deine Machine nicht erreichbar ist, bleiben sie in der Warteschlange und werden erneut gesendet.

Eine noch nicht gesendete Aufzeichnung wird niemals automatisch gelöscht. Unter **Besprechung aufzeichnen** wird sie mit **Jetzt senden** und **Verwerfen** angezeigt.

Alle wartenden Einträge gehören zu der Machine, bei der dein Handy angemeldet war, als du sie erstellt hast. Wenn dein Handy inzwischen bei einer anderen Machine angemeldet ist, verwirft die Uhr die Einträge und zeigt eine entsprechende Meldung an, statt sie an diese Machine zu senden.
