---
title: Nachfassnachrichten
area: graph
summary: Lass automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Vor dem Senden wird nachgefragt, sofern du nichts anderes festlegst.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Wenn jemand auf einem Board nicht mehr antwortet, erstellt deine Machine einen Entwurf für die Nachfassnachricht, in deinem Stil und im selben Gespräch. Die Funktion ist ausgeschaltet, bis du sie einschaltest. Wenn ein Skill von dir zum Board passt, orientieren sich die Entwürfe daran, auch daran, was in der E-Mail zuerst kommt.

## Einschalten

Wähle auf einem Board **⋯** und dann **Nachfassen…** und aktiviere **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Board-Namen auf **Nachfassen aus** tippen oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen niemand geantwortet hat, **Bei ihnen nachfassen** auswählen.

Für ein einzelnes Projekt wählst du **Nachfassen…** im Menü **⋯** des Projekts auf dem Board oder auf seiner Seite. Unter **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die Einstellung eines Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wird nach 3 bis 7 Tagen ohne Antwort nachgefasst. Nach der kürzesten Wartezeit wird ein Entwurf erstellt. Spätestens nach der längsten Wartezeit wird er gesendet, auch wenn dein Nutzungslimit knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen wird nichts erstellt oder gesendet (gemäß **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**). Was dann fällig wird, wartet bis zum nächsten Arbeitsmorgen. Für Arbeit ist die Option eingeschaltet, für Persönliches ausgeschaltet.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die Mindestanzahl wird immer gesendet, der Rest als Entwurf erstellt. Wenn deine Machine findet, dass du besser aufhören solltest, steht im Entwurf der Grund („The Machine würde hier aufhören: Seit August sind 9 E-Mails unbeantwortet“) und die Nachricht ist nicht markiert. Du kannst sie senden, überspringen oder **Nachfassen hier beenden** auswählen. Die Höchstzahl wird nie überschritten.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt, also nicht die letzte Phase des Boards und nicht „Ins Stocken geraten oder abgelehnt“. Unter **Anpassen** kannst du Phasen ein- oder ausschalten und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Die verbundenen Kanäle, über die Nachrichten gesendet werden können. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. Mit **Kanal wechseln, wenn keine Antwort kommt** wird der nächste erlaubte Kanal ausprobiert.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben**: Ist eingeschaltet, wenn es diese Zeile auf dem Board gibt.

## Erst fragen oder automatisch senden

**Vor dem Senden fragen** ist die Standardeinstellung: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** bedeutet, dass du für dieses Board oder Projekt dauerhaft zustimmst, E-Mails an Personen zu senden, die bereits am Gespräch beteiligt sind. Bei allem Ungewöhnlichen oder Fehlgeschlagenen sowie bei Nachrichten an neue Personen wird trotzdem auf dich gewartet. Bei der Sorgfaltsstufe „Sorgfältig“ wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen weder Push- noch E-Mail-Benachrichtigungen aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Wenn in diesem Gespräch unter **Wartet auf andere** bereits eine Aufgabe auf die andere Person wartet, ist die Nachfassnachricht Teil dieser Aufgabe. Sie wird zur vorgesehenen Nachfasszeit wieder angezeigt, mit **Schreib eine kurze Erinnerung**, statt als zweite Aufgabe.

Unmittelbar vor dem Senden wird der Gesprächsverlauf erneut geprüft. Wenn seit dem Entwurf jemand geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: Neue Nachricht im Gespräch“. Die Aufgabe zeigt diese Nachricht, wer sie geschrieben hat und wann, sowie **Lesen** und **Für diese Nachricht neu machen**. Damit wird ein neuer Entwurf angefordert, der die Nachricht berücksichtigt.

## Nachfassnachrichten prüfen

Die Nachfassnachrichten eines Boards werden in einer einzigen Aufgabe zusammengefasst, nie in einer Aufgabe pro E-Mail. Während die Entwürfe erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Unter **Prüfen** werden die Nachrichten untereinander vollständig angezeigt, damit du sie alle mit einem Bildlauf lesen kannst. Bei der aktuellen Nachricht werden **Senden**, **Bearbeiten** und **Überspringen** angezeigt. Auf der Tastatur wechselst du mit j und k (oder den Pfeiltasten) zwischen den Nachrichten. Mit der Eingabetaste sendest du, mit e bearbeitest du, mit s überspringst du (erneut drücken, um rückgängig zu machen), mit x markierst du die Nachricht oder hebst die Markierung auf und mit c änderst du sie. Über **Alle markierten senden** werden die weiterhin markierten Nachrichten gesendet.

Während eine Nachricht gesendet wird, steht auf der Schaltfläche „Wird gesendet …“. Wenn du die Prüfung schließt, wird der Versand nicht gestoppt. Du siehst weiterhin „1 Nachfassnachricht wird gesendet“ oder den Grund, warum sie nicht gesendet wurde.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn sich keiner erstellen lässt, steht dort, was zuerst benötigt wird („Kein Entwurf. Zuerst benötigt: Empfänger“), und die Nachricht ist nicht markiert. Mit **Schreib es** kannst du den Entwurf trotzdem anfordern. Wenn für einen Entwurf mehrere Empfänger infrage kommen, steht dort „Empfänger auswählen: beim Senden“. Bei **Senden** wirst du dann aufgefordert, einen Empfänger auszuwählen.

Mit **Überspringen** hebst du die Markierung eines Entwurfs auf und verschiebst ihn ans Ende. Er wird als übersprungen markiert und erhält eine Schaltfläche **Rückgängig**. Sobald du die Prüfung schließt, bleibt er endgültig übersprungen. Mit **Zurückholen** kannst du ihn unter den Nachfassnachrichten des Projekts oder bei seiner Aufgabe unter „Erledigt“ wieder aufnehmen, sofern noch keine neuere Nachfassnachricht eingegangen ist. Die Nachfassnachricht eines einzelnen Projekts ist eine normale Aufgabe.

Mit **Änderungen anfragen…** werden alle markierten Entwürfe oder nur der aktuelle Entwurf nach deinen Vorgaben umgeschrieben. Es wird nichts gesendet und mit **Änderung rückgängig machen** kannst du den alten Text wiederherstellen. Solange das Eingabefeld geöffnet ist oder ein Entwurf überarbeitet wird, kann nichts gesendet werden. Ein geänderter Entwurf wird erneut angezeigt, bevor er gesendet werden kann.

Wenn mehrere Nachrichten nacheinander gesendet werden, auch mit „Ohne Nachfrage senden“, sendet jedes Postfach eine Nachricht alle 30 bis 45 Sekunden. Die Aufgabe zeigt den Fortschritt an: „3 von 8 werden gesendet …“. Mit **Senden stoppen** hältst du die übrigen Nachrichten an. Eine bereits unterwegs befindliche Nachricht wird noch gesendet. Die anderen erscheinen wieder als Entwürfe in der Prüfung und können später gesendet werden („Gestoppt. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die du vor deiner Machine gesendet hast

Auch E-Mails, die du über eine andere App gesendet hast, bevor deine Machine das Postfach gelesen hat, werden mitgezählt. Sie liest das Gespräch selbst (oder, wenn das nicht möglich ist, die früheren E-Mails, die in deiner letzten zitiert werden). Drei E-Mails ohne Antwort zählen also als drei, und „Keine Antwort seit“ wird ab der ersten gezählt. Wenn du die Höchstzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn eine Antwort kommt, das Projekt gewonnen, verloren oder archiviert oder in eine geschlossene Phase verschoben wird oder wenn du eine Nachricht zurückstellst oder überspringst. Vor dem Erstellen eines Entwurfs prüft deine Machine das Gespräch auf neue Nachrichten. So wird niemandem nachgefasst, der oder die bereits anderswo geantwortet hat.

Eine Nachfassnachricht wird auch beendet, wenn jemand im selben Gespräch erneut geschrieben hat. Nachfassnachrichten eines anderen Projekts zählen nicht. Wenn deine Machine aus einem anderen Grund findet, dass eine Nachricht nicht nötig ist, bleibt die Aufgabe offen und nennt den Grund. Du entscheidest.

Mit **Pausieren** unter **Nachfassen…** hältst du ein Board oder Projekt an, ohne das Nachfassen auszuschalten. Es werden keine Entwürfe erstellt oder Nachrichten gesendet, kein Durchgang endet und offene Aufgaben zum Nachfassen bleiben offen. Wähle einen Tag für die Wiederaufnahme oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie aufgehört hat, und fällige Nachrichten werden nacheinander bearbeitet. In der Zwischenzeit wird **Pausiert** angezeigt. Deine anderen Nachrichten werden weiterhin gesendet.

Nach der letzten Nachfassnachricht ohne Antwort wird beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“ angezeigt. Wenn die entsprechende Option eingeschaltet ist, wird es in „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“ und das Projekt bleibt in seiner Phase.

Wenn die E-Mail der Person unzustellbar war und eine weitere Adresse vorliegt, wird die Nachfassnachricht stattdessen dorthin gesendet („Unzustellbar, jetzt an <address>“). Wird eine Adresse für einen Entwurf vor dem Senden unzustellbar, wird der Entwurf zurückgehalten: „Nicht gesendet: <address> unzustellbar“. Er wird an die andere Adresse der Person verschoben und wartet dort darauf, dass du auf „Senden“ tippst.

Auch bei einem erneuten Senden kann angezeigt werden, welche Adresse verwendet werden soll. Wenn du innerhalb von sieben Tagen vom selben Postfach dieselbe Betreffzeile und denselben Text an genau eine andere Adresse gesendet hast und beide E-Mails zur Nachfassnachricht gehören, wird der Gesprächsverlauf des erneut gesendeten E-Mails verwendet. Wenn du bei einer Nachfassnachricht noch eine Adresse auswählen musstest, wird der Entwurf erneut vorbereitet, sobald die Adresse feststeht.

Wenn keine weitere Adresse vorliegt, werden Nachfassnachrichten zu LinkedIn oder WhatsApp verschoben, wenn das erlaubt ist und du dort mit der Person sprichst. Andernfalls werden sie mit „E-Mail unzustellbar“ beendet. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du die Nachfassnachrichten findest

Im Header des Boards steht „Nachfassen eingeschaltet, als Nächstes Do“. Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht angezeigt oder dass eine bereit ist. Auf der Projektseite siehst du alle gesendeten Nachrichten, auch die automatisch gesendeten.

Nachfassnachrichten warten, wenn deine Machine beschäftigt ist oder sich ihrem Nutzungslimit nähert, und werden später nachgeholt. Bei Included AI nutzen sie denselben monatlichen Entwurfsrahmen wie vorbereitete Aufgaben. Sie verbrauchen ihn also nie vollständig. Auf einem gemeinsam genutzten Board fasst nur die Machine des Inhabers oder der Inhaberin des Projekts nach.
