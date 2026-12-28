---
title: Freunde und das Network
area: fleet
summary: Füge Freunde über ihren Nutzernamen hinzu, finde bekannte Personen mit einer Machine und kopple eine Machine auf deinem eigenen Computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Freunde

Füge jemanden mit dem exakten Nutzernamen im Tab **Fleet** unter Freunde hinzu. Freunde können fragen, wen du kennst, Kontext zu Terminen und persönliche Kontaktvermittlungen bekommen und sehen, wann du belegt bist (nur die belegten Zeiten, nie, womit). Tage, zu denen der Kalender keine Angaben macht, werden als unbekannt angezeigt, nie als frei. Du kannst Freunde jederzeit entfernen oder blockieren.

## Bekannte Personen finden

Unter **Fleet** und **Network**:

- „Prüfen, welche meiner Kontakte eine Machine haben“ schlägt Personen vor, die du kennst.
- „Mich von Personen finden lassen, die meine E-Mail-Adresse haben“ ermöglicht anderen, dich zu finden.

Beide Optionen sind standardmäßig aktiviert und auf der Sicherheitsstufe „Vorsichtig“ deaktiviert. Du kannst sie jederzeit ausschalten. Deine Auswahl bleibt gespeichert. Andere können dich über deine Anmelde-E-Mail-Adresse finden (immer aktiviert) und über deine verbundenen Adressen. Für jede Adresse gibt es einen eigenen Schalter unter **Auffindbar für**. Geteilte Adressen wie info@ bleiben deaktiviert, bis du sie einschaltest.

Bekannte Personen werden sofort als Aufgabe vorgeschlagen, sobald du die Funktion einschaltest, und später, wenn sie beitreten. Bei jeder Person kannst du im Menü ⋯ **Freund** und **Familie** auswählen (**Verbinden** bei Kollegen), außerdem **Nicht jetzt** und **Nie vorschlagen**. Sobald ihr befreundet seid, wird die Person nicht mehr vorgeschlagen. Mit **Network verlassen** verlässt du das Network.

Gefundene Personen werden in deiner Personenliste mit **Hat eine Machine** angezeigt. Es werden die Adressen in deinen Nachrichten und die Adressen geprüft, die du einer Person über **Bearbeiten** hinzugefügt hast. Wenn sich jemand mit einer anderen Adresse registriert hat, füge sie der Person hinzu. Auf der Seite einer gefundenen Person kannst du mit **Als Freund hinzufügen** dieselbe Anfrage wie mit „Verbinden“ senden (**Als Familie hinzufügen** findest du im Menü ⋯).

Bei Personen ohne Machine wird **Zu The Machine einladen** angezeigt. Damit öffnest du die E-Mail, die sie erhalten, unter **Diese E-Mail senden?**. Wie bei jeder Aufgabe kannst du sie dort bei Bedarf bearbeiten. Ohne **Jetzt senden** wird nichts verschickt. Schließt du das Fenster, bleibt die Einladung als Aufgabe offen. Wenn dein Postfach keine E-Mails senden kann, nutze **Kopieren** oder **Im Mailprogramm öffnen**.

Auch Telefonnummern werden berücksichtigt: die Nummern in deinen WhatsApp-Chats mit Personen, denen du geschrieben hast oder die du getroffen hast, sowie die Nummern, die du über **Bearbeiten** hinzugefügt hast. Über deine verknüpfte WhatsApp-Nummer und die Nummern unter „Über dich“ können andere dich finden. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Eine Nummer findet jemanden nur, wenn die Person auch nach dir gesucht hat oder ihr befreundet seid. So kann niemand Nummern ausprobieren, um herauszufinden, wer eine Machine hat.

## Termine mit anderen Machines planen

Wenn dir jemand mit einer Machine schreibt: „Lass uns nächste Woche treffen“, fragt deine Machine die andere nach freien Zeiten und sucht innerhalb deiner Arbeitszeiten einen Termin, der für euch beide passt. Ihr bekommt jeweils eine Aufgabe, zum Beispiel „Alex Example treffen“, mit der Uhrzeit darunter. Tippe auf **Buchen**, **Andere Zeit** oder **Nicht nötig**. Die Einladung wird erst verschickt, wenn ihr beide auf „Buchen“ getippt habt.

Es werden höchstens 14 Tage lang nur freie oder belegte Zeiten übertragen, Ende-zu-Ende verschlüsselt und auf 15 Minuten gerundet. Private Termine gelten als belegt. Eine Machine kann nur dann fragen, wenn ihr euch gegenseitig E-Mails geschrieben habt. Lege unter **Was andere Machines meine Machine fragen dürfen** fest, ob **Frei/belegt für Termine** oder **Aus** gilt, und bestimme außerdem deine Termindauer, den Puffer und bevorzugte Zeiten. Jede Anfrage erscheint in der Aktivität unter Kalender.

Eine Zeit gilt nur dann als frei, wenn dein Kalender sie als frei markiert. Deine Machine schlägt keine Zeiten vor, wenn kein Kalender verbunden ist, der Kalender einen Tag lang nicht ausgelesen werden konnte oder der Termin mehr als 30 Tage in der Zukunft liegt. Ganztägige Termine gelten als belegt, wenn sie als „Belegt“ markiert sind. Termine mit der Markierung „Frei“ gelten nie als belegt. Ein ganztägiger Termin, den eine Aufgabe hinzufügt, ist „Frei“, außer du bist abwesend oder hast dir diese Tage freigehalten. In dem Fall steht vor dem Hinzufügen „belegt“ dabei.

Wenn dort keine Machine ist oder keine Antwort kommt, enthält der E-Mail-Entwurf einen Link, über den die andere Person eine deiner freien Zeiten auswählen kann. Ihre Auswahl erscheint als Aufgabe mit **Buchen**. Gebucht ist der Termin erst, wenn du darauf tippst.

Eine Google-Anmeldung, die [nur deinen Kalender ausliest](google-calendar.md#what-it-can-do), kann keine Termine buchen. Dann fragt deine Machine die andere nicht, sondern fügt den Link in deinen E-Mail-Entwurf ein. Wenn du bei ihrer Auswahl auf **Buchen** tippst, erhältst du einen E-Mail-Entwurf mit der Uhrzeit, den du prüfen und senden kannst.

Der Link zeigt nach denselben Regeln nur freie Zeiten und keine weiteren Informationen über dich. Er läuft ab, sobald der Termin gebucht ist, spätestens aber nach 14 Tagen. In der E-Mail steht „Zeit auswählen“. Unten auf der Seite steht „Alex' Machine hat diese Zeiten gefunden. Hol dir deine.“ mit deinem Vornamen. Deaktiviere das mit **Fußzeile bei Buchungslinks**. Jeder Link und jede Auswahl erscheint in der Aktivität.

## Eine Machine auf deinem eigenen Computer

So trittst du dem Network mit einer Machine bei, die du selbst betreibst:

1. Öffne im Dashboard deiner Machine die **Einstellungen** und tippe auf **Dem Network beitreten**.
2. Melde dich auf der Seite, die sich öffnet, an (oder erstelle ein Konto) und bestätige. Deine Machine übernimmt die Änderung automatisch. Ein Neustart ist nicht nötig.

Wenn das Network eine bereits gekoppelte Machine nicht mehr erkennt, öffne **Fleet** und tippe auf **Erneut koppeln**. Melde dich auf der Seite, die sich öffnet, an und bestätige.

Die Methode mit dem Code funktioniert weiterhin: Tippe auf deiner Kontoseite unter app.themachine.computer auf **Selbst gehostete Machine koppeln**. Führe dann `assistant fleet-pair` mit dem Code auf deinem Computer aus und starte neu. Der Code kann einmal verwendet werden und ist 15 Minuten lang gültig.

Pro Konto sind bis zu 5 Machines möglich. Du kannst jede davon dort trennen.
