---
title: Projekte
area: graph
summary: Was gerade läuft: Projekte aus deinen Nachrichten oder manuell angelegt, auf Boards mit Phasen wie Deals in einem CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
Deine Machine benennt Projekte danach, worum es in deinen Nachrichten geht. Nachrichten, die dazugehören könnten, werden als „gehört wahrscheinlich dazu“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt, werden beide zusammengeführt. Unter **Bearbeiten** wird stattdessen angezeigt, dass dieser Name bereits vergeben ist. Du kannst Projekte auch manuell anlegen, wie Deals in einem CRM.

## Ein Projekt hinzufügen

**Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an (oder **+ Neues Board**: Vergib einen Namen, prüfe die von The Machine vorgeschlagenen Phasen, entferne eine oder füge eigene hinzu. Beim Speichern kommt das Projekt in die erste Phase), eine Organisation (durchsuche deinen Graph oder **Hinzufügen** eine neue), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Ein Projekt bearbeiten, gewinnen oder verlieren

- **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** des Projekts auf dem Board (oder drücke E) ändert alle oben genannten Angaben. **Speichern** wird aktiv, sobald du etwas geändert hast. Bei einem Projekt, das auf keinem Board ist, findest du auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- **Gewonnen** oder **Verloren**, mit einer Begründung, für einen Deal: ein Projekt mit einem Wert oder einem voraussichtlichen Abschlussdatum oder auf einem Board, auf dem es eines gibt. „Gewonnen“ verschiebt es in die letzte Phase des Boards, „Verloren“ zu „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte werden mit **Erledigt** abgeschlossen. Mit **Wieder öffnen** machst du das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt es endgültig. Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen: worum es geht und wo es gerade steht. Deine Machine verfasst die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und der Phase des Projekts. Wenn sich etwas ändert, etwa durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust, wird sie aktualisiert. Gibt es noch nichts Konkretes zu sagen, wird keine Beschreibung angezeigt.

Ändere die Beschreibung unter **Beschreibung** in **Bearbeiten** beim Projekt. Danach gehört sie dir: „Von dir bearbeitet“. Deine Machine lässt sie dann unverändert. Mit **Aktuell halten**, darunter oder in **Bearbeiten**, übergibst du sie wieder an deine Machine. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles, worauf sie basiert, mit dem Team geteilt wurde. Eigene Änderungen bleiben für dich sichtbar.

## Ein Projekt verschieben

Zieh es auf eine andere Phase, auch weiter unten in einer langen Spalte. Wenn du dich dem Rand eines Boards näherst, das seitlich scrollt, scrollt das Board mit. Auf dem Handy oder mit der Tastatur öffnest du **⋯** und wählst **Verschieben nach**. Deine Änderung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Unter **Phasen** oben auf einem Board kannst du auswählen, welche Phasen angezeigt werden. Die Auswahl gilt nur für dieses Board. Mit **Entfernen** werden wieder alle Phasen angezeigt.

„4 ohne Antwort seit mindestens 10 Tagen“ unter einer Phase: Tippe darauf, um nur diese Projekte auf dem Board und in der Liste anzuzeigen. Tippe noch einmal, um alle anzuzeigen.

Jede Karte zeigt den nächsten Schritt, den Grund für die Verschiebung samt Datum und in der Ecke, wie lange dein letzter Kontakt zurückliegt, zum Beispiel „3d“ oder „heute“. Ein Name, der wie viele andere beginnt, etwa „Sale: Acme“ mit Acme als Organisation, wird als „Acme“ angezeigt.

Wenn für dieses Projekt ein Anruf gebucht ist, ersetzt dessen Datum den vorherigen nächsten Schritt. Nach dem Anruf prüft deine Machine die Notizen und neueren Nachrichten auf den nächsten Schritt. Während der Prüfung wird der alte Schritt ausgeblendet. Wenn du ein Projekt selbst verschiebst, bleibt die von dir gewählte Phase erhalten. Eine Prüfung kann den nächsten Schritt trotzdem aktualisieren.

Die Zählung ohne Antwort beginnt mit der letzten Nachricht, die du zum Projekt gesendet hast. Eine neuere Antwort setzt die Zählung zurück.

## Ein Projekt aufteilen

Wenn ein Projekt mehr als eine Sache umfasst, schlägt deine Machine unter **Aufteilen…** im **⋯** zwei bis vier neue Projekte vor. Jedes hat einen Namen, eine kurze Beschreibung und eine Zuordnung der Threads, Aufgaben und Personen. Zunächst wird nichts geändert: Benenne die Projekte um, verschiebe Elemente in einen anderen Teil, lass sie im Projekt oder nimm sie heraus und bestätige dann.

Die neuen Projekte kommen auf dasselbe Board und in dieselbe Phase und werden mit denselben Personen wie das ursprüngliche Projekt geteilt, niemals mit mehr. Auf der Seite steht dann, in welche Projekte es aufgeteilt wurde. Mit **Rückgängig** wird alles wiederhergestellt.

## Ein Projekt pro Arbeitsbereich

Ein Projekt umfasst eine Arbeit mit denselben Personen oder einem gemeinsamen Ziel, etwa einen Deal mit Partner und Kunde oder eine Feier. Gleichartige Nachrichten an viele verschiedene Personen, etwa Einladungen, Angebote oder Bewerbungen, gehören nicht in ein gemeinsames Projekt. Jede Person, die antwortet, bekommt ein eigenes Projekt. Nachrichten, auf die niemand geantwortet hat, werden nicht in Projekte aufgenommen.

Deine Machine ordnet eine neue Unterhaltung keinem Projekt zu, in dem bereits mehrere solcher einzelnen Kontakte zusammengefasst sind, mit denen sie keine Kontakte gemeinsam hat. Wenn eine Prüfung für einen Mail- oder Slack-Thread ein neues Projekt vorschlägt, obwohl ein Projekt auf einem Board den Thread bereits enthält, bleibt der Thread bei diesem Projekt: eine Unterhaltung, eine Karte. Deine eigenen Entscheidungen haben immer Vorrang.

Wenn zwei Projekte auf einem Board offenbar dasselbe sind, wählst du **Zusammenführen** oder **Beide behalten**. Beim Zusammenführen werden Nachrichten, Personen, Aufgaben und Verschiebungen vereint. Die von dir gewählte Phase bleibt erhalten, wenn du eine festgelegt hast, ebenso wie der neuere nächste Schritt. Mit **Rückgängig** werden die beiden Projekte wiederhergestellt.

Wenn ein Projekt bereits viele einzelne Kontakte zusammenfasst, wird das auf der Seite angezeigt, etwa „Fasst 40 einzelne Kontakte zusammen, 35 haben nie geantwortet“. Unter **Aufteilen…** wird dann ein Projekt pro Kontakt vorgeschlagen, der geantwortet hat. Es wird dem jeweiligen eigenen Projekt hinzugefügt, sofern es eines gibt. Nachrichten, auf die niemand geantwortet hat, werden herausgenommen. Es wird nichts gelöscht. Mit **Rückgängig** wird alles wiederhergestellt. **Als einen Kontakt behalten** lässt das Projekt unverändert.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn ihr Thread oder die Personen, um die es geht, zu einem einzigen offenen Projekt gehören. Der Projektname wird dann unter dem Aufgabentitel angezeigt. Unter **Projekt** in den **Details** der Aufgabe oder über **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du die Zuordnung ändern oder aufheben. Deine Auswahl bleibt bestehen.

Auf der Projektseite werden die Aufgaben unter **Aufgaben** aufgeführt, offene zuerst. Auf dem Board wird angezeigt, wie viele offen sind. Unter **Dokumente** findest du Dokumente, auf die in den Nachrichten verwiesen wird oder die den Projektnamen tragen ([Dokumente](docs.md#on-people-and-projects)). Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, wird dadurch nichts Weiteres geteilt: Dein Team sieht weiterhin nur Inhalte aus geteilten Nachrichten.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen seit mindestens 10 Tagen nichts Neues passiert ist, keine offene Aufgabe besteht und nichts versprochen wurde. Für höchstens drei davon fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, etwa „Sam das unterschriebene Bestellformular schicken“, verknüpft mit der Nachricht, aus der sie den Schritt abgeleitet hat. Findet sie keinen klaren Schritt, fügt sie keine Aufgabe hinzu. Wenn du eine Aufgabe verwirfst, wird dieses Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es um etwas Geschriebenes geht, um das die andere Person dich gebeten hat, etwa einen Plan oder Antworten, wird die Aufgabe als **Vorbereitet** markiert. Nichts wird gesendet, bevor du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Die Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft sein. Sie wird mit einem Link auf der Projektseite, in der Liste und auf dem Board angezeigt.

Wenn niemand eine Organisation ausgewählt hat, legt deine Machine anhand der Personen im Projekt und der zugehörigen Nachrichten eine fest. Kolleginnen und Kollegen lässt sie dabei außen vor. Das geschieht nur, wenn eindeutig eine Organisation die Gegenseite ist: Persönliche E-Mail-Adressen wie Gmail zählen nie. Bei Projekten mit mehreren Unternehmen wird keine Organisation festgelegt. Im Projektformular steht dann „Von den Personen“.

Außerdem wartet sie, bis du jemandem aus der Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer fremden Person ordnet einem Projekt also nie deren Organisation zu.

Eine Prüfung gleicht die Organisation dann mit dem Projektthema ab: Gehört sie nur dazu, weil eine Person im Projekt dort arbeitet, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird sie entfernt.

Deine Auswahl unter **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** werden Projekte einer Organisation zugeordnet, mit **Abtrennen** wird die Zuordnung aufgehoben.

## Boards

Projekte derselben Art in Phasen, etwa eine Pipeline für Bewertungen. Im **⋯** eines Boards findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Bei Prüfungen werden passende Projekte hinzugefügt und einer Phase zugeordnet. Wenn deine Machine unsicher ist, zeigt das Board „2 Projekte könnten hierher gehören“ an. Wähle **Hinzufügen** oder **Auslassen**. Du kannst einige Projekte oder **Alle auswählen**, um sie gemeinsam zu bearbeiten. Wenn du es dir anders überlegst, wähle direkt danach **Rückgängig**. Fügst du ein Projekt hinzu, in dem mehrere Gesprächspartner zusammengefasst sind, wird daraus ein Projekt pro Gesprächspartner.

Ein neues Board oder ein gespeichertes vorgeschlagenes Board durchsucht einmal deinen gesamten Nachrichtenverlauf. Es erstellt für jede passende Organisation ein Projekt und ordnet es einer Phase zu. Währenddessen steht in der Kopfzeile „Nachrichtenverlauf wird durchsucht …“. Danach wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele noch auf dich warten. Auf einem Board nur für dich bleiben die gefundenen Projekte bei dir.

Mit **Nachfassen…** im **⋯** eines Boards kannst du automatisch nachfassen, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassnachrichten](follow-ups.md).

## Erledigt, wenn

Unter **Fertig, wenn** in **Bearbeiten** kannst du für jedes Projekt, ob auf einem Board oder nicht, in einfachen Worten festlegen, was als Abschluss gilt und woran es zu erkennen ist: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob er auf dich verweist) oder **Ihre Nachricht**. Bei Einträgen von Partnern schlagen Prüfungen eine Angabe vor.

Eine Prüfung verschiebt ein Projekt nur dann in die letzte Phase, wenn der Nachweis vorliegt und auf der Projektseite verlinkt ist. Ist das Projekt auf keinem Board, wird es stattdessen als erledigt markiert. Unter „Letzte Änderungen“ im **⋯** kannst du es mit **Rückgängig** wiederherstellen.

Änderst du später **Fertig, wenn** und der Nachweis für ein erledigtes Projekt nicht mehr passt, wird es wieder geöffnet. Die zugehörige Aufgabe wird an die neue Bedingung angepasst. **Erledigt** oder **Gewonnen** kannst du weiterhin selbst auswählen. Auf der Seite wird auch angezeigt, was den Abschluss verhindert, etwa keine Antwort seit mindestens 10 Tagen oder ein überfälliges Versprechen. Fehlt eine Aufgabe dazu, wird eine hinzugefügt. Die Prüfung läuft an jedem Arbeitstag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Mit **Pipeline** oben auf einem Board siehst du den Gesamtwert der offenen Projekte pro Phase und die erwarteten Abschlüsse pro Monat anhand ihrer Abschlussdaten. Gewonnene, verlorene und ins Stocken geratene Projekte sind nicht offen. Was du in diesem Monat gewonnen hast, wird separat angezeigt.

Die Werte sind in Euro angegeben, es sei denn, deine Machine ist auf eine andere Währung eingestellt. Mit **Inhaber** im Filter werden nur deine Projekte gezählt.

## Das Board eines Teammitglieds

Unter **Team** werden die Boards angezeigt, die deine Teammitglieder mit dir teilen, neben deinen eigenen. Boards mit den meisten deiner Projekte stehen zuerst. In der Kopfzeile siehst du, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt wird angezeigt, was zuletzt passiert ist, samt Datum: die neueste Zeile, die mit dem Team geteilt wurde, oder die letzte Verschiebung, falls sie später war. Auf einem Board mit Projekten von mehreren Teammitgliedern steht am Ende der Zeile, wem das Projekt gehört („von Ada“).

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als es selbst sieht: Ein Projekt, das die Person privat hält oder zu dem eine private Unterhaltung gehört, verlässt ihre Machine nie. Personen, die für sie persönlich sind, bleiben den geteilten Projekten fern. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte bei dir bleiben. Diese Projekte sind mit einem Schloss gekennzeichnet.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, welche Projekte auf einem geteilten Board und in der Team-Projektliste angezeigt werden. „Meine“ zeigt Projekte, an denen du beteiligt bist: mit einem Thread dazu, als Inhaber des Projekts oder mit einer eigenen Aufgabe dazu. „Wartet auf mich“ zeigt Projekte, bei denen du am Zug bist: mit einer offenen Aufgabe für dich oder einem Thread, dessen neueste Nachricht an dich gerichtet ist.

Jedes Projekt wird wie auf dem Board seines Inhabers und in derselben Reihenfolge angezeigt: Organisation, Zeit seit der neuesten geteilten Zeile, nächster Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder ein Grund aus einer Nachricht, die bei der anderen Person bleibt, wird nicht angezeigt. Der Rest einer Phase wird unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird bei einem Projekt, das nach dem Board benannt ist, der Boardname ausgeblendet („Listings: Acme“ wird auf Listings als „Acme“ angezeigt).
