---
title: Projekte
area: graph
summary: Was gerade läuft: Projekte, die in deinen Nachrichten gefunden oder von Hand hinzugefügt wurden, auf Boards mit Phasen wie Deals in einem CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: d78493b1b8a2e6e0
---
Deine Machine benennt Projekte danach, worum es in deinen Nachrichten geht. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil davon“ angezeigt. Benennst du ein Projekt nach einem anderen Projekt, werden beide zusammengeführt. Oder verwalte Projekte von Hand, wie Deals in einem CRM.

## Projekt hinzufügen

**Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an (oder **+ Neues Board**: Benenne es, prüfe die Phasen, die The Machine vorschlägt, entferne eine Phase oder füge eigene hinzu. Beim Speichern kommt das Projekt in die erste Phase), eine Organisation (durchsuche deinen Graph oder **Hinzufügen** eine neue), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Projekt bearbeiten, gewinnen oder verlieren

- Mit **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** auf dem Board (oder mit E) änderst du alles oben Genannte. **Speichern** wird aktiv, sobald du etwas geändert hast. Bei einem Projekt auf keinem Board gibt es auf der Seite die Option **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Bei einem Deal kannst du **Gewonnen** oder **Verloren** auswählen und den Grund angeben: Das gilt für ein Projekt mit einem Wert oder einem voraussichtlichen Abschlussdatum oder auf einem Board, auf dem es ein solches Projekt gibt. Gewonnene Projekte kommen in die letzte Phase des Boards, verlorene in „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte werden mit **Erledigt** abgeschlossen. Mit **Wieder öffnen** machst du das rückgängig.
- Mit **Archivieren** wird das Projekt von Board und Listen entfernt. Eine neue Nachricht dazu bringt es zurück.
- Mit **Löschen** entfernst du es endgültig. Die Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen beschreiben, worum es geht und wo es steht. Deine Machine erstellt die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und der Phase des Projekts und aktualisiert sie, wenn sich etwas ändert, zum Beispiel durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Gibt es noch nichts Konkretes zu sagen, wird keine Beschreibung angezeigt.

Ändere die Beschreibung unter **Beschreibung** in **Bearbeiten** beim Projekt. Danach gehört sie dir: Sie wird als „Von dir bearbeitet“ gekennzeichnet und deine Machine ändert sie nicht mehr. Mit **Aktuell halten** darunter oder in **Bearbeiten** gibst du sie wieder frei. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles geteilt wurde, worauf sie basiert. Deine eigenen Änderungen bleiben für dich sichtbar.

## Projekt verschieben

Zieh das Projekt an eine beliebige Stelle in der Spalte einer anderen Phase, auch weit unten in einer langen Spalte. Wenn du dich dem Rand eines seitlich scrollenden Boards näherst, scrollt das Board mit. Auf dem Handy oder mit der Tastatur verwendest du **⋯** und **Verschieben nach**. Deine Verschiebung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Unter **Phasen** oben auf einem Board werden nur die Phasen angezeigt, die du für dieses Board auswählst. Mit **Entfernen** werden wieder alle angezeigt.

Unter einer Phase steht zum Beispiel „4 ohne Antwort seit 10+ Tagen“: Tippe darauf, um nur diese Projekte auf dem Board und in der Liste zu sehen. Tippe noch einmal, um alle anzuzeigen.

## Projekt aufteilen

Wenn ein Projekt mehr als eine Sache umfasst, schlägt deine Machine mit **Aufteilen…** im **⋯** zwei bis vier neue Projekte vor. Jedes hat einen Namen, eine kurze Beschreibung und eine Zuordnung der Threads, Aufgaben und Personen. Noch ändert sich nichts: Benenne die Projekte um, verschiebe Elemente in einen anderen Teil, lass sie im Projekt oder entferne sie und bestätige dann.

Die neuen Projekte werden auf dasselbe Board und in dieselbe Phase gesetzt und mit denselben Personen wie das ursprüngliche geteilt, aber nie mit mehr. Auf der Seite steht dann, in welche Projekte es aufgeteilt wurde. Mit **Rückgängig** stellst du alles wieder her.

## Ein Projekt pro Arbeitsbereich

Ein Projekt umfasst eine zusammenhängende Arbeit mit denselben Personen oder einem gemeinsamen Ziel, zum Beispiel einen Deal mit Partner und Kunde oder eine Veranstaltung. Gleichartige Nachrichten an viele verschiedene Personen, etwa Einladungen, Angebote oder Bewerbungen, gehören nicht zu einem Projekt: Jede Person, die antwortet, bekommt ein eigenes Projekt. Nachrichten ohne Antwort bleiben außerhalb von Projekten.

Deine Machine ordnet ein neues Gespräch keinem Projekt zu, in dem bereits mehrere voneinander unabhängige Kontakte zusammengefasst sind, mit denen es keine gemeinsamen Kontakte hat. Deine eigenen Entscheidungen gelten immer.

Wenn ein Projekt bereits viele voneinander unabhängige Kontakte umfasst, steht das auf der Projektseite, zum Beispiel „Fasst 40 einzelne Kontakte zusammen, 35 haben nie geantwortet“. Dort schlägt **Aufteilen…** ein Projekt pro antwortendem Kontakt vor. Gibt es für einen Kontakt bereits ein eigenes Projekt, wird der Kontakt diesem hinzugefügt. Nachrichten ohne Antwort werden entfernt. Es wird nichts gelöscht und mit **Rückgängig** kannst du alles wiederherstellen. Mit **Als einen Kontakt behalten** bleibt alles wie bisher.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn ihr Thread oder die Personen, um die es geht, zu einem einzigen offenen Projekt gehören. Der Projektname wird dann unter dem Titel der Aufgabe angezeigt. Mit **Projekt** unter **Details** der Aufgabe oder **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) änderst du die Zuordnung oder entfernst sie. Deine Auswahl bleibt bestehen.

Auf der Projektseite stehen die Aufgaben unter **Aufgaben**, offene zuerst. Auf dem Board siehst du, wie viele Aufgaben offen sind. Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, wird dadurch nichts zusätzlich geteilt: Dein Team sieht weiterhin nur, was aus geteilten Nachrichten stammt.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen es ruhig geworden ist: Seit mindestens 10 Tagen gibt es nichts Neues, keine offene Aufgabe und kein Versprechen. Für höchstens drei Projekte fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, zum Beispiel „Sam das unterschriebene Bestellformular schicken“, und verknüpft sie mit der Nachricht, aus der sie den Schritt abgeleitet hat. Wenn kein klarer Schritt erkennbar ist, fügt sie nichts hinzu. Verwirfst du einen Vorschlag, wird dieses Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es um etwas Schriftliches geht, worum man dich gebeten hat, etwa einen Plan oder Antworten, wird die Aufgabe als **Vorbereitet** angezeigt. Gesendet wird erst, wenn du sie freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft werden. Auf der Seite, in der Liste und auf dem Board wird sie mit einem Link angezeigt.

Wenn niemand eine Organisation ausgewählt hat, ordnet deine Machine sie anhand der Personen und Nachrichten des Projekts zu. Kolleginnen und Kollegen lässt sie dabei außen vor. Das passiert nur, wenn klar ist, dass es sich um die andere Seite handelt: Private E-Mail-Adressen wie Gmail zählen nie. Bei einem Projekt mit mehreren Unternehmen wird keine Organisation zugeordnet. Im Projektformular steht dann „Aus den Personen“.

Außerdem wartet sie, bis du jemandem bei dieser Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer unbekannten Person ordnet einem Projekt also nie deren Organisation zu.

Bei einer Überprüfung wird dann abgeglichen, worum es im Projekt geht. Ist die Organisation nur der Arbeitsplatz einer Person im Projekt, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird sie entfernt.

Deine Auswahl in **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** werden Projekte einer Organisation zusammengeführt, mit **Abtrennen** wieder getrennt.

## Boards

Projekte derselben Art in verschiedenen Phasen, zum Beispiel eine Pipeline für Bewertungen. Im **⋯** eines Boards findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Prüfungen fügen passende Projekte hinzu und ordnen sie einer Phase zu. Wenn sie sich nicht sicher sind, steht auf dem Board zum Beispiel „2 Projekte könnten hierhergehören“: **Hinzufügen** oder **Auslassen**. Wähle ein paar Projekte oder **Alle auswählen**, um sie gemeinsam zu bearbeiten. Wenn du deine Meinung änderst, kannst du direkt danach **Rückgängig** wählen. Wenn ein Projekt mehrere Ansprechpartner zusammenfasst, wird beim Hinzufügen pro Ansprechpartner ein eigenes Projekt erstellt.

Ein neues Board oder ein vorgeschlagenes Board, das du speicherst, durchsucht einmal deinen gesamten Verlauf. Für jede passende Organisation wird ein Projekt erstellt und einer Phase zugeordnet. Währenddessen steht in der Kopfzeile „Dein Verlauf wird durchsucht …“. Danach wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele noch auf dich warten. Ein Board nur für dich behält die gefundenen Projekte für dich.

Mit **Nachfassen…** im **⋯** eines Boards wird automatisch nachgefasst, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassen](follow-ups.md).

## Fertig, wenn

Unter **Bearbeiten** kannst du bei jedem Projekt mit **Fertig, wenn** in einfachen Worten festlegen, woran du erkennst, dass es abgeschlossen ist, und welchen Beleg es dafür gibt: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob er auf dich verweist) oder **Ihre Nachricht**. Bei Partnerverzeichnissen schlagen Prüfungen eine passende Option vor.

Eine Prüfung verschiebt ein Projekt nur dann mit dem verknüpften Beleg auf seiner Seite in die letzte Phase. Bei einem Projekt, das keinem Board zugeordnet ist, wird es stattdessen als erledigt markiert. Mit **Rückgängig** im **⋯** unter „Letzte Änderungen“ machst du das rückgängig.

Änderst du später **Fertig, wenn** und der Beleg eines erledigten Projekts passt nicht mehr, wird es wieder geöffnet. Die Aufgabe wird an die neue Bedingung angepasst. **Erledigt** oder **Gewonnen** kannst du weiterhin von Hand auswählen. Auf der Seite wird auch angezeigt, was das Projekt aufhält, etwa keine Antwort seit 10+ Tagen oder ein überfälliges Versprechen. Gibt es noch keine Aufgabe dafür, wird eine hinzugefügt. Die Prüfung läuft an jedem Werktag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Mit **Pipeline** oben auf einem Board siehst du die summierten Werte der offenen Projekte pro Phase und anhand der Abschlussdaten, welche Projekte voraussichtlich in welchem Monat abgeschlossen werden. Gewonnene, verlorene und ins Stocken geratene Projekte sind nicht offen. Was du diesen Monat gewonnen hast, wird separat angezeigt.

Die Werte sind in Euro angegeben, sofern deine Machine nicht auf eine andere Währung eingestellt ist. Wenn du unter Filter **Inhaber** auswählst, werden nur deine Projekte gezählt.

## Board eines Teammitglieds

Unter **Team** werden die Boards angezeigt, die deine Teammitglieder mit dir teilen. Die mit den meisten deiner Projekte stehen zuerst. In der Kopfzeile steht, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt steht, was zuletzt passiert ist, samt Datum: die neueste mit dem Team geteilte Zeile oder, wenn sie später erfolgte, die letzte Verschiebung. Auf einem Board mit Projekten von mehreren Teammitgliedern steht am Ende der Zeile, wem das Projekt gehört, zum Beispiel „von Ada“.

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als die Person selbst sieht: Private Projekte oder Projekte mit einem persönlichen Gespräch bleiben immer auf ihrer Machine. Personen, die für sie als privat eingestuft sind, werden nicht in geteilte Projekte aufgenommen. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte für dich bleiben. Diese Projekte sind mit einem Schloss markiert.

Mit **Meine**, **Wartet auf mich** und **Alle** bestimmst du, was auf einem geteilten Board und in der Team-Projektliste angezeigt wird. „Meine“ zeigt Projekte, an denen du beteiligt bist: einen Thread darin, ein Projekt, dessen Inhaber du bist, oder eine Aufgabe von dir dazu. „Wartet auf mich“ zeigt, worauf du reagieren musst: eine offene Aufgabe zum Projekt oder einen Thread, dessen neueste Nachricht an dich gerichtet ist.

Jedes Projekt sieht genauso aus wie auf dem Board seines Inhabers und steht an derselben Stelle: mit Organisation, Tagen in der Phase, nächstem Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder Grund aus einer Nachricht, die nicht mit dir geteilt wird, erscheint nicht. Der Rest einer Phase wird unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird bei einem Projekt, das nach seinem Board benannt ist, der Boardname nicht angezeigt. „Listings: Acme“ erscheint auf Listings als „Acme“.
