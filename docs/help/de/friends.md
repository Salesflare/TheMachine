---
title: Freunde und das Network
area: fleet
summary: Füge Freunde über ihren Nutzernamen hinzu, finde bekannte Personen mit einer Machine und kopple eine Machine auf deinem eigenen Computer.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Freunde

Füge jemanden unter „Fleet“ im Tab „Freunde“ über den exakten Nutzernamen hinzu. Freunde können fragen, wer jemanden kennt, erhalten Kontext zu Meetings und persönliche Empfehlungen und sehen, wann du beschäftigt bist (nur belegte Zeiten, nie womit). Tage, zu denen der Kalender keine Auskunft gibt, werden als unbekannt angezeigt, nie als frei. Du kannst Freunde jederzeit entfernen oder blockieren.

## Bekannte Personen finden

Unter „Fleet“ im Bereich „Network“:

- „Prüfen, welche meiner Kontakte eine Machine haben“ schlägt dir bekannte Personen vor.
- „Personen mit meiner E-Mail-Adresse dürfen mich finden“ macht es anderen möglich, dich zu finden.

Beide Optionen sind standardmäßig aktiviert und auf der Sicherheitsstufe „Vorsichtig“ deaktiviert. Du kannst sie jederzeit ausschalten. Deine Auswahl bleibt gespeichert. Andere können dich über deine Anmelde-E-Mail-Adresse (immer aktiviert) und deine verknüpften Adressen finden. Für jede Adresse gibt es unter **Auffindbar für** einen eigenen Schalter. Geteilte Adressen wie info@ bleiben deaktiviert, bis du sie einschaltest.

Wenn du die Funktion aktivierst, erscheinen bekannte Personen sofort als Aufgabe und später auch, wenn sie dem Network beitreten. Für jede Person gibt es im Menü ⋯ die Optionen **Freund** und **Familie** (**Verbinden** bei Kolleginnen und Kollegen), **Nicht jetzt** und **Nie vorschlagen**. Sobald ihr befreundet seid, wird die Person nicht mehr vorgeschlagen. Mit **Network verlassen** verlässt du das Network.

Personen, die gefunden werden, erscheinen in deiner Personenliste mit dem Hinweis **Hat eine Machine**. Die Suche prüft die Adressen in deinen Nachrichten sowie die Adressen, die du über **Bearbeiten** zu einer Person hinzugefügt hast. Wenn sich jemand mit einer anderen Adresse angemeldet hat, füge sie bei dieser Person hinzu. Auf der Seite einer gefundenen Person kannst du mit **Als Freund hinzufügen** dieselbe Anfrage wie mit „Verbinden“ senden (**Als Familie hinzufügen** findest du im Menü ⋯).

Bei Personen ohne Machine gibt es die Option **Zu The Machine einladen**. Damit öffnest du die E-Mail, die sie erhalten, unter **Diese E-Mail senden?**. Du kannst sie wie bei jeder Aufgabe bearbeiten. Die E-Mail wird erst mit **Jetzt senden** verschickt. Wenn du das Fenster schließt, bleibt die Einladung als Aufgabe offen. Wenn du kein Postfach zum Senden hast, kannst du **Kopieren** oder **Im Mailprogramm öffnen** auswählen.

Es werden auch Telefonnummern berücksichtigt: die Nummern in deinen WhatsApp-Chats mit Personen, denen du geschrieben hast oder die du getroffen hast, sowie die Nummern, die du über **Bearbeiten** hinzugefügt hast. Über deine verknüpfte WhatsApp-Nummer und die Nummern unter „Über dich“ kannst du gefunden werden. Für jede gibt es unter **Auffindbar für** einen eigenen Schalter. Eine Nummer findet jemanden nur, wenn die Person auch nach dir gesucht hat oder ihr befreundet seid. So kann niemand Nummern ausprobieren, um herauszufinden, wer eine Machine hat.

## Termine mit anderen Machines planen

Wenn dir jemand mit einer Machine schreibt: „Lass uns nächste Woche treffen“, fragt deine Machine deren Machine nach freien Zeiten und sucht einen Termin, der euch beiden passt und in deine Arbeitszeiten fällt. Ihr bekommt jeweils eine Aufgabe, zum Beispiel „Alex Beispiel treffen“, mit der Uhrzeit darunter. Tippe auf **Buchen**, **Andere Zeit** oder **Nicht nötig**. Die Einladung wird erst verschickt, wenn ihr beide auf „Buchen“ getippt habt.

Es werden nur freie oder belegte Zeiten übermittelt, Ende-zu-Ende-verschlüsselt, höchstens 14 Tage im Voraus und auf 15 Minuten gerundet. Private Termine gelten als belegt. Eine Machine kann nur fragen, wenn ihr euch beide gegenseitig E-Mails geschrieben habt. Lege unter **Was andere Machines meine Machine fragen dürfen** fest, ob **Frei/belegt für Termine** oder **Aus** aktiviert ist, und bestimme deine Termindauer, den Puffer und bevorzugte Zeiten. Jede Anfrage wird unter „Kalender“ in „Aktivität“ angezeigt.

Eine Zeit gilt nur dann als frei, wenn dein Kalender sie als frei angibt. Deine Machine schlägt keine Zeiten vor, wenn kein Kalender verbunden ist, der Kalender einen Tag lang nicht gelesen werden konnte oder der Termin mehr als 30 Tage in der Zukunft liegt. Ganztägige Termine gelten als belegt, wenn sie als „Beschäftigt“ markiert sind. Termine mit der Markierung „Frei“ gelten nie als belegt. Ein ganztägiger Termin, den eine Aufgabe erstellt, gilt als frei, außer du bist abwesend oder hast diese Tage bereits verplant. In diesem Fall wird er als „beschäftigt“ angezeigt, bevor du ihn hinzufügst.

Wenn die andere Person keine Machine hat oder nicht antwortet, enthält der E-Mail-Entwurf einen Link, über den sie eine deiner freien Zeiten auswählen kann. Ihre Auswahl erscheint als Aufgabe mit **Buchen**. Der Termin wird erst gebucht, wenn du darauf tippst.

Der Link zeigt nur freie Zeiten nach denselben Regeln und keine anderen Informationen über dich. Er läuft ab, sobald der Termin gebucht ist, spätestens aber nach 14 Tagen. In der E-Mail steht „Zeit auswählen“. Unten auf der Seite steht „Alex’ Machine hat diese Zeiten gefunden. Hol dir deine.“, mit deinem Vornamen. Deaktiviere das über **Fußzeile bei Buchungslinks**. Jeder Link und jede Auswahl wird unter „Aktivität“ angezeigt.

## Eine Machine auf deinem eigenen Computer

So trittst du mit einer selbst betriebenen Machine dem Network bei:

1. Öffne im Dashboard deiner Machine die **Einstellungen** und tippe auf **Dem Network beitreten**.
2. Melde dich auf der geöffneten Seite an (oder erstelle ein Konto) und bestätige. Deine Machine übernimmt die Änderung automatisch, ohne Neustart.

Wenn das Network eine bereits gekoppelte Machine nicht mehr erkennt, öffne „Fleet“ und tippe auf **Erneut koppeln**. Melde dich auf der geöffneten Seite an und bestätige.

Die Methode mit Code funktioniert weiterhin: Tippe auf **Selbst gehostete Machine koppeln** auf deiner Kontoseite unter app.themachine.computer. Führe dann `assistant fleet-pair` mit dem Code auf deinem Computer aus und starte neu. Der Code ist einmalig und 15 Minuten gültig.

Bis zu 5 Machines pro Konto. Du kannst jede davon dort trennen.
