---
title: Nachfassen
area: graph
summary: Lass deine Machine automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Standardmäßig fragt sie vorher nach.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Wenn jemand auf einem Board nicht mehr antwortet, verfasst deine Machine für dich einen Entwurf für eine Nachfassnachricht, in deinem Stil und in derselben Unterhaltung. Die Funktion ist ausgeschaltet, bis du sie aktivierst. Wenn ein Skill von dir zum Board passt, richtet sich der Entwurf danach, auch bei der Reihenfolge der Inhalte in der E-Mail.

## Aktivieren

Tippe auf einem Board auf **⋯** und dann auf **Nachfassen…**. Aktiviere anschließend **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Boardnamen auf **Nachfassen aus** oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen keine Antwort kam, auf **Bei ihnen nachfassen** tippen.

Für ein einzelnes Projekt findest du **Nachfassen…** im Menü **⋯** auf dem Board oder auf der Projektseite. Unter **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards wählen. Die Einstellung des Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wartet deine Machine 3 bis 7 Tage auf eine Antwort. Nach der kürzesten Wartezeit wird ein Entwurf erstellt. Spätestens nach der längsten Wartezeit wird die Nachricht gesendet, auch wenn dein Nutzungslimit knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen werden keine Nachrichten erstellt oder gesendet. Maßgeblich sind deine Angaben unter **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**. Was an einem freien Tag fällig wird, wartet bis zum nächsten Arbeitsmorgen. Für Work ist die Option aktiviert, für Personal deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die erste Nachricht wird immer gesendet, weitere werden als Entwurf erstellt. Wenn deine Machine meint, dass du besser aufhören solltest, steht der Grund im Entwurf ("The Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August"). Der Entwurf ist nicht ausgewählt. Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** auswählen. Die Höchstzahl wird nie überschritten.
- **Phasen**: Standardmäßig sind **Alle offenen Phasen** ausgewählt. Die letzte Phase des Boards sowie „Ins Stocken geraten oder abgelehnt“ sind davon ausgenommen. Mit **Anpassen** kannst du Phasen aktivieren oder deaktivieren und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: Hier werden die verbundenen Kanäle angezeigt, über die Nachrichten gesendet werden können. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. Mit **Kanal wechseln, wenn keine Antwort kommt** wird es mit dem nächsten zugelassenen Kanal versucht.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben** ist aktiviert, wenn das Board diese Zeile enthält.

## Vor dem Senden fragen oder automatisch senden

**Vor dem Senden fragen** ist die Standardeinstellung: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** bedeutet, dass du für dieses Board oder Projekt grundsätzlich zustimmst, E-Mails an Personen zu senden, die bereits Teil der Unterhaltung sind. Alles Ungewöhnliche oder Fehlgeschlagene sowie Nachrichten an neue Personen warten weiterhin auf dich. Bei der Sorgfaltsstufe „Vorsichtig“ wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Wenn in derselben Unterhaltung bereits eine Aufgabe unter **Wartet auf andere** auf diese Person wartet, ist die Nachfassnachricht Teil dieser Aufgabe. Sie wird zum vorgesehenen Nachfasszeitpunkt wieder angezeigt, zusammen mit **Schreib eine kurze Erinnerung**, statt eine zweite Aufgabe zu erstellen.

Unmittelbar vor dem Senden wird der Verlauf noch einmal geprüft. Wenn seit dem Entwurf jemand geschrieben hat, wird die Nachricht nicht gesendet: „Nicht gesendet: neue Nachricht in der Unterhaltung“. Die Aufgabe zeigt die Nachricht, den Absender und den Zeitpunkt sowie **Lesen** und **Für diese Nachricht neu machen**. Damit kannst du einen neuen Entwurf anfordern, der die Nachricht berücksichtigt.

## Entwürfe prüfen

Die Nachfassnachrichten eines Boards erscheinen gesammelt in einer Aufgabe, nie als einzelne Aufgabe pro E-Mail. Während die Entwürfe erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben …“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Mit **Prüfen** werden die Entwürfe untereinander vollständig angezeigt, sodass du sie alle durchscrollen kannst. Beim aktuellen Entwurf erscheinen **Senden**, **Bearbeiten** und **Überspringen**. Mit der Tastatur wechselst du über j und k oder die Pfeiltasten zwischen den Entwürfen. Enter sendet, e bearbeitet, s überspringt oder macht das Überspringen rückgängig, x markiert einen Entwurf oder hebt die Markierung auf und c ändert ihn. **Alle ausgewählten senden** sendet die noch ausgewählten Entwürfe.

Während eine Nachricht gesendet wird, steht auf der Schaltfläche „Wird gesendet …“. Wenn du die Prüfung schließt, wird der Versand nicht abgebrochen. Du siehst weiterhin „1 Nachfassnachricht wird gesendet“ oder den Grund, warum sie nicht gesendet wurde.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn keiner erstellt werden kann, steht dort, was zuerst fehlt („Kein Entwurf. Zuerst benötigt: Empfänger“). Der Entwurf ist dann nicht ausgewählt. Mit **Schreib es** kannst du trotzdem einen Entwurf anfordern. Wenn es mehrere mögliche Empfänger gibt, steht dort „Empfänger: beim Senden auswählen“. Tippe auf **Senden**, um eine Person auszuwählen.

**Überspringen** hebt die Auswahl eines Entwurfs auf und verschiebt ihn ans Ende. Er wird als „Übersprungen“ markiert und mit **Rückgängig** versehen. Erst wenn du die Prüfung schließt, gilt er endgültig als übersprungen. Ein übersprungener Entwurf lässt sich mit **Zurückholen** bei den Nachfassnachrichten des Projekts oder in der Aufgabe unter „Erledigt“ wiederherstellen, solange keine neuere Nachfassnachricht eingegangen ist. Die Nachfassnachricht für ein einzelnes Projekt ist eine normale Aufgabe.

Mit **Änderungen anfragen…** formulierst du alle ausgewählten Entwürfe oder nur den aktuellen nach deinen Vorgaben neu. Es wird nichts gesendet. Mit **Änderung rückgängig machen** stellst du den alten Text wieder her. Solange das Eingabefeld geöffnet ist oder ein Entwurf neu formuliert wird, kann nichts gesendet werden. Ein geänderter Entwurf wird vor dem Senden noch einmal angezeigt.

Wenn mehrere Nachrichten hintereinander gesendet werden, auch mit **Ohne Nachfrage senden**, sendet jedes Postfach eine Nachricht alle 30 bis 45 Sekunden. In der Aufgabe siehst du den Fortschritt: „3 von 8 werden gesendet …“. Mit **Senden stoppen** hältst du den Rest an. Eine Nachricht, die schon unterwegs ist, wird noch gesendet. Die übrigen Entwürfe kommen zurück in die Prüfung und können später gesendet werden („Gestoppt. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die vor deiner Machine gesendet wurden

Auch E-Mails, die du in einer anderen App gesendet hast, bevor deine Machine dieses Postfach gelesen hat, werden berücksichtigt. Deine Machine liest die Unterhaltung selbst. Falls das nicht möglich ist, liest sie die früheren E-Mails, die in deiner letzten Nachricht zitiert werden. Drei E-Mails ohne Antwort zählen also als drei, und „Keine Antwort seit“ wird ab der ersten E-Mail gezählt. Wenn du die Höchstzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn die Person antwortet, das Projekt gewonnen, verloren oder archiviert wurde oder in eine geschlossene Phase verschoben wird, sowie wenn du eine Nachricht zurückstellst oder überspringst. Vor dem Erstellen eines Entwurfs prüft deine Machine die Unterhaltung auf neue Nachrichten. So erinnert sie niemanden, der schon an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch beendet, wenn jemand in derselben Unterhaltung bereits wieder geschrieben hat. Nachfassnachrichten für andere Projekte zählen nicht. Wenn deine Machine aus einem anderen Grund meint, dass eine Nachricht nicht nötig ist, bleibt die Aufgabe offen und zeigt den Grund an. Du entscheidest.

Mit **Pausieren** unter **Nachfassen…** hältst du ein Board oder Projekt an, ohne das Nachfassen auszuschalten. Es werden keine Nachrichten erstellt oder gesendet, und keine Runde endet. Offene Aufgaben zum Nachfassen bleiben offen. Du kannst einen Tag zum Fortsetzen auswählen oder auf **Fortsetzen** tippen, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie aufgehört hat, und fällige Nachrichten kommen nach und nach. Währenddessen wird **Pausiert** angezeigt.

Wenn nach der letzten Nachfassnachricht keine Antwort kommt, wird beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“ angezeigt. Wenn die Option aktiviert ist, wird es in „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor eine Nachricht gesendet wurde, steht dort „Nachfassen beendet“, und das Projekt bleibt in seiner Phase.

Wenn eine E-Mail zurückkommt und die Person eine weitere Adresse hat, wird die Nachfassnachricht stattdessen dorthin gesendet („Zurückgekommen, jetzt an <address>“). Kommt eine E-Mail-Adresse zurück, bevor der Entwurf gesendet wird, wird der Versand angehalten: „Nicht gesendet: <address> zurückgekommen“. Die Nachricht wird der anderen Adresse zugeordnet und wartet auf dein Senden.

Bei einer erneut gesendeten E-Mail kann auch angezeigt werden, welche Adresse zu verwenden ist. Wenn du innerhalb von sieben Tagen vom selben Postfach aus denselben Betreff und Text nur an eine andere Adresse gesendet hast und beide E-Mails Teil der Nachfassnachricht sind, wird der Verlauf der erneut gesendeten E-Mail verwendet. Wenn eine Nachfassnachricht darauf wartet, dass du eine Adresse auswählst, wird der Entwurf erneut vorbereitet, sobald die Adresse feststeht.

Gibt es keine weitere Adresse, wird über LinkedIn oder WhatsApp nachgefasst, wenn das erlaubt ist und du dort mit der Person kommunizierst. Andernfalls wird das Nachfassen mit „E-Mail zurückgekommen“ beendet. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du es siehst

Im Kopf des Boards steht „Nachfassen aktiviert, als Nächstes Do.“ Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht oder angezeigt, dass eine bereit ist. Auf der Projektseite siehst du alle gesendeten Nachrichten, auch automatisch gesendete.

Nachfassnachrichten warten, wenn deine Machine beschäftigt ist oder sich dem Nutzungslimit nähert, und werden später nachgeholt. Bei Included AI teilen sie sich das monatliche Kontingent für Entwürfe mit Aufgaben, die im Voraus vorbereitet werden. Sie verbrauchen es also nie vollständig. Auf einem gemeinsam genutzten Board fasst nur die Machine des Inhabers des Projekts nach.
