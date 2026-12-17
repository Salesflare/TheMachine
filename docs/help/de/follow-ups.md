---
title: Nachfassnachrichten
area: graph
summary: Lass automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Vor dem Senden wird nachgefragt, sofern du nichts anderes festlegst.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Wenn jemand in einem Board nicht mehr antwortet, erstellt deine Machine einen Entwurf für die Nachfassnachricht, in deinem Ton und im selben Gespräch. Die Funktion ist ausgeschaltet, bis du sie aktivierst. Wenn ein Skill zu dem Board passt, richten sich die Entwürfe danach, auch bei der Reihenfolge der Inhalte in der E-Mail.

## Aktivieren

Wähle auf einem Board **⋯** und dann **Nachfassen…**. Aktiviere **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte in diesem Board. Du kannst auch unter dem Namen des Boards auf **Nachfassen aus** oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen nicht geantwortet wurde, auf **Bei ihnen nachfassen** tippen.

Für ein einzelnes Projekt wählst du auf dem Board oder auf der Projektseite unter **⋯** die Option **Nachfassen…**. Unter **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die eigene Einstellung eines Projekts hat Vorrang vor der Einstellung des Boards.

## Einstellungen

- Standardmäßig wird 3 bis 7 Tage auf eine Antwort gewartet. Nach der kürzesten Wartezeit wird ein Entwurf erstellt und spätestens nach der längsten Wartezeit gesendet, auch wenn dein Nutzungsvolumen knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen werden keine Entwürfe erstellt oder gesendet. Die Arbeitstage richten sich nach **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**. Was an einem freien Tag fällig wird, wartet bis zum nächsten Arbeitsmorgen. Bei Arbeit ist die Option aktiviert, bei Privat deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die Mindestanzahl wird immer gesendet, der Rest als Entwurf erstellt. Wenn deine Machine meint, dass du besser aufhören solltest, steht im Entwurf der Grund („The Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August“), und er ist nicht angehakt. Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** wählen. Die Höchstanzahl wird nie überschritten.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt. Die letzte Phase des Boards und „Ins Stocken geraten oder abgelehnt“ sind also ausgeschlossen. Unter **Anpassen** kannst du Phasen aktivieren oder deaktivieren und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Hier werden die verbundenen Kanäle angezeigt, über die Nachrichten gesendet werden können. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. Mit **Kanal wechseln, wenn keine Antwort kommt** wird der nächste erlaubte Kanal ausprobiert.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben**: Diese Option ist aktiviert, wenn das Board diese Phase enthält.

## Erst fragen oder automatisch senden

Standardmäßig ist **Vor dem Senden fragen** aktiviert: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** gilt als dauerhafte Zustimmung für das Board oder Projekt und für E-Mails an Personen, die bereits Teil des Gesprächs sind. Bei allem Ungewöhnlichen oder wenn etwas fehlschlägt, sowie bei Nachrichten an neue Personen, wird trotzdem auf deine Freigabe gewartet. Die Einstellung „Vorsichtig“ fragt immer nach. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Wenn in einem Gespräch unter **Wartet auf andere** bereits eine Aufgabe auf eine Antwort wartet, wird die Nachfassnachricht zu dieser Aufgabe. Sie erscheint zur vorgesehenen Nachfasszeit wieder, mit **Schreib eine kurze Erinnerung**, statt eine zweite Aufgabe zu erstellen.

Unmittelbar vor dem Senden wird der Gesprächsverlauf noch einmal geprüft. Wenn jemand seit dem Entwurf geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: neue Nachricht im Gespräch“. Die Aufgabe zeigt die Nachricht, wer sie geschrieben hat und wann, sowie **Lesen** und **Für diese Nachricht neu machen**. Damit wird ein neuer Entwurf angefordert, der die Nachricht berücksichtigt.

## Nachfassnachrichten prüfen

Die Nachfassnachrichten eines Boards werden in einer einzigen Aufgabe zusammengefasst, nicht in einer Aufgabe pro E-Mail. Während die Entwürfe erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Unter **Prüfen** werden die Nachrichten untereinander in voller Länge angezeigt, damit du sie alle mit einem Bildlauf lesen kannst. Bei der gerade angezeigten Nachricht erscheinen **Senden**, **Bearbeiten** und **Überspringen**. Mit j und k (oder den Pfeiltasten) wechselst du zwischen den Nachrichten. Mit der Eingabetaste sendest du, mit e bearbeitest du, mit s überspringst du (erneut drücken, um es rückgängig zu machen), mit x hakst du eine Nachricht an oder ab und mit c änderst du sie. Mit **Alle markierten senden** werden die weiterhin angehakten Nachrichten gesendet.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn sich eine Nachricht noch nicht schreiben lässt, steht dort, was zuerst gebraucht wird („Kein Entwurf. Zuerst benötigt: Empfänger“), und sie ist nicht angehakt. Mit **Schreib es** kannst du den Entwurf trotzdem anfordern. Wenn es mehrere mögliche Empfänger gibt, steht dort „Empfänger auswählen: bei Senden auswählen“, und unter **Senden** wirst du aufgefordert, einen auszuwählen.

Mit **Überspringen** wird ein Entwurf abgehakt und ans Ende verschoben. Dort ist er als übersprungen markiert und mit **Rückgängig** versehen. Endgültig übersprungen ist er, sobald du die Prüfung schließt. Mit **Zurückholen** kannst du einen übersprungenen Entwurf unter den Nachfassnachrichten des Projekts oder in der Aufgabe unter Erledigt wiederherstellen, solange keine neuere Nachfassnachricht gesendet wurde. Die Nachfassnachricht eines einzelnen Projekts ist eine normale Aufgabe.

Mit **Änderungen anfragen…** werden alle angehakten Entwürfe oder nur der aktuelle nach deinen Vorgaben neu formuliert. Dabei wird nichts gesendet, und mit **Änderung rückgängig machen** kannst du den alten Text wiederherstellen. Solange das Eingabefeld geöffnet ist oder ein Entwurf neu formuliert wird, kann nichts gesendet werden. Ein geänderter Entwurf wird vor dem Senden erneut angezeigt.

Wenn mehrere Nachrichten hintereinander gesendet werden, auch mit „Ohne Nachfrage senden“, sendet jedes Postfach alle 30 bis 45 Sekunden eine Nachricht. Die Aufgabe zeigt den Fortschritt an: „3 von 8 werden gesendet …“. Mit **Senden stoppen** werden die übrigen Nachrichten angehalten. Eine bereits unterwegs befindliche Nachricht wird noch gesendet. Die anderen werden als Entwürfe wieder in die Prüfung aufgenommen und können später gesendet werden („Angehalten. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die du vor deiner Machine gesendet hast

Auch E-Mails, die du über eine andere App gesendet hast, bevor deine Machine das Postfach gelesen hat, werden berücksichtigt. Deine Machine liest das Gespräch selbst oder, wenn das nicht möglich ist, die früheren E-Mails, die in deiner letzten Nachricht zitiert werden. Drei E-Mails ohne Antwort zählen also als drei, und „Keine Antwort seit“ zählt ab der ersten. Wenn du die Höchstanzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn die andere Person antwortet, das Projekt gewonnen, verloren oder archiviert wird oder in eine geschlossene Phase verschoben wird, sowie wenn du eine Nachricht zurückstellst oder überspringst. Vor dem Erstellen eines Entwurfs prüft deine Machine das Gespräch auf neuere Nachrichten. So erinnert sie niemanden, der bereits an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch geschlossen, wenn jemand im selben Gespräch erneut geschrieben hat. Eine Nachfassnachricht aus einem anderen Projekt wird nicht berücksichtigt. Wenn deine Machine aus einem anderen Grund meint, dass eine Nachfassnachricht nicht nötig ist, bleibt die Aufgabe offen und erklärt warum. Du entscheidest.

Mit **Pausieren** unter **Nachfassen…** kannst du ein Board oder Projekt pausieren, ohne das Nachfassen auszuschalten. Es werden keine Entwürfe erstellt oder gesendet, keine Runde endet und offene Aufgaben zum Nachfassen bleiben offen. Wähle einen Tag für die Wiederaufnahme oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie unterbrochen wurde, und Fälliges wird nacheinander abgearbeitet. Bis dahin wird **Pausiert** angezeigt.

Wenn nach der letzten Nachfassnachricht keine Antwort kommt, steht beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“. Wenn die entsprechende Option aktiviert ist, wird das Projekt in die Phase „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“, und das Projekt bleibt in seiner Phase.

Wenn die E-Mail der anderen Person unzustellbar ist und eine weitere Adresse vorliegt, wird die Nachfassnachricht stattdessen dorthin gesendet („Unzustellbar, jetzt an <address>“). Wird die Adresse eines Entwurfs vor dem Senden als unzustellbar erkannt, wird er angehalten: „Nicht gesendet: <address> unzustellbar“. Die Nachricht wird auf die andere Adresse umgestellt und wartet auf deine Freigabe zum Senden.

Bei einer erneut gesendeten Nachricht kann ebenfalls angezeigt werden, welche Adresse verwendet werden soll. Wenn du innerhalb von sieben Tagen vom selben Postfach aus denselben Betreff und Text nur an eine andere Adresse gesendet hast und beide E-Mails im Nachfassen enthalten sind, wird der Gesprächsverlauf der erneut gesendeten Nachricht verwendet. Wenn eine Nachfassnachricht darauf wartet, dass du eine Adresse auswählst, wird der Entwurf erneut vorbereitet, sobald die Adresse feststeht.

Wenn keine weitere Adresse vorliegt, wird das Nachfassen zu LinkedIn oder WhatsApp verschoben, sofern der Kanal erlaubt ist und du dort mit der Person schreibst. Andernfalls endet es mit „E-Mail unzustellbar“. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du Nachfassnachrichten siehst

Im Board-Header steht „Nachfassen aktiviert, als Nächstes Do“. Bei einem Projekt im Board wird die nächste Nachfassnachricht angezeigt oder dass eine bereit ist. Auf der Projektseite siehst du alle gesendeten Nachrichten, auch die automatisch gesendeten.

Wenn deine Machine ausgelastet ist oder sich dem Nutzungslimit nähert, warten Nachfassnachrichten und werden später nachgeholt. Bei Included AI teilen sie sich das monatliche Kontingent für Entwürfe mit Aufgaben, die im Voraus vorbereitet werden. So wird es nie aufgebraucht. Auf einem geteilten Board fasst nur die Machine des Inhabers des Projekts nach.
