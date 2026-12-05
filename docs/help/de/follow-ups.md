---
title: Nachfassen
area: graph
summary: Automatisch nachfassen, wenn jemand nicht antwortet, für ein ganzes Board oder ein einzelnes Projekt. Du wirst vorher gefragt, sofern du nichts anderes festlegst.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Wenn eine Person auf einem Board nicht mehr antwortet, erstellt deine Machine den Entwurf für die Nachfassnachricht für dich, in deinem Ton und im selben Gespräch. Die Funktion ist ausgeschaltet, bis du sie aktivierst. Wenn ein Skill zu dem Board passt, richten sich die Entwürfe danach, auch beim Einstieg in die E-Mail.

## Aktivieren

Tippe auf einem Board auf **⋯** und dann auf **Nachfassen…**. Aktiviere **Nachfassen, wenn keine Antwort kommt**. Das gilt für alle Projekte auf diesem Board. Du kannst auch unter dem Boardnamen auf **Nachfassen aus** oder in einer Phase mit Projekten, auf die seit mindestens 10 Tagen niemand geantwortet hat, auf **Bei ihnen nachfassen** tippen.

Für ein einzelnes Projekt findest du **Nachfassen…** im Menü **⋯** des Projekts auf dem Board oder auf seiner Seite. Unter **Für dieses Projekt** kannst du **An**, **Aus** oder die Einstellung des Boards auswählen. Die Einstellung eines Projekts hat Vorrang vor der des Boards.

## Einstellungen

- Standardmäßig wird 3 bis 7 Tage auf eine Antwort gewartet. Nach der kürzesten Wartezeit wird ein Entwurf erstellt und spätestens nach der längsten Wartezeit gesendet, auch wenn dein Nutzungskontingent knapp ist.
- **Nur an Arbeitstagen**: An deinen freien Tagen werden keine Entwürfe erstellt oder gesendet (unter **Einstellungen** > **Benachrichtigungen** > **Arbeitszeiten**). Was dann fällig wird, wartet bis zum nächsten Arbeitsmorgen. Für Work ist die Option aktiviert, für Personal deaktiviert.
- Standardmäßig wird 1 bis 3 Mal nachgefasst. Die Mindestanzahl wird immer gesendet, der Rest als Entwurf erstellt. Wenn deine Machine meint, dass du besser aufhören solltest, steht der Grund im Entwurf („Deine Machine würde hier aufhören: 9 unbeantwortete E-Mails seit August“), und der Entwurf ist nicht angehakt. Du kannst ihn senden, überspringen oder **Nachfassen hier beenden** auswählen. Die Höchstzahl wird nie überschritten.
- **Phasen**: **Alle offenen Phasen**. Die letzte Phase des Boards sowie „Ins Stocken geraten oder abgelehnt“ sind also ausgeschlossen. Unter **Anpassen** kannst du Phasen aktivieren oder deaktivieren und für eine Phase eine eigene Wartezeit festlegen.
- **Kanäle**: die verbundenen Kanäle, über die gesendet werden kann. Eine Nachfassnachricht wird über denselben Kanal wie die letzte Nachricht gesendet. **Kanal wechseln, wenn keine Antwort kommt** versucht den nächsten erlaubten Kanal.
- **Nach dem letzten nach „Ins Stocken geraten oder abgelehnt“ verschieben**: aktiviert, wenn es diese Zeile auf dem Board gibt.

## Vor dem Senden fragen oder automatisch senden

**Vor dem Senden fragen** ist die Standardeinstellung: Entwürfe warten in deinen Aufgaben. **Ohne Nachfrage senden** gilt dauerhaft für das jeweilige Board oder Projekt und für E-Mails an Personen, die bereits an der Unterhaltung beteiligt sind. Alles Ungewöhnliche oder Fehlgeschlagene sowie Nachrichten an neue Personen warten trotzdem auf dich. Bei der Sorgfaltsstufe „Careful“ wird immer nachgefragt. Eine Nachfassnachricht wird nie zweimal gesendet.

Nachfassnachrichten lösen keine Benachrichtigungen per Push oder E-Mail aus. Die Entwürfe warten in deiner Liste und in der morgendlichen Zusammenfassung.

Unmittelbar vor dem Senden wird der Gesprächsverlauf noch einmal geprüft. Wenn seit dem Entwurf jemand geschrieben hat, wird er nicht gesendet: „Nicht gesendet: Neue Nachricht im Gespräch“. In der Aufgabe siehst du die Nachricht, wer sie geschrieben hat und wann. Dort findest du auch **Lesen** und **Für diese Nachricht neu machen**. Damit wird ein neuer Entwurf angefordert, der die Nachricht berücksichtigt.

## Nachfassnachrichten prüfen

Die Nachfassnachrichten eines Boards werden in einer Aufgabe gesammelt, nicht in einer eigenen Aufgabe pro E-Mail. Während sie erstellt werden, steht dort „3 Nachfassnachrichten werden geschrieben…“, danach „8 Nachfassnachrichten für Alpha testers bereit“.

Unter **Prüfen** werden sie untereinander und vollständig angezeigt, sodass du sie alle mit einem Scrollen lesen kannst. Bei der aktuellen Nachricht werden **Senden**, **Bearbeiten** und **Überspringen** angezeigt. Mit einer Tastatur kannst du mit j und k (oder den Pfeiltasten) navigieren, mit Enter senden, mit e bearbeiten, mit s überspringen (und erneut drücken, um das rückgängig zu machen), mit x an- oder abwählen und mit c Änderungen vornehmen. **Alle ausgewählten senden** sendet die noch angehakten Nachrichten.

Zu jeder Nachfassnachricht gehört ein Entwurf. Wenn eine Nachricht nicht geschrieben werden kann, steht dort, was zuerst benötigt wird („Kein Entwurf. Zuerst benötigt: Empfänger“), und sie ist nicht angehakt. **Schreib es** fordert den Entwurf trotzdem an. Wenn es mehrere mögliche Empfänger für einen Entwurf gibt, steht dort „Empfänger: beim Senden auswählen“. Unter **Senden** wirst du dann aufgefordert, einen Empfänger auszuwählen.

**Überspringen** wählt einen Entwurf ab und verschiebt ihn ans Ende. Er ist als „Übersprungen“ markiert und mit **Rückgängig** versehen. Endgültig übersprungen ist er, sobald du die Prüfung schließt. Ein übersprungener Entwurf lässt sich mit **Zurückholen** unter den Nachfassnachrichten des Projekts oder in der Aufgabe unter Erledigt wiederherstellen, sofern es keine neuere Nachfassnachricht gibt. Die Nachfassnachricht eines einzelnen Projekts ist eine normale Aufgabe.

**Änderungen anfragen…** schreibt alle angehakten Entwürfe oder nur den aktuellen so um, wie du es vorgibst. Es wird nichts gesendet. Mit **Änderung rückgängig machen** wird der alte Text wiederhergestellt. Solange das Eingabefeld geöffnet ist oder ein Entwurf umgeschrieben wird, kann nichts gesendet werden. Ein geänderter Entwurf wird noch einmal angezeigt, bevor er gesendet werden kann.

Wenn mehrere Nachrichten hintereinander gesendet werden, auch mit „Ohne Nachfrage senden“, verschickt jedes Postfach alle 30 bis 45 Sekunden eine Nachricht. In der Aufgabe siehst du den Fortschritt: „3 von 8 werden gesendet…“. **Senden stoppen** hält die restlichen Nachrichten auf. Eine Nachricht, die bereits unterwegs ist, wird noch gesendet. Die übrigen kehren als Entwürfe zur Prüfung zurück und können später gesendet werden („Gestoppt. 1 gesendet, 11 als Entwürfe behalten.“).

## E-Mails, die du vor deiner Machine gesendet hast

Auch E-Mails, die du über eine andere App gesendet hast, bevor deine Machine dieses Postfach gelesen hat, werden mitgezählt. Deine Machine liest das Gespräch selbst (oder, wenn das nicht möglich ist, die älteren E-Mails, die in deiner letzten zitiert werden). Drei E-Mails ohne Antwort zählen also als drei, und „Keine Antwort seit“ wird ab der ersten E-Mail berechnet. Wenn du die Höchstzahl bereits erreicht hast, wird kein weiterer Entwurf erstellt.

## Wann das Nachfassen endet

Das Nachfassen endet, wenn die andere Person antwortet, wenn das Projekt gewonnen, verloren oder archiviert wird oder in eine geschlossene Phase verschoben wird, sowie wenn du eine Nachricht zurückstellst oder überspringst. Bevor deine Machine einen Entwurf erstellt, prüft sie das Gespräch auf neuere Nachrichten. So wird niemand erinnert, der bereits an anderer Stelle geantwortet hat.

Eine Nachfassnachricht wird auch geschlossen, wenn in demselben Gespräch bereits wieder jemand geschrieben hat. Nachfassnachrichten eines anderen Projekts zählen nicht. Wenn deine Machine aus einem anderen Grund meint, dass eine Nachfassnachricht nicht nötig ist, bleibt die Aufgabe offen und erklärt warum. Du entscheidest.

Mit **Pausieren** unter **Nachfassen…** pausierst du ein Board oder Projekt, ohne das Nachfassen auszuschalten. Es werden keine Entwürfe erstellt oder gesendet, kein Durchgang endet und offene Aufgaben zum Nachfassen bleiben offen. Wähle einen Tag für die Fortsetzung oder tippe auf **Fortsetzen**, wenn du bereit bist. Die Wartezeit läuft dort weiter, wo sie pausiert wurde, und Fälliges wird nacheinander abgearbeitet. Bis dahin wird **Pausiert** angezeigt.

Wenn nach der letzten Nachfassnachricht keine Antwort kommt, wird beim Projekt „Keine Antwort nach 3 Nachfassnachrichten“ angezeigt. Ist die entsprechende Einstellung aktiviert, wird das Projekt in „Ins Stocken geraten oder abgelehnt“ verschoben. Wurde das Nachfassen beendet, bevor etwas gesendet wurde, steht dort „Nachfassen beendet“, und das Projekt bleibt in seiner Phase.

Wenn die E-Mail der Person unzustellbar war und sie eine andere Adresse hat, wird die Nachfassnachricht stattdessen dorthin gesendet („Unzustellbar, jetzt an <address>“). Wird die Adresse eines Entwurfs vor dem Senden unzustellbar, wird der Entwurf zurückgehalten: „Nicht gesendet: <address> ist unzustellbar“. Er wird der anderen Adresse zugeordnet und wartet darauf, dass du auf „Senden“ tippst.

Wenn es keine andere Adresse gibt, wird das Nachfassen über LinkedIn oder WhatsApp fortgesetzt, sofern das erlaubt ist und du dort mit der Person kommunizierst. Andernfalls endet es mit „E-Mail unzustellbar“. Wenn das Projekt wichtig ist, erhältst du eine Aufgabe, eine neue Adresse zu finden.

## Wo du Nachfassnachrichten siehst

Im Board-Header steht „Nachfassen an, nächstes Mal Do.“ Bei einem Projekt auf dem Board wird die nächste Nachfassnachricht angezeigt oder dass eine bereit ist. Auf der Projektseite siehst du alle gesendeten Nachrichten, einschließlich der automatisch gesendeten.

Nachfassnachrichten warten, wenn deine Machine beschäftigt oder nahe am Nutzungslimit ist, und werden später nachgeholt. Bei Included AI teilen sie sich das monatliche Kontingent für Entwürfe mit Aufgaben, die im Voraus vorbereitet werden. So wird das Kontingent nie aufgebraucht. Auf einem gemeinsam genutzten Board fasst nur die Machine des Inhabers des Projekts nach.
