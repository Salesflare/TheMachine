---
title: Der Graph
area: graph
summary: Die Menschen, Organisationen und Projekte in deinen Nachrichten, die sich selbst auf dem neuesten Stand halten.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, in denen sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und recherchierte Details erscheinen innerhalb von 30 Minuten.

## Zurück dorthin, wo du warst

Auf der Seite einer Person, Organisation, eines Projekts oder Versprechens gibt es genau einen Zurück-Link, am Computer genauso wie am Handy. Er führt zum Tab, von dem aus du die Seite geöffnet hast, etwa „**Posteingang**“, „**Aufgaben**“ oder „Kalender“, oder andernfalls zur zugehörigen Liste, etwa „**‹ Personen**“.

„**‹ Posteingang**“ bringt dich zurück zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste. Über die Zurück-Funktion deines Browsers kommst du ebenfalls dorthin.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekte durchsucht deinen gesamten Graph. Die Einträge auf der jeweiligen Seite erscheinen zuerst, der Rest unter „**Anderswo in deinem Graph**“.

Du kannst auch in deinen eigenen Worten beschreiben, wonach du suchst: *Softwaregründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn es keine Einträge mit diesem Namen gibt, drücke die Eingabetaste oder wähle „**Personen filtern nach „…“**“. Deine Machine richtet dann die Filter für dich ein. Sie erscheinen wie alle anderen Filter über der Liste, damit du siehst, was deine Machine verstanden hat.

Was sich nicht filtern lässt oder wozu es in deinem Graph keine passenden Einträge gibt, wird in einer Zeile angezeigt. Der Rest wird angewendet. Eine neue Beschreibung ersetzt deine bisherigen Filter. Unter „**Team**“ und ohne ein Modell dient das Feld nur der Suche.

Dein Modell erhält deinen Satz und die Filterwerte, die du hast, etwa Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte in der Liste.

## Heute aktualisiert

Eine unauffällige Zeile über jeder Liste zeigt, was deine Machine heute aktualisiert hat, etwa „**Heute 4 Personen aktualisiert**“. Tippe darauf, um zu sehen, was sich geändert hat und bei wem. Wenn du einen Namen auswählst, öffnet sich die zugehörige Seite mit geöffneten „**Letzte Änderungen**“. Ein kleiner Punkt markiert jede Zeile und Board-Kachel, die heute geändert wurde. Gezählt werden nur Änderungen deiner eigenen Machine, ab Mitternacht.

## Filtern und sortieren

Mit „**Filtern**“ neben den Tabs kannst du die Liste eingrenzen. Jede Liste hat eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und „**Hat ein offenes Projekt**“.
- Organisationen: Branche, Spezialgebiet, was die Organisation für dich ist, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und „**Hat ein offenes Projekt**“.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und „**Keine Antwort seit 10+ Tagen**“.

„**Jobtitel**“, „**Was die Person für dich ist**“ und „**Stadt**“ können mehrere durch Kommas getrennte Begriffe enthalten, etwa *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Auch Land und Stadt werden von der Organisation übernommen, wenn die eigenen Angaben fehlen. Für „**In Kontakt seit**“ und „**Kein Kontakt seit**“ gibst du ein Datum an.

Die ausgewählten Filter erscheinen über der Liste. Tippe auf einen Filter, um ihn zu ändern, auf „**×**“, um ihn zu entfernen, oder auf „**Entfernen**“, um alle zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter als Sheet geöffnet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt sowie Namen sortieren. Organisationen lassen sich zusätzlich nach Größe sortieren. Projekte lassen sich nach letzter Aktivität, Name, Phase, „**Wert**“ und „**Abschlussdatum**“ sortieren. Mit „**CSV herunterladen**“ unter dem Sortiermenü speicherst du den aktuellen Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit „**Speichern**“ oder der Eingabetaste übernimmst du die Änderung, mit „**Abbrechen**“ oder Escape verwirfst du sie, mit „**Entfernen**“ leerst du das Feld.

Mit „**Felder verwalten**“ (oder „**Feld hinzufügen**“, wenn es noch keine Felder gibt) fügst du Felder für alle Einträge dieser Art hinzu oder entfernst sie. Mit „Neues Feld“ fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit „**+ Tag**“ fügst du einen Tag hinzu, etwa VIP oder Partner. Mit „**×**“ entfernst du ihn. Tags werden in den Listen angezeigt. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Über „**Filtern**“ kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter Kontakt angezeigt, zusammen mit der Quelle: ihr Google-Kontakt, ein Geburtstag in Google Kalender (die Routine für Geburtstage speichert ihn für enge Kontakte), ein Facebook-Import, deine Notizen oder du selbst. Mit „**Bearbeiten**“ kannst du ihn festlegen oder korrigieren: Monat und Tag sowie das Jahr, wenn du es weißt. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt bestehen. Mit „**Entfernen**“ löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn zwei Quellen unterschiedliche Tage angeben, können beide samt Quelle angezeigt werden. Wähle dann den richtigen aus. Gibt es noch keinen Geburtstag, kannst du ihn unter Felder mit „**Geburtstag hinzufügen**“ eintragen. Die Routine für Geburtstage liest denselben Geburtstag aus, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich: Er wird niemals mit deinem Team geteilt, auch nicht bei einem gemeinsamen Eintrag.

## Tabelle importieren

Mit „**CSV importieren…**“ unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine ordnet sie anhand der Überschriften und Inhalte zu. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Zuordnung ebenfalls und nennt kurz den Grund, wenn es unsicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht auslesen ließen.
2. Überprüfe die Korrekturen. Unter „**Prüfen**“ werden sie vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ entspricht 12000), mehrere Tags in einer Zelle, anders geschriebene Phasen und doppelte Zeilen. Entferne das Häkchen bei einer Art von Korrektur oder einer Zeile, wenn du sie unverändert lassen möchtest.
3. Überprüfe die Vorschau. Jede Zeile ist neu, stimmt mit einem Eintrag in deinem Graph überein oder wird übersprungen. Der Grund wird jeweils angezeigt. Eine Person wird anhand ihrer E-Mail-Adresse zugeordnet, andernfalls anhand von Name und Organisation. Eine Organisation wird anhand ihrer Website oder ihres Namens zugeordnet, ein Projekt anhand seines Namens.
4. Mit „**Importieren**“ fügst du neue Einträge hinzu und ergänzt die passenden vorhandenen Einträge. Eine leere Zelle ändert nichts.

Mit „**Rückgängig**“ direkt nach dem Import oder „**Letzten Import rückgängig machen**“ unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betreffenden Einträge seither nicht geändert wurden. Würde dabei eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn unter „Mit dir“ auf der jeweiligen Seite. Standardmäßig bist du der Inhaber, aber du kannst jemanden aus deiner Work Fleet auswählen. Mit „**Inhaber**“ unter „Filtern“ kannst du nur deine eigenen Einträge anzeigen. Jede Änderung erscheint im Verlauf.

## Team

Unter „**Team**“ neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit „**Filtern**“ kannst du nach der Person filtern, die etwas geteilt hat, nach einer Organisation bei Personen oder nach dem Status bei Projekten. Was du dort hinzufügst, gehört dir.

Die Arbeit mit Kunden wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Einträge deiner Teammitglieder werden auch auf deiner Machine angezeigt. In jedem Thread steht „**Team**“ oder „**Nur du**“. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter „**Verlauf**“ eines Eintrags fügst du mit „**Team**“ geteilte Nachrichten zu deinen eigenen hinzu. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die gekürzte Liste unter „**via**“ oder tippe darauf, um zu sehen, wer den Eintrag geteilt hat.
