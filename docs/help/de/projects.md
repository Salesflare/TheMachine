---
title: Projekte
area: graph
summary: Was in deinen Nachrichten auftaucht oder von dir hinzugefügt wird, auf Boards mit Phasen wie Deals in einem CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: c9ab2b2aeaccae70
---
Deine Machine benennt Projekte danach, worum es in deinen Nachrichten geht. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil des Projekts“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt um, werden beide zusammengeführt. Mit **Bearbeiten** wird stattdessen angezeigt, dass dieser Name bereits vergeben ist. Oder verwalte Projekte manuell, wie Deals in einem CRM.

## Projekt hinzufügen

**Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an. Oder wähle **+ Neues Board**: Benenne es, prüfe die Phasen, die The Machine dafür vorschlägt, entferne eine oder füge eigene hinzu. Wenn du speicherst, kommt das Projekt in die erste Phase. Füge eine Organisation hinzu (durchsuche deinen Graph oder wähle **Hinzufügen**, um eine neue anzulegen), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Projekt bearbeiten, gewinnen oder verlieren

- **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** auf dem Board (oder drücke E) ändert alle oben genannten Angaben. **Speichern** wird aktiv, sobald du etwas änderst. Bei einem Projekt, das keinem Board zugeordnet ist, findest du auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Für einen Deal kannst du **Gewonnen** oder **Verloren** auswählen und einen Grund angeben: bei einem Projekt mit Wert oder voraussichtlichem Abschlussdatum oder auf einem Board, auf dem es ein solches Projekt gibt. Gewonnene Projekte kommen in die letzte Phase des Boards, verlorene in „Stockt“ oder „Abgelehnt“. Andere Projekte werden mit **Erledigt** abgeschlossen. Mit **Wieder öffnen** machst du das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt das Projekt endgültig. Die Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen: worum es geht und wie der Stand ist. Deine Machine erstellt die Beschreibung aus den Nachrichten, Aufgaben, Versprechen, Fakten und der Phase des Projekts. Sie aktualisiert sie, wenn sich etwas ändert, etwa durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Wenn es noch nichts Konkretes zu sagen gibt, wird keine Beschreibung angezeigt.

Ändere die Beschreibung unter **Beschreibung** in **Bearbeiten**. Danach gehört sie dir: Es steht „Von dir bearbeitet“ dabei, und deine Machine lässt sie unverändert. Mit **Aktuell halten**, darunter oder in **Bearbeiten**, übergibst du sie wieder deiner Machine. Wenn du eine leere Beschreibung speicherst, wird keine angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles, worauf sie beruht, mit dem Team geteilt wurde. Deine eigene Bearbeitung bleibt bei dir.

## Projekt verschieben

Zieh das Projekt auf eine beliebige andere Phasenspalte, auch weit unten in einer langen Spalte. Wenn du dich dem Rand eines seitlich scrollbareren Boards näherst, scrollt das Board mit. Auf dem Handy oder mit der Tastatur kannst du **⋯** und dann **Verschieben nach** auswählen. Deine Änderung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Unter **Phasen** oben auf einem Board kannst du auswählen, welche Phasen angezeigt werden. Die Auswahl gilt nur für dieses Board. Mit **Entfernen** werden wieder alle Phasen angezeigt.

„4 ohne Antwort seit mehr als 10 Tagen“ unter einer Phase: Tippe darauf, um nur diese Projekte auf dem Board und in der Liste anzuzeigen. Tippe noch einmal, um alle anzuzeigen.

Jede Karte zeigt den nächsten Schritt, den Grund für die Verschiebung mit Datum und in der Ecke, wie lange dein letzter Kontakt zurückliegt, etwa „3d“ oder „heute“. Ein Name, der mit demselben Wort wie viele andere beginnt, etwa „Sale: Acme“, wenn Acme die Organisation ist, wird als „Acme“ angezeigt.

## Projekt aufteilen

Wenn ein Projekt mehr als eine Sache umfasst, schlägt deine Machine mit **Aufteilen…** im **⋯** zwei bis vier neue Projekte vor. Jedes bekommt einen Namen, eine kurze Beschreibung und eine Zuordnung der Threads, Aufgaben und Personen. Geändert wird erst einmal nichts: Benenne die Projekte um, verschiebe Elemente in einen anderen Teil, lass sie im Projekt oder nimm sie heraus und bestätige dann.

Die neuen Projekte kommen auf dasselbe Board und in dieselbe Phase wie das ursprüngliche Projekt und werden mit denselben Personen geteilt, niemals mit mehr. Auf der Seite wird anschließend angezeigt, in welche Projekte es aufgeteilt wurde. Mit **Rückgängig** setzt du alles zurück.

## Ein Projekt pro Arbeit

Ein Projekt umfasst eine zusammenhängende Arbeit mit denselben Personen oder einem gemeinsamen Ziel, etwa einen Deal mit Partner und Kunde oder eine Party. Dieselbe Art von Nachricht an viele einzelne Personen, etwa Einladungen, Angebote oder Bewerbungen, ist kein einzelnes Projekt: Jede Person, die antwortet, bekommt ein eigenes Projekt. Nachrichten, auf die niemand geantwortet hat, gehören zu keinem Projekt.

Deine Machine ordnet ein neues Gespräch keinem Projekt zu, das bereits mehrere voneinander unabhängige Kontakte umfasst, mit denen es keine gemeinsamen Personen gibt. Wenn eine Prüfung für eine Mail oder einen Slack-Thread ein neues Projekt vorschlägt, der Thread aber bereits zu einem Projekt auf einem Board gehört, bleibt er dort: ein Gespräch, eine Karte. Deine eigenen Entscheidungen haben immer Vorrang.

Wenn ein Projekt bereits viele voneinander unabhängige Kontakte umfasst, wird auf seiner Seite darauf hingewiesen, etwa mit „Umfasst 40 unabhängige Kontakte, 35 haben nie geantwortet“. Mit **Aufteilen…** wird dann vorgeschlagen, für jeden Kontakt, der geantwortet hat, ein eigenes Projekt anzulegen. Gibt es für den Kontakt bereits ein Projekt, wird die Nachricht diesem zugeordnet. Nachrichten, auf die niemand geantwortet hat, werden herausgenommen. Es wird nichts gelöscht, und mit **Rückgängig** machst du die Änderung rückgängig. Mit **Als einen Kontakt behalten** bleibt alles wie bisher.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn ihr Thread oder die Personen, um die es geht, nur einem offenen Projekt zugeordnet sind. Der Projektname erscheint dann unter dem Aufgabentitel. Mit **Projekt** unter **Details** der Aufgabe oder **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du die Zuordnung ändern oder entfernen. Deine Auswahl bleibt bestehen.

Auf der Projektseite werden die Aufgaben unter **Aufgaben** angezeigt, offene zuerst. Auf dem Board steht, wie viele Aufgaben offen sind. Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, werden dadurch keine weiteren Inhalte geteilt: Dein Team sieht weiterhin nur, was aus geteilten Nachrichten stammt.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen es ruhig geworden ist: Seit mindestens 10 Tagen gab es nichts Neues, keine offene Aufgabe und kein Versprechen. Für höchstens drei davon fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, etwa „Sam das unterschriebene Bestellformular schicken“, und verknüpft sie mit der Nachricht, aus der sie den Schritt abgeleitet hat. Wenn kein klarer Schritt erkennbar ist, wird keine Aufgabe hinzugefügt. Wenn du eine Aufgabe verwirfst, wird dieses Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn der nächste Schritt etwas ist, worum sie dich schriftlich gebeten haben, etwa einen Plan oder Antworten, wird er als **Vorbereitet** angezeigt. Es wird nichts gesendet, bis du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt bei dir.

## Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft werden. Sie wird mit einem Link auf der Projektseite, in der Liste und auf dem Board angezeigt.

Wenn noch niemand eine Organisation ausgewählt hat, ordnet deine Machine sie anhand der Personen und Nachrichten des Projekts zu. Deine Kolleginnen und Kollegen lässt sie dabei außen vor. Das passiert nur, wenn eindeutig eine Organisation auf der anderen Seite steht: Persönliche E-Mail-Adressen wie Gmail zählen nie, und bei einem Projekt mit mehreren Unternehmen wird keine Organisation zugeordnet. Im Projektformular steht dann „Aus den Personen“.

Sie wartet außerdem, bis du jemandem aus dieser Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer fremden Person ordnet einem Projekt also nie ihre Organisation zu.

Bei einer anschließenden Prüfung wird die Zuordnung mit dem Projektthema abgeglichen: Eine Organisation, die nur der Arbeitsplatz einer Person im Projekt ist, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird entfernt.

Deine Auswahl in **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** werden die Projekte einer Organisation zusammengeführt, mit **Abtrennen** wieder getrennt.

## Boards

Projekte derselben Art in verschiedenen Phasen, etwa eine Pipeline zur Bewertung. Über **⋯** auf einem Board findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Prüfungen fügen passende Projekte hinzu und ordnen sie einer Phase zu. Wenn sie sich nicht sicher sind, wird auf dem Board „2 Projekte könnten hierher gehören“ angezeigt. Wähle **Hinzufügen** oder **Auslassen**. Markiere mehrere Projekte oder wähle **Alle auswählen**, um sie auf einmal zu bearbeiten. Wenn du es dir anders überlegst, kannst du die Änderung direkt danach mit **Rückgängig** zurücknehmen. Wenn ein Projekt mehrere Gegenparteien umfasst, wird es beim Hinzufügen in ein eigenes Projekt pro Gegenpartei aufgeteilt.

Ein neues Board oder ein gespeichertes Board aus den Vorschlägen durchsucht einmal deinen gesamten Verlauf. Es erstellt für jede passende Organisation ein Projekt und ordnet es einer Phase zu. Währenddessen steht in der Kopfzeile „Verlauf wird durchsucht …“. Anschließend wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele auf dich warten. Bei einem Nur-für-dich-Board bleiben die gefundenen Projekte bei dir.

Mit **Nachfassen…** im **⋯** eines Boards werden automatisch Nachfassnachrichten verschickt, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassnachrichten](follow-ups.md).

## Fertig, wenn

Mit **Fertig, wenn** unter **Bearbeiten** kannst du für jedes Projekt, ob es auf einem Board liegt oder nicht, in einfachen Worten festlegen, woran der Abschluss zu erkennen ist. Dafür gibt es zwei Nachweise: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob dort auf dich verlinkt wird) oder **Ihre Nachricht**. Bei Einträgen von Partnern schlagen Prüfungen einen Nachweis vor.

Eine Prüfung verschiebt ein Projekt nur dann in die letzte Phase, wenn der Nachweis vorliegt und auf der Projektseite verlinkt ist. Projekte ohne Board werden stattdessen als erledigt markiert. Mit **Rückgängig** im **⋯** unter „Letzte Änderungen“ kannst du das rückgängig machen.

Änderst du später **Fertig, wenn** und der Nachweis eines erledigten Projekts passt nicht mehr, wird es wieder geöffnet. Die zugehörige Aufgabe wird an die neue Bedingung angepasst. Du kannst weiterhin manuell **Erledigt** oder **Gewonnen** auswählen. Auf der Seite wird außerdem angezeigt, was den Abschluss verhindert, etwa eine ausstehende Antwort seit mehr als 10 Tagen oder ein überfälliges Versprechen. Wenn es noch keine Aufgabe dazu gibt, wird eine hinzugefügt. Die Prüfung läuft an jedem Arbeitstag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Mit **Pipeline** oben auf einem Board werden die Werte der offenen Projekte je Phase addiert. Außerdem wird angezeigt, welcher Betrag voraussichtlich pro Monat abgeschlossen wird, basierend auf den Abschlussdaten. Gewonnene, verlorene und stockende Projekte gelten nicht als offen. Was du diesen Monat gewonnen hast, wird separat angezeigt.

Die Werte sind in Euro angegeben, sofern deine Machine nicht auf eine andere Währung eingestellt ist. Mit **Inhaber** im Filter werden nur deine Projekte gezählt.

## Board eines Teammitglieds

Unter **Team** werden die Boards angezeigt, die deine Teammitglieder mit dir teilen, neben deinen eigenen. Boards mit den meisten deiner Projekte stehen zuerst. In der Kopfzeile siehst du, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt wird mit Datum angezeigt, was zuletzt passiert ist: die neueste Zeile, die mit dem Team geteilt wurde, oder, falls später, die letzte Verschiebung. Auf einem Board mit Projekten von mehreren Teammitgliedern steht am Ende der Zeile, wem das Projekt gehört („von Ada“).

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als diese Person selbst sieht: Ein Projekt, das sie privat hält oder das ein persönliches Gespräch enthält, verlässt ihre Machine nie. Eine Person, die für sie privat ist, erscheint nicht in den Projekten, die geteilt werden. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte bei dir bleiben. Diese Projekte sind mit einem Schloss gekennzeichnet.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, was auf einem geteilten Board und in der Team-Projektliste angezeigt wird. „Meine“ zeigt Projekte, an denen du beteiligt bist: durch einen Thread, als Inhaber des Projekts oder mit einer eigenen Aufgabe dazu. „Wartet auf mich“ zeigt Projekte, bei denen du am Zug bist: mit einer offenen Aufgabe dazu oder einem Thread, in dem die neueste Nachricht an dich gerichtet ist.

Jedes Projekt sieht genauso aus wie auf dem Board seines Inhabers und steht in derselben Reihenfolge: Organisation, Zeit seit der neuesten geteilten Zeile, nächster Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder Grund aus einer Nachricht, die bei dieser Person bleibt, wird nicht angezeigt. Die übrigen Projekte einer Phase sind unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird ein Projekt, das nach dem Board benannt ist, ohne den Boardnamen angezeigt („Listings: Acme“ erscheint auf Listings als „Acme“).
