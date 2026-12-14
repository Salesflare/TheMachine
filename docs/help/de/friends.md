---
title: Freunde und das Network
area: fleet
summary: Füge Freunde über ihren genauen Benutzernamen hinzu, finde Bekannte mit einer Machine und kopple eine Machine auf deinem eigenen Computer.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Freunde

Füge jemanden über den genauen Benutzernamen im Tab **Fleet** unter „Freunde“ hinzu. Freunde können fragen, wer jemanden kennt, erhalten Kontext zu Meetings und persönliche Empfehlungen und sehen, wann du beschäftigt bist. Sie sehen nur die Zeiten, nicht den Grund. Tage, für die der Kalender keine Auskunft gibt, werden als unbekannt angezeigt, niemals als frei. Du kannst Freunde jederzeit entfernen oder blockieren.

## Bekannte finden

In **Fleet**, unter **Network**:

- „Prüfen, welche meiner Kontakte eine Machine haben“ schlägt dir Bekannte vor.
- „Mich für Personen mit meiner E-Mail-Adresse auffindbar machen“ ermöglicht es ihnen, dich zu finden.

Beide Optionen sind standardmäßig aktiviert und auf der Sicherheitsstufe Careful deaktiviert. Du kannst jede Option jederzeit ausschalten. Deine Auswahl bleibt gespeichert. Andere können dich über deine Anmelde-E-Mail-Adresse finden (immer aktiviert) und über deine verbundenen Adressen. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Geteilte Adressen wie info@ bleiben deaktiviert, bis du sie einschaltest.

Wenn du die Option einschaltest, erscheinen Bekannte sofort als Aufgabe und später, sobald sie beitreten. Für jede Person gibt es im Menü ⋯ die Optionen **Freund** und **Familie** (**Verbinden** für Kolleginnen und Kollegen), **Nicht jetzt** und **Nie vorschlagen**. Sobald ihr befreundet seid, wird die Person nicht mehr vorgeschlagen. Mit **Network verlassen** verlässt du das Network.

Personen, die gefunden wurden, sind in deiner Personenliste mit **Hat eine Machine** gekennzeichnet. Die Suche prüft die Adressen in deinen Nachrichten und die Adressen, die du über **Bearbeiten** zu einer Person hinzugefügt hast. Wenn sich jemand mit einer anderen Adresse angemeldet hat, füge sie der Person hinzu. Auf der Seite einer gefundenen Person sendet **Als Freund hinzufügen** dieselbe Anfrage wie „Verbinden“. **Als Familie hinzufügen** findest du im Menü ⋯.

Bei Personen ohne Machine gibt es die Option **Zu The Machine einladen**. Sie öffnet die E-Mail, die sie erhalten, unter **Diese E-Mail senden?**. Es ist dieselbe E-Mail wie bei jeder Aufgabe und du kannst sie nach Wunsch ändern. Vor dem Tippen auf **Jetzt senden** wird nichts verschickt. Wenn du das Fenster schließt, bleibt die Einladung als Aufgabe erhalten. Wenn dein Postfach keine E-Mails versenden kann, kannst du **Kopieren** oder **Im Mailprogramm öffnen** wählen.

Es zählen auch Telefonnummern: die Nummern in deinen WhatsApp-Chats mit Personen, denen du geschrieben hast oder die du getroffen hast, und die Nummern, die du über **Bearbeiten** hinzugefügt hast. Über deine verknüpfte WhatsApp-Nummer und die Nummern unter „Über dich“ bist du auffindbar. Für jede gibt es einen eigenen Schalter unter **Auffindbar für**. Eine Nummer findet jemanden nur, wenn die Person auch nach dir gesucht hat oder ihr befreundet seid. So kann niemand Nummern ausprobieren, um herauszufinden, wer eine Machine hat.

## Termine mit anderen Machines planen

Wenn dir jemand mit einer Machine schreibt: „Lass uns nächste Woche treffen“, fragt deine Machine deren Machine nach freien Zeiten und findet einen Termin, der euch beiden innerhalb eurer Arbeitszeiten passt. Ihr bekommt jeweils eine Aufgabe, zum Beispiel „Alex Beispiel treffen“, mit der Uhrzeit darunter. Tippe auf **Buchen**, **Andere Zeit** oder **Nicht nötig**. Die Einladung wird erst verschickt, wenn ihr beide auf „Buchen“ getippt habt.

Es werden nur freie oder belegte Zeiten übertragen, Ende-zu-Ende-verschlüsselt, für höchstens 14 Tage und auf 15 Minuten gerundet. Private Termine zählen als belegt. Eine Machine kann nur fragen, wenn ihr euch gegenseitig E-Mails geschrieben habt. Lege die Einstellung unter **Was andere Machines meine Machine fragen dürfen** fest: **Frei/belegt für Termine** oder **Aus**, zusammen mit der Dauer des Meetings, dem Puffer und deinen bevorzugten Zeiten. Jede Anfrage erscheint unter „Kalender“ in der Aktivität.

Eine Zeit gilt nur dann als frei, wenn dein Kalender das angibt. Deine Machine schlägt keine Zeiten vor, wenn kein Kalender verbunden ist, der Kalender einen Tag lang nicht gelesen werden konnte oder der Termin mehr als 30 Tage in der Zukunft liegt. Ganztägige Termine zählen als belegt, wenn sie als „Belegt“ markiert sind. Als „Frei“ markierte Termine zählen nie als belegt. Ein ganztägiger Termin, den eine Aufgabe hinzufügt, ist „Frei“, es sei denn, du bist an diesen Tagen abwesend oder anderweitig beschäftigt. In diesem Fall steht dort vor dem Hinzufügen „belegt“.

Wenn die andere Person keine Machine hat oder nicht antwortet, enthält der E-Mail-Entwurf einen Link, über den sie eine deiner freien Zeiten auswählen kann. Ihre Auswahl erscheint als Aufgabe mit **Buchen**. Der Termin wird erst gebucht, wenn du darauf tippst.

Der Link zeigt nach denselben Regeln nur freie Zeiten und nichts anderes über dich. Er läuft ab, sobald das Meeting gebucht ist, oder nach 14 Tagen. In der E-Mail steht „Zeit auswählen“. Unten auf der Seite steht „Alex’ Machine hat diese Zeiten gefunden. Hol dir deine.“ und dein Vorname. Deaktiviere das mit **Fußzeile bei Buchungslinks**. Jeder Link und jede Auswahl erscheinen in der Aktivität.

## Eine Machine auf deinem eigenen Computer

So trittst du dem Network mit einer selbst gehosteten Machine bei:

1. Öffne im Dashboard deiner Machine die **Einstellungen** und tippe auf **Dem Network beitreten**.
2. Melde dich auf der Seite, die sich öffnet, an (oder erstelle ein Konto) und bestätige. Deine Machine übernimmt die Änderung automatisch, ohne Neustart.

Wenn das Network eine bereits gekoppelte Machine nicht mehr erkennt, öffne **Fleet** und tippe auf **Erneut koppeln**. Melde dich auf der Seite, die sich öffnet, an und bestätige.

Die Methode mit dem Code funktioniert weiterhin: Tippe auf der Kontoseite unter app.themachine.computer auf **Eine selbst gehostete Machine koppeln** und führe dann `assistant fleet-pair` mit dem Code auf deinem Computer aus. Starte anschließend neu. Der Code ist einmalig und 15 Minuten lang gültig.

Bis zu 5 Machines pro Konto. Du kannst jede dort trennen.
