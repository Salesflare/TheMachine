---
title: Freunde und das Network
area: fleet
summary: Füge Freunde über ihren Benutzernamen hinzu, finde Leute, die du kennst und die eine Machine haben, und kopple eine Machine auf deinem eigenen Computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 8690138bf0dcdb78
---
## Freunde

Füge jemanden mit dem exakten Benutzernamen im Tab **Fleet** unter „Freunde“ hinzu. Freunde können fragen, wen du kennst, erhalten Kontext zu Meetings und können sich über gemeinsame Kontakte vorstellen lassen. Außerdem sehen sie, wann du beschäftigt bist, aber nur die belegten Zeiten, nie womit. Tage, für die ein Kalender keine Auskunft gibt, gelten als unbekannt, nie als frei. Du kannst Freunde jederzeit entfernen oder blockieren.

## Leute finden, die du kennst

Unter **Fleet** im Bereich **Network**:

- Mit „Prüfen, welche meiner Kontakte eine Machine haben“ schlägt dir The Machine Leute vor, die du kennst.
- Mit „Leute können mich über meine E-Mail-Adresse finden“ können andere dich finden.

Beides ist standardmäßig aktiviert und auf der Sicherheitsstufe „Vorsichtig“ deaktiviert. Du kannst jede Einstellung jederzeit ausschalten. Deine Auswahl bleibt gespeichert. Andere können dich über deine Anmelde-E-Mail-Adresse finden, die immer aktiviert ist, und über deine verknüpften Adressen. Für jede Adresse gibt es einen eigenen Schalter unter **Auffindbar für**. Gemeinsame Adressen wie info@ bleiben deaktiviert, bis du sie einschaltest.

Wenn du die Funktion einschaltest, werden Leute, die du kennst, sofort als Aufgabe vorgeschlagen. Später kommen weitere Vorschläge hinzu, sobald sie beitreten. Für jede Person gibt es im Menü ⋯ die Optionen **Freund** und **Familie** (**Verbinden** bei Kolleginnen und Kollegen), **Nicht jetzt** und **Nie vorschlagen**. Sobald ihr befreundet seid, wird die Person nicht mehr vorgeschlagen. Mit **Network verlassen** kannst du das Network verlassen.

Leute, die The Machine findet, erscheinen in deiner Personenliste mit dem Hinweis **Hat eine Machine**. The Machine prüft die Adressen in deinen Nachrichten und die Adressen, die du über **Bearbeiten** zu einer Person hinzugefügt hast. Wenn sich jemand mit einer anderen Adresse registriert hat, füge sie zur Person hinzu. Auf der Seite einer gefundenen Person sendet **Als Freund hinzufügen** dieselbe Anfrage wie „Verbinden“. **Als Familie hinzufügen** findest du im Menü ⋯.

Bei Personen ohne Machine erscheint **Zu The Machine einladen**. Damit öffnest du die E-Mail, die sie erhalten, unter **Diese E-Mail senden?**. Es ist dieselbe E-Mail wie bei jeder anderen Aufgabe und du kannst sie nach Wunsch ändern. Bevor du auf **Jetzt senden** tippst, wird nichts verschickt. Wenn du das Fenster schließt, bleibt die Einladung als Aufgabe erhalten. Wenn kein Postfach zum Senden verfügbar ist, kannst du **Kopieren** oder **Im Mailprogramm öffnen** wählen.

Telefonnummern zählen ebenfalls dazu: die Nummern in deinen WhatsApp-Chats mit Leuten, denen du geschrieben oder die du getroffen hast, sowie die Nummern, die du über **Bearbeiten** hinzugefügt hast. Über deine verknüpfte WhatsApp-Nummer und die Nummern unter „Über dich“ können andere dich finden. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Eine Nummer findet jemanden nur, wenn die Person auch nach dir gesucht hat oder ihr befreundet seid. So kann niemand Nummern durchprobieren, um herauszufinden, wer eine Machine hat.

## Termine mit anderen Machines planen

Wenn dir jemand mit einer Machine schreibt: „Lass uns nächste Woche treffen“, fragt deine Machine die andere nach freien Zeiten und sucht eine passende Zeit für euch beide innerhalb deiner Arbeitszeiten. Ihr bekommt jeweils eine Aufgabe, zum Beispiel „Alex Beispiel treffen“, mit der Uhrzeit darunter. Tippe auf **Buchen**, **Andere Zeit** oder **Nicht nötig**. Die Einladung wird erst verschickt, wenn ihr beide auf „Buchen“ getippt habt.

Es werden nur freie oder belegte Zeiten übertragen, Ende-zu-Ende verschlüsselt, für höchstens 14 Tage und auf 15 Minuten gerundet. Private Termine gelten als belegt. Eine Machine kann nur fragen, wenn ihr euch gegenseitig E-Mails geschrieben habt. Lege die Einstellung unter **Was andere Machines meine Machine fragen dürfen** fest: **Frei/belegt für Termine** oder **Aus**, dazu deine Meetingdauer, den Zeitpuffer und deine bevorzugten Zeiten. Jede Anfrage erscheint unter „Aktivität“ im Bereich „Kalender“.

Eine Zeit gilt nur dann als frei, wenn dein Kalender sie als frei angibt. Ohne verknüpften Kalender, wenn der Kalender einen Tag lang nicht gelesen werden konnte oder für mehr als 30 Tage im Voraus bietet deine Machine keine Zeiten an. Ganztägige Termine zählen als belegt, wenn sie als „Belegt“ markiert sind. Als „Frei“ markierte Termine zählen nie als belegt. Ein ganztägiger Termin, den eine Aufgabe hinzufügt, gilt als frei, es sei denn, du bist abwesend oder hast dir diese Tage freigehalten. In diesem Fall wird vor dem Hinzufügen „belegt“ angezeigt.

Wenn die andere Person keine Machine hat oder nicht antwortet, enthält der E-Mail-Entwurf einen Link, über den sie eine deiner freien Zeiten auswählen kann. Ihre Auswahl wird zu einer Aufgabe mit der Option **Buchen**. Gebucht wird erst, wenn du darauf tippst.

Der Link zeigt nach denselben Regeln nur freie Zeiten und nichts anderes über dich. Er läuft ab, sobald der Termin gebucht ist, oder nach 14 Tagen. In der E-Mail wird er als „Zeit auswählen“ angezeigt. Unten auf der Seite steht: „Alex' Machine hat diese Zeiten gefunden. Hol dir deine.“ Dabei wird dein Vorname verwendet. Deaktiviere das mit **Fußzeile bei Buchungslinks**. Jeder Link und jede Auswahl erscheinen unter „Aktivität“.

## Eine Machine auf deinem eigenen Computer

So trittst du dem Network mit einer Machine bei, die du selbst betreibst:

1. Öffne im Dashboard deiner Machine die **Einstellungen** und tippe auf **Dem Network beitreten**.
2. Melde dich auf der Seite, die sich öffnet, an oder erstelle ein Konto und bestätige. Deine Machine übernimmt die Änderung automatisch, ohne Neustart.

Wenn das Network eine bereits gekoppelte Machine nicht mehr erkennt, öffne **Fleet** und tippe auf **Erneut koppeln**. Melde dich auf der Seite, die sich öffnet, an und bestätige.

Du kannst auch weiterhin den Code verwenden: Tippe auf der Kontoseite unter app.themachine.computer auf **Selbst gehostete Machine koppeln**. Führe dann `assistant fleet-pair` mit dem Code auf deinem Computer aus und starte die Machine neu. Der Code ist 15 Minuten lang gültig und kann nur einmal verwendet werden.

Pro Konto sind bis zu 5 Machines möglich. Jede davon kannst du dort trennen.
