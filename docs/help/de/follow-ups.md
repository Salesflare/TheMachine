---
title: Nachfassen
area: graph
summary: Lass automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Es wird vorher nachgefragt, sofern du nichts anderes festlegst.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Wenn eine Person auf einem Board nicht mehr antwortet, erstellt deine Machine einen Entwurf für eine Nachfassnachricht, in deinem Stil und in derselben Unterhaltung. Die Funktion ist ausgeschaltet, bis du sie aktivierst. Wenn ein Skill zu dem Board passt, richten sich die Entwürfe danach, auch bei der Reihenfolge der Inhalte in der E-Mail.

## Aktivieren

Wähle auf einem Board **⋯** und dann **Nachfassen…**. Aktiviere anschließend **Nachfassen, wenn keine Antwort kommt**. Die Einstellung gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Namen des Boards auf **Nachfassen aus** tippen oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen keine Antwort kam, **Bei ihnen nachfassen** auswählen.

Für ein einzelnes Projekt wählst du auf dem Board oder auf der Projektseite **Nachfassen…** im Menü **⋯**. Mit **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die Einstellung eines Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wird 3 bis 7 Tage auf eine Antwort gewartet. Nach der kürzesten Wartezeit wird ein Entwurf erstellt, und spätestens nach der längsten Wartezeit wird er versendet, auch wenn dein Nutzungsumfang knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen werden keine Entwürfe erstellt oder gesendet. Deine Arbeitszeiten findest du unter **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**. Was dann fällig wird, wartet bis zum nächsten Arbeitsmorgen. Für Work ist die Option aktiviert, für Personal deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die Mindestanzahl wird immer gesendet, weitere Nachrichten werden als Entwürfe erstellt. Wenn deine Machine empfiehlt, nicht weiter nachzufassen, erklärt der Entwurf warum („The Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August“) und ist nicht angehakt. Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** auswählen. Es werden nie mehr als die Höchstzahl gesendet.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt. Die letzte Phase des Boards sowie „Ins Stocken geraten oder abgelehnt“ sind also ausgeschlossen. Mit **Anpassen** kannst du Phasen ein- oder ausschalten und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Hier werden die verbundenen Kanäle angezeigt, über die Nachrichten gesendet werden können. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. Mit **Kanal wechseln, wenn keine Antwort kommt** wird der nächste zulässige Kanal verwendet.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben**: Ist aktiviert, wenn das Board diese Phase hat.

## Vorher fragen oder automatisch senden

Standardmäßig ist **Vor dem Senden fragen** aktiviert: Entwürfe bleiben in deinen Aufgaben. **Ohne Nachfrage senden** gilt dauerhaft für das jeweilige Board oder Projekt und betrifft E-Mails an Personen, die bereits an der Unterhaltung beteiligt sind. Ungewöhnliche oder fehlgeschlagene Nachrichten sowie Nachrichten an neue Personen warten weiterhin auf dich. Bei der Sorgfaltsstufe wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Unmittelbar vor dem Senden wird die Unterhaltung noch einmal geprüft. Wenn seit dem Erstellen des Entwurfs jemand geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: neue Nachricht in der Unterhaltung“. Die Aufgabe zeigt diese Nachricht, wer sie geschrieben hat und wann. Dort findest du auch **Lesen** und **Für diese Nachricht neu machen**. Damit wird ein neuer Entwurf angefordert, der die Nachricht berücksichtigt.

## Nachfassnachrichten prüfen

Die Nachfassnachrichten eines Boards werden in einer Aufgabe gesammelt, nicht in einer Aufgabe pro E-Mail. Während sie erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Mit **Prüfen** werden sie untereinander und vollständig angezeigt, sodass du sie alle mit einem Bildlauf lesen kannst. Für die aktuelle Nachricht werden **Senden**, **Bearbeiten** und **Überspringen** angezeigt. Mit einer Tastatur kannst du mit j und k oder den Pfeiltasten wechseln, mit Enter senden, mit e bearbeiten, mit s überspringen und durch erneutes Drücken rückgängig machen, mit x Nachrichten an- oder abwählen und mit c Änderungen anfragen. **Alle ausgewählten senden** sendet die weiterhin angehakten Nachrichten.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn sich keine Nachricht erstellen lässt, steht dort, was dafür zuerst benötigt wird („Kein Entwurf. Zuerst benötigt: Empfänger“), und sie ist nicht angehakt. Mit **Schreib es** wird trotzdem ein Entwurf angefordert. Wenn für einen Entwurf mehrere Empfänger infrage kommen, steht dort „Empfänger: beim Senden auswählen“, und mit **Senden** wirst du aufgefordert, einen auszuwählen.

Mit **Überspringen** wird ein Entwurf abgewählt und ans Ende verschoben. Er wird als übersprungen markiert und erhält die Option **Rückgängig**. Übersprungen bleibt er endgültig, sobald du die Prüfung schließt. Du kannst ihn mit **Zurückholen** in den Nachfassnachrichten des Projekts oder in der Aufgabe unter „Erledigt“ zurückholen, sofern keine neuere Nachfassnachricht hinzugekommen ist. Für ein einzelnes Projekt ist die Nachfassnachricht eine normale Aufgabe.

Mit **Änderungen anfragen…** werden alle ausgewählten Entwürfe oder nur der aktuelle Entwurf nach deinen Vorgaben umgeschrieben. Dabei wird nichts gesendet. Mit **Änderung rückgängig machen** wird der alte Text wiederhergestellt. Solange das Eingabefeld geöffnet ist oder ein Entwurf umgeschrieben wird, kann nichts gesendet werden. Ein geänderter Entwurf wird noch einmal angezeigt, bevor er gesendet werden kann.

Wenn mehrere Nachrichten nacheinander gesendet werden, auch mit **Ohne Nachfrage senden**, sendet jedes Postfach alle 30 bis 45 Sekunden eine Nachricht. In der Aufgabe wird der Fortschritt angezeigt: „3 von 8 werden gesendet …“. Mit **Senden stoppen** wird der Rest angehalten. Eine Nachricht, die bereits unterwegs ist, wird noch gesendet. Die übrigen bleiben als Entwürfe in der Prüfung und können später gesendet werden („Gestoppt. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die du vor deiner Machine gesendet hast

Auch E-Mails, die du in einer anderen App gesendet hast, bevor deine Machine das Postfach gelesen hat, werden berücksichtigt. Deine Machine liest die Unterhaltung selbst. Wenn das nicht möglich ist, liest sie die früheren E-Mails, die in deiner letzten E-Mail zitiert werden. Drei E-Mails ohne Antwort zählen also als drei, und „Keine Antwort seit“ zählt ab der ersten E-Mail. Wenn du die Höchstzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn die Person antwortet, wenn das Projekt gewonnen, verloren oder archiviert wird oder in eine geschlossene Phase verschoben wird, sowie wenn du eine Nachricht zurückstellst oder überspringst. Bevor ein Entwurf erstellt wird, prüft deine Machine die Unterhaltung auf neuere Nachrichten. So wird niemandem nachgefasst, der bereits an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch beendet, wenn jemand in derselben Unterhaltung bereits wieder geschrieben hat. Nachfassnachrichten zu anderen Projekten werden nicht berücksichtigt. Wenn deine Machine aus einem anderen Grund meint, dass eine Nachfassnachricht nicht nötig ist, bleibt die Aufgabe offen und erklärt warum. Du entscheidest.

Mit **Pausieren** unter **Nachfassen…** hältst du das Nachfassen für ein Board oder Projekt an, ohne es auszuschalten. Es werden keine Entwürfe erstellt oder gesendet, keine Runde endet und offene Aufgaben zum Nachfassen bleiben offen. Lege einen Tag fest, an dem es weitergehen soll, oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie aufgehört hat, und Fälliges wird nach und nach abgearbeitet. Bis dahin wird **Pausiert** angezeigt.

Wenn nach der letzten Nachfassnachricht keine Antwort kommt, zeigt das Projekt „Keine Antwort nach 3 Nachfassnachrichten“ an und wird in „Ins Stocken geraten oder abgelehnt“ verschoben, sofern diese Einstellung aktiviert ist. Wenn das Nachfassen endet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“, und das Projekt bleibt in seiner Phase.

Wenn die E-Mail zurückkommt und die Person eine andere Adresse hat, wird die Nachfassnachricht stattdessen dorthin gesendet („Zurückgekommen, jetzt an <address>“). Wenn eine Adresse zurückkommt, bevor ein Entwurf gesendet wurde, wird er zurückgehalten: „Nicht gesendet: <address> ist unzustellbar“. Er wird an die andere Adresse der Person verschoben und wartet darauf, dass du auf „Senden“ tippst.

Gibt es keine andere Adresse, wird über LinkedIn oder WhatsApp nachgefasst, wenn das erlaubt ist und du dort mit der Person schreibst. Andernfalls endet das Nachfassen mit „E-Mail unzustellbar“. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du die Nachfassnachrichten findest

Im Board-Kopf steht „Nachfassen an, nächstes Mal Do.“ Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht angezeigt oder dass eine bereit ist. Auf der Projektseite siehst du, was gesendet wurde, einschließlich automatisch gesendeter Nachrichten.

Wenn deine Machine ausgelastet ist oder sich ihrem Nutzungsgrenzwert nähert, warten die Nachfassnachrichten und werden später nachgeholt. Auf einem geteilten Board fasst nur die Machine des Inhabers des Projekts nach.
