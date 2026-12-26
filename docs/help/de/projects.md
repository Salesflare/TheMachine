---
title: Projekte
area: graph
summary: Was gerade läuft, aus deinen Nachrichten erkannt oder von Hand hinzugefügt, auf Boards mit Phasen wie Deals in einem CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
Deine Machine benennt Projekte danach, worum es in deinen Nachrichten geht. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil davon“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt, werden beide zusammengeführt. Unter **Bearbeiten** wird stattdessen angezeigt, dass dieser Name bereits vergeben ist. Du kannst Projekte auch von Hand anlegen, etwa Deals in einem CRM.

## Projekt hinzufügen

Über **Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf einem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an (oder wähle **+ Neues Board**: Benenne es, prüfe die Phasen, die The Machine vorschlägt, entferne eine oder füge eigene hinzu. Beim Speichern kommt das Projekt in die erste Phase), eine Organisation (durchsuche deinen Graph oder füge über **Hinzufügen** eine neue hinzu), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Projekt bearbeiten, gewinnen oder verlieren

- Über **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** des Boards (oder mit der Taste E) änderst du alles oben Genannte. **Speichern** wird aktiviert, sobald du etwas geändert hast. Bei einem Projekt ohne Board findest du auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Für einen Deal kannst du **Gewonnen** oder **Verloren** auswählen und einen Grund angeben. Das gilt für ein Projekt mit einem Wert oder einem voraussichtlichen Abschlussdatum sowie für ein Projekt auf einem Board, auf dem es solche Projekte gibt. Bei „Gewonnen“ kommt es in die letzte Phase des Boards, bei „Verloren“ in „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte enden mit **Erledigt**. Mit **Wieder öffnen** machst du das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt es endgültig. Die Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen: worum es geht und wie der Stand ist. Deine Machine erstellt die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und der Phase des Projekts und aktualisiert sie, wenn sich etwas ändert, etwa durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Wenn es noch nichts Konkretes zu sagen gibt, wird keine Beschreibung angezeigt.

Du kannst die Beschreibung unter **Beschreibung** in **Bearbeiten** des Projekts ändern. Danach gehört sie dir: Sie ist als „Von dir bearbeitet“ gekennzeichnet, und deine Machine ändert sie nicht mehr. Über **Aktuell halten** darunter oder in **Bearbeiten** gibst du sie zurück. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn auch alles, worauf sie beruht, mit dem Team geteilt wurde. Deine eigenen Änderungen bleiben bei dir.

## Projekt verschieben

Zieh das Projekt auf eine andere Phasenspalte, auch weit unten in einer langen Spalte. Wenn du dich dem Rand eines Boards näherst, das seitlich gescrollt werden kann, scrollt das Board mit. Auf einem Handy oder mit der Tastatur wählst du **⋯**, dann **Verschieben nach**. Deine Änderung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Über **Phasen** oben auf einem Board legst du fest, welche Phasen angezeigt werden. Die Auswahl gilt nur für dieses Board. Mit **Entfernen** werden wieder alle angezeigt.

„4 ohne Antwort seit mehr als 10 Tagen“ unter einer Phase: Tippe darauf, um nur diese Projekte auf dem Board und in der Liste zu sehen. Tippe noch einmal, um alle anzuzeigen.

Jede Karte zeigt den nächsten Schritt, den Grund für den Phasenwechsel samt Datum und in der Ecke, wie lange dein letzter Kontakt zurückliegt, etwa „3d“ oder „heute“. Wenn ein Name mit einem Wort beginnt, das bei vielen Projekten vorkommt, etwa „Verkauf: Acme“, und Acme die Organisation ist, wird nur „Acme“ angezeigt.

Wenn ein Anruf zu diesem Projekt gebucht ist, ersetzt sein Datum den älteren nächsten Schritt. Nach dem Anruf prüft deine Machine die Notizen und neueren Nachrichten auf den nächsten Schritt. Der alte Schritt wird währenddessen ausgeblendet. Wenn du ein Projekt selbst verschiebst, bleibt es in der von dir gewählten Phase. Eine Prüfung kann den nächsten Schritt trotzdem aktualisieren.

Die Anzahl der ausstehenden Antworten beginnt bei der neuesten Nachricht, die du zum Projekt gesendet hast. Eine neuere Antwort setzt den Zähler zurück.

## Projekt aufteilen

Wenn ein Projekt mehrere Dinge umfasst, schlägt deine Machine über **Aufteilen…** im **⋯** zwei bis vier neue Projekte vor. Für jedes gibt es einen Namen, eine kurze Beschreibung und eine Zuordnung der dazugehörigen Threads, Aufgaben und Personen. Zunächst wird nichts geändert: Benenne die Projekte um, verschiebe Elemente in einen anderen Teil, lass sie im Projekt oder entferne sie und bestätige dann.

Die neuen Projekte kommen auf dasselbe Board in dieselbe Phase und werden mit denselben Personen wie das ursprüngliche Projekt geteilt, niemals mit mehr. Auf der Seite steht dann, in welche Projekte es aufgeteilt wurde. Mit **Rückgängig** wird alles wiederhergestellt. Beide Projekte sind sofort sichtbar. Solange deine Machine noch nach weiteren passenden Nachrichten sucht, steht beim Projekt „wird noch in deinen Graph eingearbeitet“. Dieser Hinweis verschwindet von selbst.

## Ein Projekt pro Arbeit

Ein Projekt umfasst eine Arbeit mit denselben Personen oder einem gemeinsamen Ziel, etwa einen Deal mit Partner und Kunde oder eine Veranstaltung. Ähnliche Nachrichten an viele verschiedene Personen, etwa Einladungen, Angebote oder Bewerbungen, gehören nicht in ein gemeinsames Projekt. Jede Person, die antwortet, bekommt ein eigenes Projekt. Nachrichten, auf die niemand geantwortet hat, bleiben außerhalb von Projekten.

Deine Machine ordnet eine neue Unterhaltung keinem Projekt zu, in dem bereits mehrere solcher verschiedenen Kontakte zusammengefasst sind, die nichts miteinander zu tun haben. Wenn eine Prüfung für eine E-Mail oder einen Slack-Thread, der bereits zu einem Projekt auf einem Board gehört, ein neues Projekt vorschlägt, bleibt der Thread bei diesem Projekt: eine Unterhaltung, eine Karte. Deine eigenen Entscheidungen haben immer Vorrang.

Wenn zwei Projekte auf einem Board offenbar dasselbe sind, wählst du **Zusammenführen** oder **Beide behalten**. Beim Zusammenführen werden Nachrichten, Personen, Aufgaben und Änderungen zusammengelegt. Die von dir gewählte Phase bleibt erhalten, ebenso der neuere nächste Schritt. Mit **Rückgängig** werden die beiden Projekte wiederhergestellt.

Wenn in einem Projekt bereits viele verschiedene Kontakte zusammengefasst sind, steht auf der Seite zum Beispiel: „Fasst 40 verschiedene Kontakte zusammen, 35 haben nie geantwortet.“ Über **Aufteilen…** wird ein Projekt pro Kontakt vorgeschlagen, der geantwortet hat. Wenn es für den Kontakt bereits ein eigenes Projekt gibt, wird er diesem zugeordnet. Nachrichten ohne Antwort werden entfernt. Nichts wird gelöscht, und mit **Rückgängig** wird alles wiederhergestellt. **Als einen Kontakt behalten** lässt das Projekt unverändert.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn ihr Thread oder die Personen, um die es geht, zu genau einem offenen Projekt gehören. Der Projektname wird dann unter dem Aufgabentitel angezeigt. Über **Projekt** unter **Details** der Aufgabe oder **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du die Zuordnung ändern oder entfernen. Deine Auswahl bleibt bestehen.

Auf der Projektseite werden die Aufgaben unter **Aufgaben** aufgeführt, offene zuerst. Auf dem Board steht, wie viele offen sind. Unter **Dokumente** findest du die Dateien und Links aus den Projektnachrichten sowie Dokumente und Notizen, die nach dem Projekt benannt sind oder sich darauf beziehen ([Dokumente](docs.md#on-people-and-projects)). Wenn du eine Aufgabe mit einem geteilten Projekt verknüpfst, werden dadurch keine weiteren Inhalte geteilt: Dein Team sieht weiterhin nur Inhalte aus geteilten Nachrichten.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen es ruhig geworden ist: Seit mindestens 10 Tagen gibt es nichts Neues, keine offene Aufgabe und kein Versprechen. Für höchstens drei Projekte fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, etwa „Sam das unterschriebene Bestellformular schicken“, verknüpft mit der Nachricht, die sie dazu heranzieht. Wenn kein klarer Schritt erkennbar ist, wird keine Aufgabe hinzugefügt. Wenn du einen Vorschlag verwirfst, wird dieses Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es sich um etwas handelt, worum du gebeten wurdest, etwa einen Plan oder Antworten, wird die Aufgabe als **Vorbereitet** markiert. Es wird nichts gesendet, bevor du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft werden. Auf der Projektseite, in der Liste und auf dem Board wird die Organisation mit einem Link angezeigt.

Wenn niemand eine Organisation ausgewählt hat, ordnet deine Machine anhand der Personen und Nachrichten im Projekt eine zu. Deine Kolleginnen und Kollegen werden dabei ausgeschlossen. Das passiert nur, wenn eindeutig eine Organisation auf der anderen Seite steht. Persönliche E-Mail-Adressen wie Gmail zählen nie, und Projekte mit mehreren Unternehmen bleiben ohne Organisation. Im Projektformular steht dann „Aus den Personen“.

Außerdem wartet deine Machine, bis du jemandem aus dieser Organisation geschrieben oder die Person getroffen hast. So wird einem Projekt nie die Organisation einer fremden Person zugeordnet, die dir geschrieben hat.

Bei einer weiteren Prüfung wird die Organisation mit dem Projektthema abgeglichen. Eine Organisation, die nur der Arbeitsplatz einer Person im Projekt ist, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird entfernt.

Deine Auswahl unter **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** werden Projekte einer Organisation zusammengeführt, mit **Abtrennen** werden sie wieder getrennt.

## Boards

Projekte einer Art werden in Phasen organisiert, zum Beispiel in einer Pipeline zur Bewertung. Über **⋯** auf einem Board findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Prüfungen fügen passende Projekte hinzu und ordnen sie einer Phase zu. Wenn deine Machine unsicher ist, steht auf dem Board „2 Projekte könnten hierher gehören“. Wähle **Hinzufügen** oder **Auslassen**. Markiere einzelne Projekte oder wähle **Alle auswählen**, um mehrere auf einmal zu bearbeiten. Wenn du es dir anders überlegst, kannst du gleich danach **Rückgängig** wählen. Wenn ein Projekt mehrere Gegenparteien umfasst, wird beim Hinzufügen daraus ein Projekt pro Gegenpartei.

Ein neues Board oder ein vorgeschlagenes Board, das du speicherst, durchsucht einmal deinen gesamten Nachrichtenverlauf. Dabei wird für jede passende Organisation ein Projekt erstellt und einer Phase zugeordnet. Währenddessen steht oben „Dein Verlauf wird durchsucht …“. Danach wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele auf dich warten. Bei einem Board nur für dich bleiben die gefundenen Projekte bei dir.

Über **Nachfassen…** im **⋯** eines Boards werden automatisch Nachfassnachrichten gesendet, wenn jemand nicht antwortet. Weitere Infos findest du unter [Nachfassen](follow-ups.md).

## Erledigt, wenn

Unter **Bearbeiten** kannst du bei jedem Projekt, egal ob mit oder ohne Board, über **Fertig, wenn** in einfachen Worten festlegen, woran sich der Abschluss erkennen lässt. Dazu gehört der Nachweis: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob dort auf dich verwiesen wird) oder **Ihre Nachricht**. Bei Verzeichnissen mit Partnern schlägt eine Prüfung eine passende Option vor.

Eine Prüfung verschiebt ein Projekt nur dann mit diesem Nachweis in die letzte Phase. Der Nachweis ist auf der Projektseite verknüpft. Projekte ohne Board werden stattdessen als erledigt markiert. Über **Rückgängig** im **⋯** unter „Letzte Änderungen“ machst du das rückgängig.

Wenn du **Fertig, wenn** später änderst und der Nachweis für ein erledigtes Projekt nicht mehr passt, wird es wieder geöffnet. Die zugehörige Aufgabe wird an die neue Bedingung angepasst. **Erledigt** oder **Gewonnen** kannst du weiterhin von Hand auswählen. Auf der Projektseite wird auch angezeigt, was den Abschluss verhindert, etwa keine Antwort seit mindestens 10 Tagen oder ein überfälliges Versprechen. Wenn noch keine Aufgabe dazu besteht, wird eine hinzugefügt. Die Prüfung findet an jedem Werktag statt, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Über **Pipeline** oben auf einem Board werden die Werte der offenen Projekte nach Phase zusammengerechnet. Außerdem wird anhand der Abschlussdaten angezeigt, welcher Wert voraussichtlich in den einzelnen Monaten abgeschlossen wird. Gewonnene, verlorene und ins Stocken geratene Projekte gelten nicht als offen. Der Wert der Projekte, die du diesen Monat gewonnen hast, wird separat angezeigt.

Die Werte werden in Euro angezeigt, es sei denn, deine Machine ist auf eine andere Währung eingestellt. Wenn du unter **Filter** einen **Inhaber** auswählst, werden nur deine Projekte gezählt.

## Board einer Teamkollegin oder eines Teamkollegen

Unter **Team** werden die Boards geteilter Teammitglieder neben deinen eigenen angezeigt. Boards mit den meisten deiner Projekte stehen zuerst. Oben steht, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt wird mit Datum angezeigt, was zuletzt passiert ist: die neueste Zeile, die mit dem Team geteilt wurde, oder, falls dieser später erfolgte, der letzte Phasenwechsel. Auf einem Board mit Projekten von mehreren Teammitgliedern steht am Ende der Zeile, von wem sie stammt („von Ada“).

Auf dem Board eines Teammitglieds können weniger Projekte stehen, als diese Person selbst sieht. Ein Projekt, das sie privat hält oder das eine private Unterhaltung enthält, verlässt ihre Machine nie. Personen, die für sie als privat markiert sind, werden nicht in geteilte Projekte aufgenommen. Auf deinem eigenen Board steht oben „Mit dem Team geteilt“ und wie viele Projekte bei dir bleiben. Diese Projekte sind mit einem Schloss markiert.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, welche Projekte auf einem geteilten Board und in der Team-Projektliste angezeigt werden. „Meine“ zeigt Projekte, an denen du beteiligt bist: mit einem Thread darin, als Inhaber des Projekts oder mit einer eigenen Aufgabe dazu. „Wartet auf mich“ zeigt Projekte, bei denen du am Zug bist: mit einer offenen Aufgabe für dich oder einem Thread, in dem die neueste Nachricht an dich gerichtet ist.

Jedes Projekt wird wie auf dem Board der Inhaberin oder des Inhabers angezeigt und bleibt in derselben Reihenfolge: Organisation, Zeit seit der neuesten geteilten Zeile, nächster Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder Grund aus einer Nachricht, die bei der Person bleibt, wird nicht angezeigt. Der Rest einer Phase wird unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird bei einem Projekt, dessen Name mit dem Boardnamen beginnt, der Boardname weggelassen. „Verzeichnisse: Acme“ wird auf dem Board „Verzeichnisse“ als „Acme“ angezeigt.
