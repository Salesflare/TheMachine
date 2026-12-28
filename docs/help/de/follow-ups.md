---
title: Nachfassen
area: graph
summary: Lass automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Vor dem Senden fragt The Machine nach, sofern du nichts anderes festlegst.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Wenn jemand auf einem Board nicht mehr antwortet, verfasst deine Machine einen Entwurf für eine Nachfassnachricht in deinem Stil und im selben Gespräch. Die Funktion ist ausgeschaltet, bis du sie aktivierst. Wenn ein Skill zu dem Board passt, hält sich der Entwurf daran, auch bei der Reihenfolge der Inhalte in der E-Mail.

## Aktivieren

Tippe auf einem Board auf **⋯** und dann auf **Nachfassen…**. Aktiviere **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Boardnamen auf **Nachfassen aus** tippen oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen niemand geantwortet hat, auf **Bei ihnen nachfassen**.

Für ein einzelnes Projekt findest du **Nachfassen…** im Menü **⋯** auf dem Board oder auf der Projektseite. Unter **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die Einstellung des Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wird 3 bis 7 Tage auf eine Antwort gewartet. Nach Ablauf der kürzesten Wartezeit wird ein Entwurf erstellt. Spätestens nach der längsten Wartezeit wird er gesendet, auch wenn dein Nutzungslimit knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen (unter **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**), an Neujahr und an Feiertagen aus einem Feiertagskalender, dem du in Google Calendar folgst, werden keine Entwürfe erstellt oder gesendet. Was dann fällig wäre, wartet bis zu deinem nächsten Arbeitsmorgen. Für Arbeit aktiviert, für Privat deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Mindestens einmal wird immer nachgefasst, der Rest wird als Entwurf erstellt. Wenn The Machine meint, dass du besser aufhören solltest, steht der Grund im Entwurf ("The Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August"). Der Entwurf ist nicht ausgewählt: Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** auswählen. Das Maximum wird nie überschritten.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt. Die letzte Phase des Boards sowie „Ins Stocken geraten oder abgelehnt“ sind ausgeschlossen. Unter **Anpassen** kannst du Phasen aktivieren oder deaktivieren und für jede Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Es werden die verbundenen Kanäle angezeigt, über die Nachrichten gesendet werden können. Nachgefasst wird über denselben Kanal wie bei der letzten Nachricht. Mit **Kanal wechseln, wenn keine Antwort kommt** wird der nächste zulässige Kanal ausprobiert.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben** ist aktiviert, wenn das Board diese Phase hat.

## Vor dem Senden fragen oder automatisch senden

**Vor dem Senden fragen** ist die Standardeinstellung: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** bedeutet, dass du für dieses Board oder Projekt dauerhaft zustimmst, E-Mails an Personen zu senden, die bereits am Gespräch beteiligt sind. Bei allem Ungewöhnlichen oder Fehlerhaften sowie bei Nachrichten an neue Personen wartet The Machine trotzdem auf dich. Bei der Sicherheitsstufe „Vorsichtig“ wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Wenn in einem Gespräch bereits eine Aufgabe unter **Wartet auf andere** auf eine Antwort wartet, wird für diese Aufgabe nachgefasst. Sie wird zum Zeitpunkt des Nachfassens wieder angezeigt, mit **Schreib eine kurze Erinnerung**, statt dass eine zweite Aufgabe erstellt wird.

Unmittelbar vor dem Senden wird der Gesprächsverlauf erneut geprüft. Wenn seit dem Entwurf jemand geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: neue Nachricht im Gespräch“. Die Aufgabe zeigt die Nachricht, wer sie geschrieben hat und wann, sowie **Lesen** und **Für diese Nachricht neu machen**. Damit kannst du einen neuen Entwurf anfordern, der die neue Nachricht berücksichtigt.

## Entwürfe prüfen

Die Nachfassnachrichten eines Boards erscheinen gesammelt in einer Aufgabe, nicht als einzelne Aufgabe pro E-Mail. Während die Entwürfe erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach etwa „8 Nachfassnachrichten für Alpha testers bereit“.

Unter **Prüfen** werden die Entwürfe untereinander vollständig angezeigt, damit du sie alle mit einem Bildlauf lesen kannst. Beim aktuellen Entwurf erscheinen **Senden**, **Bearbeiten** und **Überspringen**. Mit j und k (oder den Pfeiltasten) wechselst du zwischen den Entwürfen. Enter sendet, e bearbeitet, s überspringt (erneut drücken, um den Schritt rückgängig zu machen), x wählt den Entwurf aus oder ab und c ändert ihn. Mit **Alle ausgewählten senden** sendest du alle noch ausgewählten Entwürfe.

Während eine Nachricht gesendet wird, steht auf der Schaltfläche „Wird gesendet …“. Wenn du die Prüfung schließt, wird der Versand nicht abgebrochen. Du siehst weiterhin „1 Nachfassnachricht wird gesendet“ oder den Grund, warum sie nicht gesendet wurde.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn sich kein Entwurf erstellen lässt, steht dort, was zuerst benötigt wird („Kein Entwurf. Zuerst benötigt: Empfänger“), und der Entwurf ist nicht ausgewählt. Mit **Schreib es** kannst du trotzdem einen Entwurf anfordern. Wenn mehrere Empfänger infrage kommen, steht dort „Empfänger: beim Senden auswählen“. Tippe auf **Senden**, um einen Empfänger auszuwählen.

Mit **Überspringen** wählst du einen Entwurf ab und verschiebst ihn ans Ende. Er wird als übersprungen markiert und erhält die Option **Rückgängig**. Sobald du die Prüfung schließt, wird er endgültig übersprungen. Du kannst einen übersprungenen Entwurf mit **Zurückholen** unter den Nachfassnachrichten des Projekts oder bei der Aufgabe unter Erledigt wieder aufnehmen, solange keine neuere Nachfassnachricht hinzugekommen ist. Die Nachfassnachricht für ein einzelnes Projekt ist eine normale Aufgabe.

Mit **Änderungen anfragen…** formulierst du alle ausgewählten Entwürfe oder nur den aktuellen nach deinen Vorgaben um. Es wird nichts gesendet. Mit **Änderung rückgängig machen** stellst du den alten Text wieder her. Solange das Eingabefeld geöffnet ist oder ein Entwurf umgeschrieben wird, kann nichts gesendet werden. Ein geänderter Entwurf wird noch einmal angezeigt, bevor er gesendet werden kann.

Wenn mehrere Nachrichten nacheinander gesendet werden, auch mit „Ohne Nachfrage senden“, versendet jedes Postfach alle 30 bis 45 Sekunden eine Nachricht. In der Aufgabe wird der Fortschritt angezeigt: „3 von 8 werden gesendet …“. Mit **Senden stoppen** hältst du den Rest an. Eine Nachricht, die bereits unterwegs ist, wird noch gesendet. Die übrigen Entwürfe erscheinen wieder in der Prüfung und können später gesendet werden („Gestoppt. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die du vor deiner Machine gesendet hast

Auch E-Mails, die du vor dem Lesen dieses Postfachs durch deine Machine in einer anderen App gesendet hast, werden mitgezählt. The Machine liest den Gesprächsverlauf selbst aus oder, wenn das nicht möglich ist, die früheren E-Mails, die in deiner letzten Nachricht zitiert werden. Drei unbeantwortete E-Mails zählen also als drei, und „Keine Antwort seit“ wird ab der ersten E-Mail berechnet. Wenn du das Maximum bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn die andere Person antwortet, das Projekt gewonnen, verloren oder archiviert wird oder in eine geschlossene Phase verschoben wird, sowie wenn du eine Nachricht zurückstellst oder überspringst. Vor dem Erstellen eines Entwurfs prüft deine Machine den Gesprächsverlauf auf neuere Nachrichten, damit niemand belästigt wird, der schon an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch geschlossen, wenn jemand im selben Gespräch erneut geschrieben hat. Nachfassnachrichten zu einem anderen Projekt werden nicht berücksichtigt. Wenn deine Machine aus einem anderen Grund meint, dass eine Nachfassnachricht nicht nötig ist, bleibt die Aufgabe offen und der Grund wird angezeigt. Du entscheidest, was du damit machst.

Mit **Pausieren** unter **Nachfassen…** kannst du ein Board oder Projekt pausieren, ohne das Nachfassen auszuschalten. Es werden keine Entwürfe erstellt oder gesendet, keine Runde endet und offene Aufgaben zum Nachfassen bleiben offen. Wähle einen Tag aus, an dem das Nachfassen fortgesetzt werden soll, oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie unterbrochen wurde, und überfällige Nachrichten werden nacheinander gesendet. In der Zwischenzeit wird **Pausiert** angezeigt. Deine anderen Nachrichten werden weiterhin gesendet.

Wenn nach der letzten Nachfassnachricht keine Antwort kommt, wird beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“ angezeigt. Wenn die Option aktiviert ist, wird das Projekt nach „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“ und das Projekt bleibt in seiner Phase.

Wenn die E-Mail-Adresse der Person unzustellbar ist und eine weitere Adresse vorliegt, wird die Nachfassnachricht stattdessen dorthin gesendet („Unzustellbar, jetzt an <address>“). Wird die Adresse eines Entwurfs vor dem Versand unzustellbar, wird der Entwurf zurückgehalten: „Nicht gesendet: <address> unzustellbar“. Er wird der anderen Adresse der Person zugeordnet und wartet auf dein Senden.

Beim erneuten Senden kann auch angezeigt werden, welche Adresse verwendet werden soll. Wenn du innerhalb von sieben Tagen vom selben Postfach dieselbe Betreffzeile und denselben Text an genau eine andere Adresse gesendet hast und beide E-Mails zur Nachfassnachricht gehören, wird der Gesprächsverlauf der erneut gesendeten E-Mail verwendet. Wenn eine Nachfassnachricht darauf wartet, dass du eine Adresse auswählst, wird der Entwurf erneut vorbereitet, sobald die Adresse feststeht.

Wenn keine weitere Adresse vorliegt, wird über LinkedIn oder WhatsApp nachgefasst, sofern das erlaubt ist und ihr dort miteinander schreibt. Andernfalls endet das Nachfassen mit „E-Mail unzustellbar“. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du die Nachfassnachrichten findest

Im Board-Header steht „Nachfassen aktiviert, als Nächstes Do.“ Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht oder angezeigt, dass sie bereit ist. Auf der Projektseite findest du eine Liste der gesendeten Nachrichten, auch der automatisch versendeten.

Wenn deine Machine ausgelastet ist oder dein Nutzungslimit fast erreicht ist, warten Nachfassnachrichten und werden später nachgeholt. Bei Included AI teilen sie sich den monatlichen Umfang für Entwürfe mit Aufgaben, die im Voraus vorbereitet wurden. Sie verbrauchen diesen Umfang also nie vollständig. Auf einem gemeinsam genutzten Board fasst nur die Machine des Inhabers des Projekts nach.
