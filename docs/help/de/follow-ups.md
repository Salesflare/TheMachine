---
title: Nachfassnachrichten
area: graph
summary: Deine Machine fasst automatisch nach, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Sie fragt vorher nach, sofern du nichts anderes festlegst.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Wenn jemand auf einem Board nicht mehr antwortet, erstellt deine Machine einen Entwurf für die Nachfassnachricht. Sie schreibt in deinem Stil und im selben Gespräch. Die Funktion ist deaktiviert, bis du sie einschaltest. Wenn ein Skill von dir zum Board passt, richtet sich der Entwurf danach, auch bei der Reihenfolge der Inhalte in der E-Mail.

## Einschalten

Wähle auf einem Board **⋯** und dann **Nachfassen…**. Aktiviere **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Namen des Boards auf **Nachfassen aus** tippen oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen niemand geantwortet hat, **Bei ihnen nachfassen** auswählen.

Für ein einzelnes Projekt wählst du **Nachfassen…** im Menü **⋯** auf dem Board oder auf der Projektseite. Mit **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die Einstellung des Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wird 3 bis 7 Tage auf eine Antwort gewartet. Nach der kürzesten Wartezeit wird ein Entwurf erstellt. Spätestens nach der längsten Wartezeit wird die Nachricht gesendet, auch wenn dein Nutzungslimit fast erreicht ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen werden keine Entwürfe erstellt oder Nachrichten gesendet. Maßgeblich sind deine Einstellungen unter **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**. Was an diesen Tagen fällig wird, wartet bis zum nächsten Arbeitsmorgen. Für Work ist die Option aktiviert, für Personal deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die Mindestanzahl wird immer gesendet, der Rest als Entwurf erstellt. Wenn deine Machine meint, dass du besser aufhören solltest, erklärt der Entwurf warum („The Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August“) und ist nicht angehakt. Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** auswählen. Die Höchstzahl wird nie überschritten.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt, also nicht die letzte Phase des Boards und nicht „Ins Stocken geraten oder abgelehnt“. Mit **Anpassen** kannst du Phasen ein- oder ausschalten und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Es werden die verbundenen Kanäle verwendet, über die Nachrichten gesendet werden können. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. Mit **Kanal wechseln, wenn keine Antwort kommt** wird der nächste erlaubte Kanal ausprobiert.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben**: Ist standardmäßig aktiviert, wenn das Board diese Phase hat.

## Vor dem Senden fragen oder automatisch senden

**Vor dem Senden fragen** ist die Standardeinstellung: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** gilt dauerhaft für das Board oder Projekt und für E-Mails an Personen, die bereits am Gespräch beteiligt sind. Alles Ungewöhnliche oder Fehlgeschlagene sowie Nachrichten an neue Personen wartet weiterhin auf deine Freigabe. Bei der Stufe „Vorsichtig“ wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Wenn in diesem Gespräch unter **Wartet auf andere** bereits eine Aufgabe auf die Person wartet, wird die Nachfassnachricht Teil dieser Aufgabe. Sie kommt zum vorgesehenen Nachfasszeitpunkt zurück und enthält **Schreib eine kurze Erinnerung**, statt eine zweite Aufgabe anzulegen.

Unmittelbar vor dem Senden wird der Gesprächsverlauf noch einmal geprüft. Wenn seit dem Erstellen des Entwurfs jemand geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: neue Nachricht im Gespräch“. Die Aufgabe zeigt die Nachricht, wer sie geschrieben hat und wann. Mit **Lesen** kannst du sie öffnen und mit **Für diese Nachricht neu machen** einen neuen Entwurf anfordern, der die Nachricht berücksichtigt.

## Nachfassnachrichten prüfen

Die Nachfassnachrichten eines Boards werden in einer einzigen Aufgabe zusammengefasst, nicht in einer Aufgabe pro E-Mail. Während die Entwürfe erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Mit **Prüfen** werden die Nachrichten untereinander vollständig angezeigt, damit du sie alle durchscrollen kannst. Für die gerade angezeigte Nachricht stehen **Senden**, **Bearbeiten** und **Überspringen** zur Verfügung. Mit der Tastatur bewegst du dich mit j und k oder den Pfeiltasten durch die Liste. Enter sendet, e bearbeitet, s überspringt (und macht das erneut rückgängig), x hakt eine Nachricht an oder ab und c ändert sie. **Alle angehakten senden** sendet die weiterhin angehakten Nachrichten.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn sich noch kein Entwurf schreiben lässt, wird angezeigt, was dafür fehlt („Kein Entwurf. Zuerst benötigt: Empfänger“). Die Nachricht ist dann nicht angehakt. Mit **Schreib es** kannst du den Entwurf trotzdem anfordern. Wenn mehrere Empfänger infrage kommen, steht dort „Empfänger: beim Senden auswählen“. Wenn du **Senden** auswählst, wirst du gebeten, einen Empfänger auszuwählen.

Mit **Überspringen** wird ein Entwurf abgehakt und ans Ende verschoben. Er ist als übersprungen markiert und kann mit **Rückgängig** wiederhergestellt werden. Sobald du die Prüfung schließt, wird er endgültig übersprungen. Einen übersprungenen Entwurf kannst du mit **Zurückholen** bei den Nachfassnachrichten des Projekts oder in der Aufgabe unter Erledigt wiederherstellen, solange keine neuere Nachfassnachricht eingegangen ist. Die Nachfassnachricht für ein einzelnes Projekt ist eine normale Aufgabe.

Mit **Änderungen anfragen…** werden alle angehakten Entwürfe oder nur der aktuelle so umgeschrieben, wie du es beschreibst. Es wird nichts gesendet, und mit **Änderung rückgängig machen** kannst du den alten Text wiederherstellen. Solange das Eingabefeld geöffnet ist oder ein Entwurf umgeschrieben wird, kann nichts gesendet werden. Ein geänderter Entwurf wird vor dem Senden erneut angezeigt.

Wenn mehrere Nachrichten nacheinander gesendet werden, auch bei **Ohne Nachfrage senden**, sendet jedes Postfach alle 30 bis 45 Sekunden eine Nachricht. Die Aufgabe zeigt den Fortschritt an: „3 von 8 werden gesendet …“. Mit **Senden stoppen** wird der Rest angehalten. Eine bereits unterwegs befindliche Nachricht wird noch gesendet. Die übrigen Entwürfe kehren zur Prüfung zurück und können später gesendet werden („Angehalten. 1 gesendet, 11 als Entwurf behalten.“).

## E-Mails, die vor deiner Machine gesendet wurden

Auch E-Mails, die du in einer anderen App gesendet hast, bevor deine Machine das Postfach gelesen hat, werden berücksichtigt. Deine Machine liest dafür das Gespräch selbst oder, wenn das nicht möglich ist, die früheren E-Mails, die in deiner letzten Nachricht zitiert wurden. Drei E-Mails ohne Antwort zählen also als drei, und die Zeit für „Keine Antwort seit“ beginnt mit der ersten E-Mail. Wenn du die Höchstzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, sobald eine Antwort eingeht, das Projekt gewonnen, verloren oder archiviert wird oder in eine geschlossene Phase verschoben wird. Es endet auch, wenn du eine Nachricht zurückstellst oder überspringst. Bevor ein Entwurf erstellt wird, prüft deine Machine das Gespräch auf neue Nachrichten. So erinnert sie niemanden, der bereits an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch geschlossen, wenn jemand im selben Gespräch erneut geschrieben hat. Nachfassnachrichten eines anderen Projekts werden nicht berücksichtigt. Wenn deine Machine aus einem anderen Grund meint, dass keine Nachfassnachricht nötig ist, bleibt die Aufgabe offen und erklärt warum. Du entscheidest, was als Nächstes passiert.

Mit **Pausieren** unter **Nachfassen…** kannst du das Nachfassen für ein Board oder Projekt aussetzen, ohne es auszuschalten. Es werden keine Entwürfe erstellt oder Nachrichten gesendet, keine Runde endet und offene Aufgaben zum Nachfassen bleiben offen. Wähle einen Tag für die Wiederaufnahme oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie pausiert wurde, und fällige Nachrichten kommen nacheinander. In der Zwischenzeit wird **Pausiert** angezeigt.

Nach der letzten Nachfassnachricht ohne Antwort wird beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“ angezeigt. Wenn die entsprechende Option aktiviert ist, wird es in „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“, und das Projekt bleibt in seiner Phase.

Wenn die E-Mail-Adresse nicht funktioniert und eine andere Adresse vorhanden ist, wird die Nachfassnachricht stattdessen dorthin gesendet („Unzustellbar, jetzt an <address>“). Wenn eine Adresse erst nach dem Erstellen des Entwurfs, aber vor dem Senden unzustellbar wird, wird der Entwurf zurückgehalten: „Nicht gesendet: <address> unzustellbar“. Er wird der anderen Adresse zugeordnet und wartet darauf, dass du ihn sendest.

Wenn keine andere Adresse vorhanden ist, wird das Nachfassen auf LinkedIn oder WhatsApp verlegt, sofern der Kanal erlaubt ist und du dort mit der Person kommunizierst. Andernfalls endet es mit „E-Mail unzustellbar“. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du die Nachfassnachrichten findest

Im Board-Header steht „Nachfassen an, nächste Nachricht Do.“ Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht angezeigt oder dass eine bereit ist. Auf der Projektseite siehst du alle gesendeten Nachrichten, auch automatisch gesendete.

Nachfassnachrichten warten, wenn deine Machine ausgelastet ist oder sich dem Nutzungslimit nähert, und werden später nachgeholt. Bei Included AI teilen sie sich den monatlichen Spielraum für Entwürfe mit Aufgaben, die im Voraus vorbereitet werden, sodass sie ihn nie aufbrauchen. Auf einem gemeinsam genutzten Board fasst nur die Machine des Inhabers des Projekts nach.
