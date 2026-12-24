---
title: Projekte
area: graph
summary: Was in deinen Nachrichten los ist oder was du von Hand hinzufügst, auf Boards mit Phasen wie Deals in einem CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
Deine Machine benennt Projekte nach dem Inhalt deiner Nachrichten. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil davon“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt, werden beide zusammengeführt. **Bearbeiten** weist dich stattdessen darauf hin, dass der Name bereits vergeben ist. Oder leg Projekte wie Deals in einem CRM von Hand an.

## Projekt hinzufügen

Über **Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an. Oder wähle **+ Neues Board**: Benenne es, prüfe die Phasen, die The Machine vorschlägt, entferne eine Phase oder füge eigene hinzu. Wenn du speicherst, kommt das Projekt in die erste Phase. Füge außerdem eine Organisation hinzu (durchsuche deinen Graph oder lege über **Hinzufügen** eine neue an), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Projekt bearbeiten, gewinnen oder verlieren

- **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** auf dem Board (oder drücke E) ändert all diese Angaben. **Speichern** wird aktiv, sobald du etwas änderst. Für ein Projekt auf keinem Board gibt es auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Bei einem Deal kannst du **Gewonnen** oder **Verloren** auswählen und den Grund angeben: Das gilt für ein Projekt mit einem Wert oder einem voraussichtlichen Abschlussdatum sowie für ein Projekt auf einem Board, auf dem eines davon zutrifft. Gewonnen verschiebt es in die letzte Phase des Boards, Verloren in „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte enden mit **Erledigt**. **Wieder öffnen** macht das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt es endgültig. Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen erklären, worum es geht und wo es steht. Deine Machine schreibt die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und Phase des Projekts. Sie aktualisiert sie, wenn sich etwas ändert, zum Beispiel durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Gibt es noch nichts Konkretes zu sagen, wird keine Beschreibung angezeigt.

Du kannst die Beschreibung unter **Beschreibung** in **Bearbeiten** beim Projekt ändern. Danach gehört sie dir: „Von dir bearbeitet“. Deine Machine ändert sie dann nicht mehr. Über **Aktuell halten** darunter oder in **Bearbeiten** kannst du die Beschreibung wieder von deiner Machine aktualisieren lassen. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles geteilt wurde, worauf sie basiert. Deine eigenen Änderungen bleiben für dich sichtbar.

## Projekt verschieben

Zieh das Projekt auf eine andere Phase, auch weit unten in einer langen Spalte. Wenn du es an den Rand eines Boards ziehst, das seitlich scrollbar ist, scrollt das Board mit. Auf dem Handy oder mit der Tastatur wählst du **⋯** und dann **Verschieben nach**. Deine Verschiebung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Über **Phasen** oben auf einem Board kannst du auswählen, welche Phasen angezeigt werden. Die Auswahl gilt pro Board. Mit **Entfernen** werden wieder alle angezeigt.

Unter einer Phase kann zum Beispiel „4 seit mehr als 10 Tagen ohne Antwort“ stehen. Tippe darauf, um nur diese Projekte auf dem Board und in der Liste anzuzeigen. Tippe noch einmal, um alle anzuzeigen.

Jede Karte zeigt den nächsten Schritt, den Grund für die Verschiebung mit Datum und in der Ecke, wie lange dein letzter Kontakt her ist, zum Beispiel „3d“ oder „heute“. Beginnt ein Name wie viele andere, etwa „Verkauf: Acme“, und ist Acme die Organisation, wird nur „Acme“ angezeigt.

Wenn ein Anruf zu diesem Projekt gebucht ist, ersetzt sein Datum den älteren nächsten Schritt. Nach dem Anruf prüft deine Machine die Notizen und neueren Nachrichten auf den nächsten Schritt. Während der Prüfung wird der alte Schritt ausgeblendet. Wenn du ein Projekt selbst verschiebst, bleibt die von dir gewählte Phase bestehen. Die Prüfung kann den nächsten Schritt trotzdem aktualisieren.

Die Anzahl der unbeantworteten Nachrichten beginnt mit der letzten Nachricht, die du zum Projekt gesendet hast. Eine neuere Antwort setzt die Anzahl zurück.

## Projekt aufteilen

Wenn ein Projekt mehr als eine Sache umfasst, fragt **Aufteilen…** im **⋯** deine Machine nach zwei bis vier neuen Projekten. Für jedes schlägt sie einen Namen, eine kurze Beschreibung und die zugehörigen Threads, Aufgaben und Personen vor. Zunächst ändert sich nichts: Benenne die Projekte um, verschiebe Elemente in andere Teile, lass sie im Projekt oder entferne sie. Bestätige dann.

Die neuen Projekte erscheinen auf demselben Board und in derselben Phase wie das ursprüngliche Projekt und werden mit denselben Personen geteilt, nicht mit weiteren. Auf der Seite steht anschließend, in welche Projekte es aufgeteilt wurde. Über **Rückgängig** kannst du alles wiederherstellen.

## Ein Projekt pro Arbeitsbereich

Ein Projekt umfasst eine Arbeit mit denselben Personen oder einem gemeinsamen Ziel, zum Beispiel einen Deal mit Partner und Kunde oder eine Feier. Gleichartige Nachrichten an viele verschiedene Personen, etwa Einladungen, Angebote oder Nachrichten an Bewerber, bilden kein einzelnes Projekt. Jede Person, die antwortet, erhält ein eigenes Projekt. Nachrichten ohne Antwort werden keinem Projekt zugeordnet.

Deine Machine ordnet eine neue Unterhaltung keinem Projekt zu, in dem bereits mehrere voneinander unabhängige Kontakte enthalten sind, mit denen sie nichts gemeinsam hat. Wenn eine Prüfung für einen Mail- oder Slack-Thread ein neues Projekt vorschlägt, der Thread aber bereits zu einem Projekt auf einem Board gehört, bleibt er dort: eine Unterhaltung, eine Karte. Deine eigenen Entscheidungen gelten immer.

Wenn zwei Projekte auf einem Board gleich aussehen, wählst du **Zusammenführen** oder **Beide behalten**. Beim Zusammenführen werden ihre Nachrichten, Personen, Aufgaben und Verschiebungen zusammengeführt. Die von dir gewählte Phase bleibt erhalten, falls du eine ausgewählt hast, ebenso der neuere nächste Schritt. **Rückgängig** stellt die beiden Projekte wieder her.

Wenn ein Projekt bereits viele voneinander unabhängige Kontakte umfasst, steht das auf seiner Seite, zum Beispiel: „Enthält 40 voneinander unabhängige Kontakte, 35 haben nie geantwortet.“ Über **Aufteilen…** kannst du dort für jeden Kontakt, der geantwortet hat, ein Projekt vorschlagen lassen. Wenn es für die Person bereits ein eigenes Projekt gibt, wird der Kontakt diesem hinzugefügt. Nachrichten ohne Antwort werden aus dem Projekt entfernt. Nichts wird gelöscht und über **Rückgängig** kannst du alles wiederherstellen. **Als einen Kontakt behalten** lässt das Projekt unverändert.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem einzelnen offenen Projekt zu, wenn ihr Thread oder die Personen, um die es geht, zu diesem Projekt gehören. Der Projektname steht dann unter dem Titel der Aufgabe. Über **Projekt** unter **Details** bei der Aufgabe oder **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du das Projekt ändern oder die Zuordnung entfernen. Deine Auswahl bleibt bestehen.

Auf der Projektseite werden die Aufgaben unter **Aufgaben** angezeigt, offene zuerst. Auf dem Board steht, wie viele Aufgaben offen sind. Unter **Dokumente** findest du Dateien und Links aus den Nachrichten des Projekts sowie Dokumente und Notizen, die nach dem Projekt benannt sind oder sich darauf beziehen ([Dokumente](docs.md#on-people-and-projects)). Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, wird dadurch nichts Weiteres geteilt. Dein Team sieht weiterhin nur, was aus geteilten Nachrichten stammt.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen es ruhig geworden ist: Seit mindestens 10 Tagen gab es nichts Neues, es gibt keine offene Aufgabe und es wurde nichts versprochen. Für höchstens drei Projekte fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, etwa „Sam das unterschriebene Bestellformular schicken“, verknüpft mit der Nachricht, auf die sie sich bezieht. Wenn sie keinen klaren Schritt erkennt, fügt sie keine Aufgabe hinzu. Verwirfst du eine Aufgabe, wird das Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es sich um etwas handelt, worum dich jemand schriftlich gebeten hat, zum Beispiel einen Plan oder Antworten, wird die Aufgabe als **Vorbereitet** markiert. Nichts wird gesendet, bevor du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft werden. Sie wird auf der Projektseite, in der Liste und auf dem Board mit einem Link angezeigt.

Wenn noch niemand eine Organisation ausgewählt hat, bestimmt deine Machine sie anhand der Personen und Nachrichten im Projekt. Kolleginnen und Kollegen lässt sie dabei außen vor. Das tut sie nur, wenn eindeutig eine Organisation die Gegenseite ist. Persönliche E-Mail-Adressen wie Gmail zählen nie, und bei Projekten mit mehreren Unternehmen wird keine Organisation zugeordnet. Im Projektformular steht dann „Aus den Personen“.

Außerdem wartet sie, bis du jemandem bei der Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer fremden Person ordnet einem Projekt also nie deren Organisation zu.

Bei einer anschließenden Prüfung wird abgeglichen, worum es im Projekt geht. Eine Organisation, die nur der Arbeitsplatz einer Person im Projekt ist (zum Beispiel der Arbeitgeber eines Freundes bei einem Konzert), wird entfernt.

Deine Auswahl in **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. **Gleiche Organisation wie…** ordnet Projekte den Organisationen zu, und **Abtrennen** hebt die Zuordnung wieder auf.

## Boards

Boards enthalten Projekte derselben Art in verschiedenen Phasen, etwa eine Pipeline zur Bewertung. Über **⋯** auf einem Board findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Bei Prüfungen werden passende Projekte hinzugefügt und einer Phase zugeordnet. Wenn nicht klar ist, wohin sie gehören, zeigt das Board etwa „2 Projekte könnten hierher gehören“ an. Wähle **Hinzufügen** oder **Auslassen**. Markiere einige Projekte oder wähle **Alle auswählen**, um sie auf einmal zu bearbeiten. Wenn du es dir anders überlegst, kannst du gleich danach **Rückgängig** wählen. Ein Projekt, das mehrere Gegenparteien umfasst, wird beim Hinzufügen in je ein Projekt pro Gegenpartei aufgeteilt.

Ein neues Board oder ein gespeichertes Board aus den Vorschlägen durchsucht einmal deinen gesamten Nachrichtenverlauf. Es erstellt für jede passende Organisation ein Projekt und ordnet es einer Phase zu. Währenddessen steht in der Kopfzeile „Nach deinem Verlauf wird gesucht…“. Anschließend wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele auf dich warten. Bei einem Nur-für-dich-Board bleiben die gefundenen Projekte bei dir.

Über **Nachfassen…** im **⋯** eines Boards kannst du automatisch nachfassen lassen, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassen](follow-ups.md).

## Erledigt, wenn

Unter **Fertig, wenn** in **Bearbeiten** kannst du für jedes Projekt festlegen, auf einem Board oder nicht, was seinen Abschluss bedeutet und woran erkennbar ist, dass es erledigt ist: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob dort auf dich verwiesen wird) oder **Ihre Nachricht**. Bei Partnerverzeichnissen schlagen Prüfungen eine passende Option vor.

Eine Prüfung verschiebt ein Projekt nur dann in die letzte Phase, wenn der angegebene Nachweis vorliegt. Der Nachweis wird auf der Projektseite verlinkt. Bei einem Projekt ohne Board wird stattdessen der Status „Erledigt“ gesetzt. Über **Rückgängig** im **⋯** unter „Letzte Änderungen“ kannst du das rückgängig machen.

Änderst du später **Fertig, wenn** und der Nachweis eines erledigten Projekts passt nicht mehr, wird es wieder geöffnet. Die zugehörige Aufgabe wird entsprechend angepasst. **Erledigt** oder **Gewonnen** kannst du weiterhin von Hand auswählen. Auf der Seite wird außerdem angezeigt, was das Projekt aufhält (keine Antwort seit mehr als 10 Tagen oder ein überfälliges Versprechen). Gibt es dafür noch keine Aufgabe, wird eine hinzugefügt. Die Prüfung läuft an jedem Arbeitstag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Über **Pipeline** oben auf einem Board siehst du den Gesamtwert der offenen Projekte pro Phase und die Werte, deren Abschluss pro Monat erwartet wird. Dafür werden die Abschlussdaten der Projekte herangezogen. Gewonnene, verlorene und ins Stocken geratene Projekte gelten nicht als offen. Was du diesen Monat gewonnen hast, wird separat angezeigt.

Die Werte werden in Euro angegeben, sofern deine Machine nicht auf eine andere Währung eingestellt ist. Mit **Inhaber** unter „Filter“ werden nur deine Projekte gezählt.

## Board eines Teammitglieds

Unter **Team** werden die Boards angezeigt, die deine Teammitglieder mit dir teilen, neben deinen eigenen. Boards mit den meisten deiner Projekte stehen zuerst. In der Kopfzeile steht, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt steht mit Datum, was zuletzt passiert ist: die neueste Zeile, die mit dem Team geteilt wurde, oder, falls das später geschah, die letzte Verschiebung. Auf einem Board mit Projekten von mehreren Teammitgliedern wird am Ende der Zeile angezeigt, wem das Projekt gehört („von Ada“).

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als diese Person selbst sieht. Ein Projekt, das sie privat hält oder das eine persönliche Unterhaltung enthält, verlässt ihre Machine nie. Personen, die für sie als Personal gelten, werden nicht in geteilte Projekte aufgenommen. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte bei dir bleiben. Diese Projekte sind mit einem Schloss markiert.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, was auf einem geteilten Board und in der Team-Projektliste angezeigt wird. „Meine“ zeigt Projekte, an denen du beteiligt bist: über einen Thread, als Inhaber oder mit einer eigenen Aufgabe dazu. „Wartet auf mich“ zeigt Projekte, bei denen du am Zug bist: mit einer offenen Aufgabe für dich oder einem Thread, dessen neueste Nachricht an dich gerichtet ist.

Jedes Projekt wird wie auf dem Board seines Inhabers angezeigt und in derselben Reihenfolge: Organisation, Zeit seit der neuesten geteilten Zeile, nächster Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder Grund aus einer Nachricht, die bei der anderen Person bleibt, wird nicht angezeigt. Die übrigen Projekte einer Phase werden unter **N weitere anzeigen** zusammengefasst. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird der Name des Boards bei einem Projekt, das nach dem Board benannt ist, ausgeblendet („Inserate: Acme“ erscheint auf „Inserate“ als „Acme“).
