---
title: Der Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, die sich selbst auf dem neuesten Stand halten.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade passiert. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du Kontakt hast, mit einer Zusammenfassung und einem Verlauf für jede Person.
- [Organisationen](organizations.md): die Unternehmen, für die sie arbeiten, mit den zugehörigen Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, wie Deals in einem CRM.

Deine eigenen Änderungen erscheinen sofort. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details werden innerhalb von 30 Minuten angezeigt.

## Zurück zum Ausgangspunkt

Die Seite einer Person, Organisation, eines Projekts oder Versprechens hat genau einen Zurück-Link, sowohl am Computer als auch auf dem Handy. Er führt zurück zum Tab, über den du die Seite geöffnet hast, zum Beispiel „**Posteingang**“, „**Aufgaben**“ oder „Kalender“, oder zur entsprechenden Liste, zum Beispiel „‹ Personen“.

„**‹ Posteingang**“ bringt dich zurück zum gleichen Filter, zur geöffneten Unterhaltung und zur gleichen Stelle in der Liste. Mit der Zurück-Funktion deines Browsers kommst du genauso zurück.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekte durchsucht deinen ganzen Graph. Die Einträge der aktuellen Seite erscheinen zuerst, der Rest unter „**Anderswo in deinem Graph**“.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel „**Heute 4 Personen aktualisiert**“. Tippe darauf, um zu sehen, wer und was sich geändert hat. Wenn du einen Namen antippst, öffnet sich die Seite mit dem geöffneten Bereich „**Letzte Änderungen**“. Ein kleiner Punkt kennzeichnet jede Zeile und jede Kachel auf einem Board, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine, ab Mitternacht.

## Filtern und sortieren

„**Filtern**“ neben den Tabs grenzt die Liste ein. Jede Liste hat eigene Filter. Personen: Nähe, letzter Kontakt, Organisation, Inhaber, Tag und „**Hat ein offenes Projekt**“. Organisationen: Branche, Fachgebiet, Größe, Land, letzter Kontakt, Inhaber, Tag und „**Hat ein offenes Projekt**“. Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und „**Keine Antwort seit 10+ Tagen**“.

Die ausgewählten Filter erscheinen über der Liste, zusammen mit „**Entfernen**“. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter als Blatt geöffnet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen zusätzlich nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, „**Wert**“ und „**Abschlussdatum**“ sortieren. Mit „**CSV herunterladen**“ unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit „**Speichern**“ oder Enter wird die Änderung übernommen, mit „**Abbrechen**“ oder Escape verworfen und mit „**Entfernen**“ wird der Wert gelöscht.

„**Felder verwalten**“ (oder „**Feld hinzufügen**“, wenn noch keine Felder vorhanden sind) fügt Felder für alle Einträge dieser Art hinzu oder entfernt sie. Mit „Neues Feld“ fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit „**+ Tag**“ fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit „×“ entfernst du ihn wieder. Tags werden in den Listen angezeigt. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Über „**Filtern**“ kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person erscheint unter „Kontakt“ mit einem Hinweis auf die Quelle: Google-Kontakt, Geburtstag in Google Calendar (die Routine „Geburtstage“ speichert ihn für enge Kontakte), Facebook-Import, deine Notizen oder deine eigene Angabe. Mit „**Bearbeiten**“ kannst du den Geburtstag festlegen oder korrigieren: Monat und Tag sowie das Jahr, wenn du es kennst. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit „**Entfernen**“ löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn unter „Felder“ mit „**Geburtstag hinzufügen**“ ergänzen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist privat und wird nie mit deinem Team geteilt, auch nicht bei einem geteilten Eintrag.

## Tabelle importieren

Mit „**CSV importieren…**“ unter dem Sortiermenü bei Personen, Organisationen oder Projekte kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine errät anhand der Überschriften und Inhalte, wofür die Spalten gedacht sind. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, überprüft es die Zuordnung ebenfalls und nennt kurz den Grund, wenn es unsicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Überprüfe die Korrekturen. Unter „**Prüfen**“ werden sie vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ entspricht 12000), mehrere Tags in einer Zelle, unterschiedlich geschriebene Phasen und doppelte Zeilen. Entferne das Häkchen bei einer Art von Korrektur oder einer Zeile, wenn sie unverändert bleiben soll.
3. Überprüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem bestehenden Eintrag in deinem Graph entspricht oder übersprungen wird, samt Begründung. Personen werden anhand der E-Mail-Adresse abgeglichen (oder, wenn keine vorhanden ist, anhand von Name und Organisation), Organisationen anhand der Website oder des Namens und Projekte anhand des Namens.
4. Mit „**Importieren**“ werden neue Einträge hinzugefügt und bestehende ergänzt. Leere Zellen ändern nichts.

Mit „**Rückgängig**“ direkt nach dem Import oder mit „**Letzten Import rückgängig machen**“ unter dem Sortiermenü kannst du den letzten Import rückgängig machen, solange die Einträge seitdem nicht geändert wurden. Würde dadurch eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn unter „Bei dir“ auf der jeweiligen Seite. Standardmäßig bist du der Inhaber, du kannst aber auch jemanden aus deiner Work Fleet auswählen. Mit „**Inhaber**“ unter „**Filtern**“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im jeweiligen Verlauf.

## Team

Unter „**Team**“ neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Über „**Filtern**“ kannst du nach der Person filtern, die den Eintrag geteilt hat, nach einer Organisation (Personen) oder nach dem Status (Projekte). Was du dort hinzufügst, gehört dir.

Arbeit mit Kunden wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Die Einträge deiner Teammitglieder werden auch dir angezeigt. Bei jeder Unterhaltung steht „**Team**“ oder „**Nur du**“. Weitere Infos findest du unter [Team Graph](team-graph.md).

Unter „**Verlauf**“ eines Eintrags kannst du mit „**Team**“ geteilte Nachrichten zu deinen eigenen hinzufügen. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die verkürzte Liste „**über**“ oder tippe darauf, um alle Personen zu sehen, die den Eintrag geteilt haben.
