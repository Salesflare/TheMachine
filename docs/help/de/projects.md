---
title: Projekte
area: graph
summary: Was gerade läuft: Projekte, die in deinen Nachrichten gefunden oder von Hand hinzugefügt wurden, auf Boards mit Phasen wie Deals in einem CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 8a8e10b9688ac34c
---
Deine Machine benennt Projekte nach dem Inhalt deiner Nachrichten. Nachrichten, die dazugehören könnten, werden als „wahrscheinlich Teil davon“ angezeigt. Benennst du ein Projekt auf seiner Seite nach einem anderen Projekt, werden beide zusammengeführt. **Bearbeiten** weist dich stattdessen darauf hin, dass dieser Name bereits vergeben ist. Oder verwalte Projekte von Hand, wie Deals in einem CRM.

## Ein Projekt hinzufügen

**Neues Projekt** oben auf einem Board, **+ Hinzufügen** unter einer Phase, **Neues Projekt** oben in der Liste, **+** in der oberen Leiste auf dem Handy oder auf der Seite einer Person oder Organisation.

Gib einen Namen, ein Board und eine Phase an. Oder wähle **+ Neues Board**: Benenne es, prüfe die von The Machine vorgeschlagenen Phasen, entferne eine oder füge eigene hinzu. Beim Speichern kommt das Projekt in die erste Phase. Füge eine Organisation hinzu (durchsuche deinen Graph oder wähle **Hinzufügen**, um eine neue anzulegen), einen Wert, ein voraussichtliches Abschlussdatum, Personen und Notizen. Projekte in deinem Graph mit einem ähnlichen Namen werden zuerst angezeigt.

## Ein Projekt bearbeiten, gewinnen oder verlieren

- **Bearbeiten** auf der Projektseite oder **Bearbeiten** im **⋯** des Projekts auf dem Board (oder drücke E) ändert alle oben genannten Angaben. **Speichern** wird aktiviert, sobald du etwas änderst. Bei einem Projekt ohne Board findest du auf der Seite **Auf ein Board setzen**. Wenn es noch keine Boards gibt, wird ein neues erstellt.
- Bei einem Deal kannst du **Gewonnen** oder **Verloren** wählen und den Grund angeben. Das geht bei einem Projekt mit Wert oder voraussichtlichem Abschlussdatum oder auf einem Board, auf dem mindestens ein solches Projekt liegt. Gewonnene Projekte kommen in die letzte Phase des Boards, verlorene in „Ins Stocken geraten“ oder „Abgelehnt“. Andere Projekte enden mit **Erledigt**. Mit **Wieder öffnen** machst du das rückgängig.
- **Archivieren** entfernt das Projekt vom Board und aus den Listen. Eine neue Nachricht dazu holt es zurück.
- **Löschen** entfernt es endgültig. Nachrichten und Personen bleiben erhalten.

## Beschreibung

Ein oder zwei Sätze unter dem Projektnamen: worum es geht und wie der Stand ist. Deine Machine erstellt die Beschreibung anhand der Nachrichten, Aufgaben, Versprechen, Fakten und Phase des Projekts und aktualisiert sie, wenn sich etwas ändert, etwa durch eine neue Nachricht, einen Phasenwechsel oder einen Gewinn oder Verlust. Gibt es noch nichts Konkretes zu sagen, wird keine Beschreibung angezeigt.

Ändere sie unter **Beschreibung** in **Bearbeiten** beim Projekt. Danach gehört sie dir: „Von dir bearbeitet“. Deine Machine lässt sie dann unverändert. Mit **Aktuell halten** darunter oder in **Bearbeiten** gibst du sie wieder ab. Wenn du sie leer speicherst, wird keine Beschreibung angezeigt.

Bei einem geteilten Work-Projekt sieht dein Team die Beschreibung nur, wenn alles, worauf sie beruht, auch mit dem Team geteilt wurde. Deine eigenen Änderungen bleiben für dich sichtbar.

## Ein Projekt verschieben

Zieh es an eine beliebige Stelle in die Spalte einer anderen Phase, auch weit unten in einer langen Spalte. Wenn du dich am Rand eines Boards befindest, das seitlich scrollt, scrollt das Board mit. Auf dem Handy oder mit der Tastatur wählst du **⋯** und dann **Verschieben nach**. Deine Verschiebung bleibt bestehen, bis eine neuere Nachricht das Projekt verschiebt.

Mit **Phasen** oben auf einem Board kannst du auswählen, welche Phasen angezeigt werden. Die Auswahl gilt nur für dieses Board. Mit **Entfernen** werden wieder alle angezeigt.

„4 ohne Antwort seit über 10 Tagen“ unter einer Phase: Tippe darauf, um nur diese Projekte auf dem Board und in der Liste anzuzeigen. Tippe erneut, um alle anzuzeigen.

Jede Karte zeigt den nächsten Schritt, den Grund für die Verschiebung samt Datum und in der Ecke, wie lange dein letzter Kontakt her ist, zum Beispiel „3d“ oder „heute“. Beginnt ein Name wie viele andere, etwa „Verkauf: Acme“, wobei Acme die Organisation ist, wird nur „Acme“ angezeigt.

## Ein Projekt aufteilen

Wenn ein Projekt mehr als eine Sache umfasst, kannst du mit **Aufteilen…** im **⋯** deine Machine um zwei bis vier neue Projekte bitten. Für jedes gibt es einen Namen, eine kurze Beschreibung und eine Zuordnung der Threads, Aufgaben und Personen. Zunächst ändert sich nichts: Benenne die Projekte um, verschiebe Elemente in andere Teile, lass sie im Projekt oder entferne sie daraus. Bestätige dann.

Die neuen Projekte liegen auf demselben Board und in derselben Phase wie das ursprüngliche Projekt und werden mit denselben Personen geteilt, niemals mit mehr. Auf der Seite steht danach, in welche Projekte es aufgeteilt wurde. Mit **Rückgängig** machst du die Aufteilung rückgängig.

## Ein Projekt pro Arbeitsbereich

Ein Projekt umfasst eine Arbeit mit denselben Personen oder einem gemeinsamen Ziel, zum Beispiel einen Deal mit Partner und Kunde oder eine Veranstaltung. Dieselbe Art von Nachricht an viele einzelne Personen, etwa Einladungen, Angebote oder Bewerber, ist kein einzelnes Projekt. Jede Person, die antwortet, erhält ein eigenes Projekt. Nachrichten, auf die niemand antwortet, kommen nicht in Projekte.

Deine Machine ordnet eine neue Unterhaltung keinem Projekt zu, in dem bereits mehrere voneinander unabhängige Kontakte stehen, die sie nicht gemeinsam haben. Wenn eine Prüfung für eine Mail oder einen Slack-Thread ein neues Projekt vorschlägt, der Thread aber bereits zu einem Projekt auf einem Board gehört, bleibt er dort: eine Unterhaltung, eine Karte. Deine eigenen Entscheidungen gelten immer.

Wenn ein Projekt bereits viele voneinander unabhängige Kontakte umfasst, steht das auf der Projektseite, zum Beispiel „Enthält 40 einzelne Kontakte, 35 davon haben nie geantwortet“. Mit **Aufteilen…** wird dort ein Projekt pro Kontakt vorgeschlagen, der geantwortet hat. Es wird dem eigenen Projekt des Kontakts hinzugefügt, sofern es eines gibt. Nachrichten ohne Antwort werden entfernt. Es wird nichts gelöscht, und mit **Rückgängig** stellst du den vorherigen Stand wieder her. Mit **Als einen Kontakt behalten** bleibt alles wie bisher.

## Aufgaben eines Projekts

Eine Aufgabe kann zu einem Projekt gehören. Deine Machine ordnet sie einem Projekt zu, wenn der Thread oder die Personen, um die es geht, zu einem einzelnen offenen Projekt gehören. Der Projektname steht dann unter dem Aufgabentitel. Mit **Projekt** unter **Details** der Aufgabe oder **Einem Projekt zuordnen** im Befehlsmenü (Ctrl K) kannst du das ändern oder die Zuordnung entfernen. Deine Auswahl bleibt bestehen.

Auf der Projektseite stehen die Aufgaben unter **Aufgaben**, offene zuerst. Auf dem Board wird angezeigt, wie viele offen sind. Unter **Dokumente** stehen die Dokumente, auf die in den Nachrichten des Projekts verlinkt wird oder die den Projektnamen tragen ([Dokumente](docs.md#on-people-and-projects)). Verknüpfst du eine Aufgabe mit einem geteilten Projekt, wird dadurch nichts Weiteres geteilt. Dein Team sieht weiterhin nur Inhalte aus geteilten Nachrichten.

Einmal pro Woche sucht deine Machine nach Projekten, bei denen es ruhig geworden ist: seit mindestens 10 Tagen nichts Neues, keine offene Aufgabe und kein offenes Versprechen. Für höchstens drei davon fügt sie eine Aufgabe mit einem konkreten nächsten Schritt hinzu, etwa „Sam das unterschriebene Bestellformular schicken“, verknüpft mit der Nachricht, aus der sie den Schritt abgeleitet hat. Ist kein klarer Schritt erkennbar, wird keiner hinzugefügt. Wenn du einen Vorschlag verwirfst, wird dieses Projekt vier Wochen lang nicht erneut vorgeschlagen.

Wenn es sich um etwas handelt, worum sie dich schriftlich gebeten haben, etwa einen Plan oder Antworten, kommt die Aufgabe **Vorbereitet**. Es wird nichts gesendet, bevor du es freigibst. Alles andere, etwa eine Entscheidung oder etwas, das du persönlich erledigst, bleibt dir überlassen.

## Die Organisation eines Projekts

Jedes Projekt kann mit einer Organisation verknüpft werden. Sie wird auf der Projektseite, in der Liste und auf dem Board mit einem Link angezeigt.

Wenn niemand eine Organisation ausgewählt hat, ordnet deine Machine anhand der Personen und Nachrichten des Projekts eine zu. Deine Kolleginnen und Kollegen lässt sie dabei außen vor. Das geschieht nur, wenn eindeutig eine Organisation die Gegenseite ist: private E-Mail-Adressen wie Gmail zählen nie, und bei Projekten mit mehreren Unternehmen wird keine Organisation zugeordnet. Im Projektformular steht dann „Aus den Personen“.

Außerdem wartet sie, bis du jemandem in dieser Organisation geschrieben oder die Person getroffen hast. Eine Nachricht von einer unbekannten Person ordnet einem Projekt also nie deren Organisation zu.

Bei einer weiteren Prüfung wird die Organisation mit dem Thema des Projekts abgeglichen. Gehört sie nur zum Arbeitsplatz einer Person im Projekt, etwa der Arbeitgeber eines Freundes bei einem Konzert, wird sie entfernt.

Deine Auswahl unter **Bearbeiten** bleibt immer bestehen, auch wenn du die Organisation entfernst. Mit **Gleiche Organisation wie…** werden die Projekte einer Organisation verschoben, mit **Abtrennen** kommen sie zurück.

## Boards

Projekte derselben Art werden in Phasen organisiert, etwa in einer Pipeline für Bewertungen. Über **⋯** auf einem Board findest du **Board bearbeiten** (Name, Phasen und zugehörige Projekte), **Auf diesem Board öffnen** und **Neues Board**.

Bei Prüfungen werden passende Projekte hinzugefügt und einer Phase zugeordnet. Wenn deine Machine unsicher ist, zeigt das Board „2 Projekte könnten hierher gehören“: **Hinzufügen** oder **Auslassen**. Wähle einige aus oder **Alle auswählen**, um sie auf einmal zu bearbeiten. Direkt danach kannst du mit **Rückgängig** deine Auswahl ändern. Ein Projekt mit mehreren Gegenparteien wird beim Hinzufügen in ein Projekt pro Gegenpartei aufgeteilt.

Ein neues Board oder ein vorgeschlagenes Board, das du speicherst, durchsucht einmal deinen gesamten Verlauf. Es erstellt für jede passende Organisation ein Projekt und ordnet es einer Phase zu. Währenddessen steht in der Kopfzeile „Dein Verlauf wird durchsucht …“. Danach wird angezeigt, wie viele Projekte hinzugefügt wurden und wie viele auf dich warten. Was ein Nur-für-dich-Board findet, bleibt für dich sichtbar.

Mit **Nachfassen…** im **⋯** eines Boards werden Nachrichten automatisch nachverfolgt, wenn jemand nicht antwortet. Weitere Informationen findest du unter [Nachfassnachrichten](follow-ups.md).

## Erledigt, wenn

Mit **Fertig, wenn** unter **Bearbeiten** bei einem beliebigen Projekt, mit oder ohne Board, kannst du in einfachen Worten angeben, wann es abgeschlossen ist und woran das zu erkennen ist: **Eine Live-Seite** (The Machine öffnet den Link aus der Nachricht und prüft, ob dort auf dich verlinkt wird) oder **Ihre Nachricht**. Bei Verzeichniseinträgen schlagen Prüfungen eine passende Option vor.

Eine Prüfung verschiebt ein Projekt nur dann in die letzte Phase, wenn der Nachweis vorliegt und auf der Projektseite verlinkt ist. Ein Projekt ohne Board wird stattdessen als erledigt markiert. Mit **Rückgängig** im **⋯** unter „Letzte Änderungen“ kannst du das rückgängig machen.

Änderst du später **Fertig, wenn** und der Nachweis eines erledigten Projekts nicht mehr passt, wird es wieder geöffnet. Die zugehörige Aufgabe folgt der neuen Bedingung. **Erledigt** oder **Gewonnen** kannst du weiterhin von Hand festlegen. Auf der Seite wird auch angezeigt, was das Projekt aufhält, etwa keine Antwort seit über 10 Tagen oder ein überfälliges Versprechen. Wenn es noch keine Aufgabe dazu gibt, wird eine hinzugefügt. Die Prüfung erfolgt an jedem Arbeitstag, auch wenn keine neuen Nachrichten eingegangen sind. Ohne dich wird nichts gesendet.

## Pipeline

Mit **Pipeline** oben auf einem Board wird der Gesamtwert der offenen Projekte pro Phase angezeigt. Außerdem siehst du, welcher Wert voraussichtlich in welchem Monat abgeschlossen wird, basierend auf den Abschlussdaten. Gewonnene, verlorene und ins Stocken geratene Projekte sind nicht offen. Was du diesen Monat gewonnen hast, wird separat angezeigt.

Werte werden in Euro angegeben, sofern deine Machine nicht auf eine andere Währung eingestellt ist. Mit **Inhaber** unter „Filter“ werden nur deine Projekte gezählt.

## Das Board eines Teammitglieds

Unter **Team** werden die Boards angezeigt, die deine Teammitglieder mit dir teilen. Boards mit den meisten deiner Projekte stehen zuerst. In der Kopfzeile siehst du, wem das Board gehört und mit wem es geteilt wird: mit dem ganzen Team („Adas Board, mit dem Team geteilt“) oder nur mit den ausgewählten Teammitgliedern („Ada hat dieses Board mit dir geteilt“).

Bei jedem Projekt steht, was zuletzt passiert ist, samt Datum: die neueste mit dem Team geteilte Zeile oder, falls später, die letzte Verschiebung. Auf einem Board mit Projekten mehrerer Teammitglieder endet diese Zeile mit dem Namen der zuständigen Person, etwa „von Ada“.

Auf dem Board eines Teammitglieds können weniger Projekte zu sehen sein als bei der Person selbst: Ein Projekt, das sie privat hält oder in dem es eine private Unterhaltung gibt, verlässt ihre Machine nie. Personen, die für sie als privat gelten, erscheinen nicht in den Projekten, die geteilt werden. Auf deinem eigenen Board steht in der Kopfzeile „Mit dem Team geteilt“ und wie viele Projekte nur für dich sichtbar sind. Diese Projekte sind mit einem Schloss gekennzeichnet.

Mit **Meine**, **Wartet auf mich** und **Alle** legst du fest, was auf einem geteilten Board und in der Team-Projektliste angezeigt wird. „Meine“ zeigt Projekte, an denen du beteiligt bist: über einen Thread, als Inhaber des Projekts oder mit einer eigenen Aufgabe dazu. „Wartet auf mich“ zeigt, worauf du reagieren musst: eine offene Aufgabe zum Projekt oder einen Thread, in dem die neueste Nachricht an dich gerichtet ist.

Jedes Projekt wird so angezeigt wie auf dem Board seines Inhabers und in derselben Reihenfolge: Organisation, Zeit seit der neuesten geteilten Zeile, nächster Schritt und „Keine Antwort seit N Tagen“. Ein nächster Schritt oder ein Grund aus einer Nachricht, die nur für den Inhaber sichtbar ist, wird nicht angezeigt. Der Rest einer Phase wird unter **N weitere anzeigen** eingeklappt. Nichts davon ändert, was geteilt wird.

Auf jedem Board wird bei einem Projekt, dessen Name mit dem Namen des Boards beginnt, der Boardname weggelassen. Auf „Listings“ wird „Listings: Acme“ also als „Acme“ angezeigt.
