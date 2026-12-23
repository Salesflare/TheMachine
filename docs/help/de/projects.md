---
title: Projekte
area: graph
summary: Was gerade läuft: in deinen Nachrichten gefunden oder von Hand hinzugefügt, auf Boards mit Phasen wie bei Deals in einem CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
Deine Machine benennt Projekte danach, worum es in deinen Nachrichten geht. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil davon“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt, werden beide zusammengeführt. **Bearbeiten** weist dich stattdessen darauf hin, dass dieser Name bereits vergeben ist. Du kannst Projekte auch von Hand anlegen, etwa wie Deals in einem CRM.

## Projekt hinzufügen

Über **Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an (oder wähle **+ Neues Board**: Benenne das Board, prüfe die von The Machine vorgeschlagenen Phasen, entferne eine oder füge eigene hinzu. Beim Speichern kommt das Projekt auf die erste Phase), eine Organisation (suche in deinem Graph oder füge über **Hinzufügen** eine neue hinzu), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Projekt bearbeiten, gewinnen oder verlieren

- Über **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** auf dem Board (oder mit E) änderst du alles oben Genannte. **Speichern** wird aktiv, sobald du etwas geändert hast. Bei einem Projekt ohne Board gibt es auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Bei einem Deal kannst du **Gewonnen** oder **Verloren** wählen und einen Grund angeben. Das gilt für Projekte mit einem Wert oder einem voraussichtlichen Abschlussdatum sowie für Projekte auf einem Board, auf dem es ein solches Projekt gibt. Ein gewonnenes Projekt kommt auf die letzte Phase des Boards, ein verlorenes auf „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte werden mit **Erledigt** abgeschlossen. Mit **Wieder öffnen** machst du das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt es endgültig. Die Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen: worum es geht und wo es steht. Deine Machine erstellt die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und der Phase des Projekts. Sie aktualisiert sie, wenn sich etwas ändert, etwa durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Gibt es noch nichts Konkretes zu sagen, wird keine Beschreibung angezeigt.

Ändere die Beschreibung unter **Beschreibung** in **Bearbeiten** beim Projekt. Danach gehört sie dir: „Von dir bearbeitet“. Deine Machine ändert sie dann nicht mehr. Über **Aktuell halten** darunter oder in **Bearbeiten** gibst du die Beschreibung wieder an deine Machine zurück. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles, worauf sie basiert, mit dem Team geteilt wurde. Deine eigenen Änderungen bleiben für dich sichtbar.

## Projekt verschieben

Zieh das Projekt auf eine andere Phase, auch weit unten in einer langen Spalte. Wenn du dich dem Rand eines seitlich scrollbareren Boards näherst, scrollt das Board mit. Auf dem Handy oder mit der Tastatur wählst du **⋯** und dann **Verschieben nach**. Deine Änderung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Mit **Phasen** oben auf einem Board legst du fest, welche Phasen angezeigt werden, und zwar für jedes Board einzeln. **Entfernen** zeigt wieder alle Phasen.

Unter einer Phase kann zum Beispiel „4 ohne Antwort seit mehr als 10 Tagen“ stehen. Tippe darauf, um nur diese Projekte auf dem Board und in der Liste anzuzeigen. Tippe noch einmal, um alle zu sehen.

Jede Karte zeigt den nächsten Schritt, warum das Projekt verschoben wurde und wann, sowie in der Ecke, wie lange dein letzter Kontakt zurückliegt, zum Beispiel „3d“ oder „heute“. Beginnt ein Name wie viele andere, etwa „Verkauf: Acme“, und ist Acme die Organisation, wird nur „Acme“ angezeigt.

Wenn ein Anruf für dieses Projekt gebucht ist, ersetzt sein Datum den vorherigen nächsten Schritt. Nach dem Anruf prüft deine Machine die Notizen dazu und neuere Nachrichten auf den nächsten Schritt. Während der Prüfung wird der alte Schritt nicht angezeigt. Wenn du ein Projekt selbst verschiebst, bleibt die von dir gewählte Phase bestehen. Eine Prüfung kann den nächsten Schritt weiterhin aktualisieren.

Die Anzahl unbeantworteter Nachrichten zählt ab der letzten Nachricht, die du zum Projekt gesendet hast. Eine neuere Antwort setzt den Zähler zurück.

## Projekt aufteilen

Wenn ein Projekt mehrere Dinge umfasst, schlägt deine Machine über **Aufteilen…** im **⋯** zwei bis vier neue Projekte vor. Jedes erhält einen Namen, eine kurze Beschreibung und eine Zuordnung der jeweiligen Threads, Aufgaben und Personen. Zunächst wird noch nichts geändert: Benenne die Projekte um, verschiebe einzelne Elemente in einen anderen Teil, lass sie im ursprünglichen Projekt oder nimm sie heraus. Bestätige anschließend.

Die neuen Projekte bleiben auf demselben Board und in derselben Phase und werden mit denselben Personen wie das ursprüngliche Projekt geteilt, nicht mit weiteren. Auf der Seite steht dann, in welche Projekte es aufgeteilt wurde. Über **Rückgängig** kannst du alles wiederherstellen.

## Ein Projekt pro Arbeit

Ein Projekt umfasst eine Arbeit mit denselben Personen oder einem gemeinsamen Ziel, zum Beispiel einen Deal mit Partner und Kunde oder eine Veranstaltung. Gleichartige Nachrichten an viele einzelne Personen, etwa Einladungen, Angebote oder Bewerber, gehören nicht in ein gemeinsames Projekt: Jede Person, die antwortet, erhält ein eigenes Projekt. Nachrichten, auf die niemand antwortet, werden keinem Projekt zugeordnet.

Deine Machine ordnet eine neue Unterhaltung keinem Projekt zu, das bereits mehrere getrennte Kontakte umfasst, mit denen sie keine Personen gemeinsam hat. Wenn eine Prüfung für einen Mail- oder Slack-Thread ein neues Projekt vorschlägt, der Thread aber bereits zu einem Projekt auf einem Board gehört, bleibt er bei diesem Projekt: eine Unterhaltung, eine Karte. Deine eigenen Entscheidungen gelten immer.

Wenn zwei Projekte auf einem Board gleich zu sein scheinen, wählst du **Zusammenführen** oder **Beide behalten**. Beim Zusammenführen werden ihre Nachrichten, Personen, Aufgaben und Verschiebungen zusammengeführt. Wenn du selbst eine Phase gewählt hast, bleibt sie erhalten, ebenso der neuere nächste Schritt. Mit **Rückgängig** stellst du die beiden Projekte wieder her.

Wenn ein Projekt bereits viele getrennte Kontakte umfasst, steht das auf der Projektseite, zum Beispiel: „Enthält 40 getrennte Kontakte, 35 haben nie geantwortet.“ Über **Aufteilen…** wird dort ein Projekt für jeden Kontakt vorgeschlagen, der geantwortet hat. Gibt es für den Kontakt schon ein eigenes Projekt, wird er diesem hinzugefügt. Nachrichten, auf die niemand geantwortet hat, werden herausgenommen. Nichts wird gelöscht, und mit **Rückgängig** kannst du alles wiederherstellen. Mit **Als einen Kontakt behalten** bleibt das Projekt unverändert.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn ihr Thread oder die Personen, um die es geht, zu einem einzigen offenen Projekt gehören. Der Projektname steht dann unter dem Titel der Aufgabe. Über **Projekt** unter **Details** der Aufgabe oder über **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du die Zuordnung ändern oder entfernen. Deine Auswahl bleibt bestehen.

Auf der Projektseite stehen die Aufgaben unter **Aufgaben**, zuerst die offenen. Auf dem Board wird angezeigt, wie viele Aufgaben offen sind. Unter **Dokumente** findest du Dokumente, auf die in den Nachrichten des Projekts verlinkt wird oder die seinen Namen tragen ([Dokumente](docs.md#on-people-and-projects)). Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, wird dadurch nichts Weiteres geteilt: Dein Team sieht weiterhin nur Inhalte aus geteilten Nachrichten.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen seit mindestens 10 Tagen nichts Neues passiert ist, keine Aufgabe offen ist und nichts versprochen wurde. Für höchstens drei davon fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, zum Beispiel „Sam das unterschriebene Bestellformular schicken“. Die Aufgabe ist mit der Nachricht verknüpft, aus der sie stammt. Wenn kein eindeutiger Schritt erkennbar ist, wird keine Aufgabe hinzugefügt. Wenn du eine solche Aufgabe verwirfst, wird das Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es um etwas Schriftliches geht, worum die andere Person dich gebeten hat, etwa einen Plan oder Antworten, wird die Aufgabe als **Vorbereitet** markiert. Es wird nichts gesendet, bevor du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft sein. Sie wird auf der Projektseite, in der Liste und auf dem Board mit einem Link angezeigt.

Wenn noch niemand eine Organisation ausgewählt hat, ermittelt deine Machine sie anhand der Personen und Nachrichten im Projekt. Deine Kollegen bleiben dabei außen vor. Das geschieht nur, wenn eindeutig eine Organisation die andere Seite ist: Persönliche E-Mail-Adressen wie Gmail zählen nie, und Projekte mit mehreren Unternehmen bleiben ohne Organisation. Im Projektformular steht dann „Aus den Personen“.

Deine Machine wartet außerdem, bis du jemandem aus der Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer unbekannten Person ordnet einem Projekt also nicht einfach deren Organisation zu.

Bei einer anschließenden Prüfung wird die Zuordnung mit dem Projektthema abgeglichen. Eine Organisation, die lediglich der Arbeitgeber einer Person im Projekt ist, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird entfernt.

Deine Auswahl in **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** ordnest du Projekte einer Organisation zu. Mit **Abtrennen** löst du sie wieder davon.

## Boards

Boards zeigen Projekte einer Art in Phasen, wie eine Pipeline zur Bewertung. Über **⋯** auf einem Board findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Prüfungen fügen passende Projekte hinzu und ordnen sie einer Phase zu. Wenn deine Machine unsicher ist, steht auf dem Board zum Beispiel „2 Projekte könnten hierher gehören“. Wähle **Hinzufügen** oder **Auslassen**. Markiere einzelne Projekte oder **Alle auswählen**, um mehrere auf einmal zu bearbeiten. Wenn du es dir anders überlegst, kannst du direkt danach **Rückgängig** wählen. Ein Projekt, das mehrere Ansprechpartner zusammenfasst, wird beim Hinzufügen in je ein Projekt pro Ansprechpartner aufgeteilt.

Ein neues Board oder ein gespeichertes Board, das vorgeschlagen wurde, durchsucht einmal deinen gesamten Nachrichtenverlauf. Es erstellt für jede passende Organisation ein Projekt und ordnet es einer Phase zu. Währenddessen steht in der Kopfzeile „Dein Verlauf wird durchsucht …“. Danach wird angezeigt, wie viele Projekte hinzugefügt wurden und auf deine Entscheidung warten. Bei einem Board nur für dich bleiben die gefundenen Projekte für dich sichtbar.

Über **Nachfassen…** im **⋯** eines Boards kannst du automatische Nachfassnachrichten einrichten, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassnachrichten](follow-ups.md).

## Fertig, wenn

Unter **Bearbeiten** kannst du bei jedem Projekt, ob mit oder ohne Board, mit **Fertig, wenn** in einfachen Worten festlegen, woran sich der Abschluss erkennen lässt. Dazu wählst du einen Nachweis: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht der anderen Person und prüft, ob er auf dich verweist) oder **Ihre Nachricht**. Bei Angeboten für Partner schlägt eine Prüfung einen Nachweis vor.

Eine Prüfung verschiebt ein Projekt nur dann in die letzte Phase, wenn der Nachweis vorliegt. Der Nachweis wird auf der Projektseite verlinkt. Ein Projekt ohne Board wird stattdessen als erledigt markiert. Über **Rückgängig** im **⋯** unter „Letzte Änderungen“ kannst du das rückgängig machen.

Änderst du später **Fertig, wenn** und ein bereits erledigtes Projekt erfüllt den neuen Nachweis nicht mehr, wird es wieder geöffnet. Die zugehörige Aufgabe wird an die neue Bedingung angepasst. **Erledigt** oder **Gewonnen** funktioniert weiterhin auch von Hand. Auf der Projektseite steht außerdem, was den Abschluss verhindert, etwa keine Antwort seit mehr als 10 Tagen oder ein überfälliges Versprechen. Wenn es noch keine passende Aufgabe gibt, wird eine hinzugefügt. Die Prüfung läuft an jedem Arbeitstag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Über **Pipeline** oben auf einem Board siehst du den Gesamtwert der offenen Projekte pro Phase und die voraussichtlichen Abschlüsse pro Monat, basierend auf den Abschlussdaten. Gewonnene, verlorene und ins Stocken geratene Projekte gelten nicht als offen. Was du diesen Monat gewonnen hast, wird separat angezeigt.

Die Werte werden in Euro angegeben, sofern deine Machine nicht auf eine andere Währung eingestellt ist. Mit **Inhaber** im Filter werden nur deine Projekte gezählt.

## Board eines Teammitglieds

Unter **Team** werden die Boards geteilt, die deine Teammitglieder für dich freigegeben haben. Sie stehen neben deinen eigenen. Boards mit den meisten deiner Projekte erscheinen zuerst. In der Kopfzeile steht, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt steht, was zuletzt passiert ist, samt Datum: die neueste mit dem Team geteilte Zeile oder, falls später, die letzte Verschiebung. Auf einem Board mit Projekten von mehreren Teammitgliedern steht am Ende dieser Zeile, wem das Projekt gehört („von Ada“).

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als die Person selbst sieht: Ein privates Projekt oder ein Projekt mit einer persönlichen Unterhaltung bleibt immer auf ihrer Machine. Personen, die für sie als „Persönlich“ markiert sind, erscheinen nicht in den geteilten Projekten. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte nur für dich sichtbar sind. Diese Projekte sind mit einem Schloss gekennzeichnet.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, was auf einem geteilten Board und in der dazugehörigen Projektliste unter Team angezeigt wird. „Meine“ zeigt Projekte, an denen du beteiligt bist: durch einen Thread, als Inhaber des Projekts oder durch eine Aufgabe dazu. „Wartet auf mich“ zeigt Projekte, bei denen etwas von dir abhängt: eine offene Aufgabe dazu oder ein Thread, in dem die neueste Nachricht an dich gerichtet ist.

Jedes Projekt wird wie auf dem Board seines Inhabers angezeigt und bleibt in derselben Reihenfolge: mit seiner Organisation, der Zeit seit der neuesten geteilten Zeile, dem nächsten Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder Grund aus einer Nachricht, die nur für den Inhaber sichtbar ist, wird nicht angezeigt. Der Rest einer Phase wird unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird bei einem Projekt, das nach seinem Board benannt ist, der Boardname nicht angezeigt. („Angebote: Acme“ wird auf „Angebote“ als „Acme“ angezeigt.)
