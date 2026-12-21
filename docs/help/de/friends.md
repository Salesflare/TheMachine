---
title: Freunde und das Network
area: fleet
summary: Füge Freunde über ihren Benutzernamen hinzu, finde Bekannte mit einer Machine und kopple eine Machine auf deinem eigenen Computer.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Freunde

Füge jemanden mit dem exakten Benutzernamen im Tab **Fleet** unter **Freunde** hinzu. Freunde können fragen, wer jemanden kennt, Kontext zu Meetings und persönliche Vorstellungen bekommen und sehen, wann du beschäftigt bist. Sie sehen nur, wann du beschäftigt bist, nie womit. Tage, zu denen dein Kalender keine Auskunft gibt, werden als unbekannt angezeigt, nicht als frei. Du kannst Freunde jederzeit entfernen oder blockieren.

## Bekannte finden

Unter **Fleet** und **Network**:

- **„Prüfen, welche meiner Kontakte eine Machine haben“** schlägt dir Bekannte vor.
- **„Personen mit meiner E-Mail-Adresse dürfen mich finden“** ermöglicht es ihnen, dich zu finden.

Beide Optionen sind standardmäßig aktiviert und auf der Sicherheitsstufe „Vorsichtig“ deaktiviert. Du kannst jede davon jederzeit ausschalten. Deine Auswahl bleibt gespeichert. Andere können dich über deine Anmelde-E-Mail-Adresse finden, die immer aktiviert ist, und über deine verbundenen Adressen. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Geteilte Adressen wie info@ bleiben deaktiviert, bis du sie einschaltest.

Wenn du die Option aktivierst, werden Bekannte sofort als Aufgaben angezeigt und später, sobald sie beitreten. Für jede Person gibt es im Menü ⋯ die Optionen **Freund** und **Familie** (**Verbinden** für Kollegen), **Nicht jetzt** und **Nie vorschlagen**. Sobald ihr befreundet seid, wird die Person nicht mehr vorgeschlagen. Mit **Network verlassen** kannst du das Network verlassen.

Gefundene Personen werden in deiner Personenliste mit **Hat eine Machine** markiert. Die Suche prüft die Adressen in deinen Nachrichten und die Adressen, die du über **Bearbeiten** zu einer Person hinzugefügt hast. Wenn sich jemand mit einer anderen Adresse angemeldet hat, füge sie der Person hinzu. Auf der Seite einer gefundenen Person kannst du mit **Als Freund hinzufügen** dieselbe Anfrage wie mit „Verbinden“ senden. **Als Familie hinzufügen** findest du im Menü ⋯.

Bei Personen ohne Machine wird **Zu The Machine einladen** angezeigt. Damit öffnest du die E-Mail, die sie erhalten, unter **Diese E-Mail senden?**. Sie ist dieselbe wie für alle Aufgaben und lässt sich bei Bedarf bearbeiten. Erst wenn du **Jetzt senden** auswählst, wird die E-Mail versendet. Wenn du das Fenster schließt, bleibt die Einladung als Aufgabe erhalten. Wenn kein Postfach zum Senden verfügbar ist, kannst du **Kopieren** oder **Im Mailprogramm öffnen** auswählen.

Es zählen auch Telefonnummern: die Nummern in deinen WhatsApp-Chats mit Personen, denen du geschrieben hast oder die du getroffen hast, sowie die Nummern, die du über **Bearbeiten** hinzugefügt hast. Über deine verknüpfte WhatsApp-Nummer und die Nummern unter „Über dich“ können andere dich finden. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Eine Nummer findet jemanden nur, wenn die Person ebenfalls nach dir gesucht hat oder ihr befreundet seid. So kann niemand Nummern ausprobieren, um herauszufinden, wer eine Machine hat.

## Termine mit anderen Machines planen

Wenn dir jemand mit einer Machine schreibt: „Lass uns nächste Woche treffen“, fragt deine Machine deren Machine nach freien Zeiten und sucht eine, die euch beiden passt und innerhalb deiner Arbeitszeiten liegt. Jede von euch erhält eine Aufgabe, zum Beispiel „Alex Beispiel treffen“, mit der Uhrzeit darunter. Tippe auf **Buchen**, **Andere Zeit** oder **Nicht nötig**. Die Einladung wird erst versendet, wenn ihr beide auf „Buchen“ getippt habt.

Nur frei oder belegt wird Ende-zu-Ende-verschlüsselt übertragen, für höchstens 14 Tage und auf 15 Minuten gerundet. Private Termine zählen als belegt. Eine Machine kann nur fragen, wenn ihr euch gegenseitig E-Mails geschickt habt. Lege unter **Was andere Machines meine Machine fragen dürfen** fest, ob **Frei/belegt für Termine** oder **Aus** gilt. Dort kannst du auch die Dauer deiner Meetings, den Puffer und bevorzugte Zeiten festlegen. Jede Anfrage wird unter „Aktivität“ im Kalender angezeigt.

Eine Zeit gilt nur dann als frei, wenn dein Kalender das angibt. Deine Machine schlägt keine Zeiten vor, wenn kein Kalender verbunden ist, der Kalender einen Tag lang nicht gelesen werden konnte oder der Termin mehr als 30 Tage in der Zukunft liegt. Ganztägige Termine zählen als belegt, wenn sie als „Belegt“ markiert sind. Als „Frei“ markierte Termine zählen nie als belegt. Ein ganztägiger Termin, den eine Aufgabe hinzufügt, gilt als frei, außer du bist abwesend oder hast diese Tage anderweitig belegt. Dann wird er dir vor dem Hinzufügen als „belegt“ angezeigt.

Wenn die andere Person keine Machine hat oder nicht antwortet, enthält der E-Mail-Entwurf einen Link, über den sie eine deiner freien Zeiten auswählen kann. Ihre Auswahl wird als Aufgabe mit **Buchen** angezeigt. Gebucht ist nichts, bevor du darauf tippst.

Der Link zeigt nach denselben Regeln nur freie Zeiten und sonst nichts über dich. Er läuft ab, sobald das Meeting gebucht wurde, spätestens aber nach 14 Tagen. In der E-Mail wird er als „Zeit auswählen“ angezeigt. Unten auf der Seite steht „Die Machine von Alex hat diese Zeiten gefunden. Hol dir deine.“, mit deinem Vornamen. Deaktiviere das über **Fußzeile bei Buchungslinks**. Jeder Link und jede Auswahl wird unter „Aktivität“ angezeigt.

## Eine Machine auf deinem eigenen Computer

So trittst du mit einer selbst betriebenen Machine dem Network bei:

1. Öffne im Dashboard deiner Machine die **Einstellungen** und klicke auf **Dem Network beitreten**.
2. Melde dich auf der geöffneten Seite an oder erstelle ein Konto und bestätige. Deine Machine übernimmt die Verbindung automatisch, ein Neustart ist nicht nötig.

Wenn das Network eine bereits gekoppelte Machine nicht mehr erkennt, öffne **Fleet** und klicke auf **Erneut koppeln**. Melde dich auf der geöffneten Seite an und bestätige.

Du kannst auch weiterhin den Code verwenden: Klicke auf der Kontoseite unter app.themachine.computer auf **Eine selbst gehostete Machine koppeln**, führe dann `assistant fleet-pair` mit dem Code auf deinem Computer aus und starte neu. Der Code kann einmal innerhalb von 15 Minuten verwendet werden.

Pro Konto sind bis zu 5 Machines möglich. Du kannst jede davon dort trennen.
