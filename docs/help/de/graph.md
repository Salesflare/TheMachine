---
title: Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, immer auf dem neuesten Stand.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem zeitlichen Verlauf.
- [Organisationen](organizations.md): die Unternehmen, bei denen sie arbeiten, mit den dazugehörigen Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und recherchierte Details erscheinen innerhalb von 30 Minuten.

## Zurück zu deiner vorherigen Ansicht

Am Computer hat eine Seite, die du von anderswo geöffnet hast, zum Beispiel über einen Namen in einer Unterhaltung im Posteingang, oben links den Eintrag **‹ Posteingang** (oder **‹ Aufgaben**, **‹ Kalender**). Damit kehrst du an dieselbe Stelle zurück: zum selben Filter, mit weiterhin geöffneter Unterhaltung und derselben Liste. Mit der Zurück-Funktion deines Browsers und der Zurück-Taste deiner Maus gelangst du ebenfalls dorthin.

Eine Seite, die du direkt im Graph öffnest, zeigt stattdessen den Pfad innerhalb des Graph an. Auf dem Handy verwendest du **‹ Personen** oder die Zurück-Funktion deines Handys.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, bei wem sich was geändert hat. Wenn du einen Namen öffnest, wird die Seite mit geöffneten **Letzte Änderungen** angezeigt. Ein kleiner Punkt markiert jede Zeile und jede Board-Kachel, die heute geändert wurde. Gezählt werden nur Änderungen, die deine Machine seit Mitternacht vorgenommen hat.

## Filtern und sortieren

Mit **Filtern** neben den Tabs kannst du die Liste eingrenzen. Jede Liste hat eigene Filter. Personen: Nähe, letzter Kontakt, Organisation, Inhaber, Tag und **Hat ein offenes Projekt**. Organisationen: Branche, Fachgebiet, Größe, Land, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**. Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Die ausgewählten Filter werden über der Liste angezeigt, zusammen mit **Entfernen**. Bei Projekten gilt derselbe Filter für Liste und Board. Auf dem Handy werden die Filter als Blatt geöffnet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen außerdem nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste übernimmst du ihn, mit **Abbrechen** oder Escape verwirfst du ihn, und mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** (oder **Feld hinzufügen**, wenn es noch keine Felder gibt) kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Mit **Neues Feld** fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du ihn wieder. Tags erscheinen in den Listen. Auf dem Handy werden die Tags einer Person auf ihrer Seite angezeigt. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Quelle: ihr Google-Kontakt, ein Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für enge Kontakte), ein Facebook-Import, deine Notizen oder du selbst. Mit **Bearbeiten** kannst du den Geburtstag festlegen oder korrigieren: Monat und Tag sowie, falls bekannt, das Jahr. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen Quellen und bleibt bestehen. Mit **Entfernen** löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn über **Geburtstag hinzufügen** unter „Felder“ hinzufügen. Die Routine „Geburtstage“ liest denselben Geburtstag aus, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich: Er wird niemals mit deinem Team geteilt, auch nicht bei einem geteilten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine ordnet sie anhand der Überschriften und Inhalte zu. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Zuordnung ebenfalls und nennt kurz den Grund, wenn es unsicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht auslesen ließen.
2. Überprüfe die Korrekturen. Unter **Prüfen** werden sie vorher und nachher angezeigt: zusätzliche Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format ("€12k" entspricht 12000), mehrere Tags in einer Zelle, eine anders geschriebene Phase und doppelte Zeilen. Deaktiviere eine Korrekturart oder eine Zeile, um sie unverändert zu lassen.
3. Überprüfe die Vorschau. Jede Zeile ist neu, stimmt mit einem bereits in deinem Graph vorhandenen Eintrag überein oder wird übersprungen. Der Grund wird jeweils angezeigt. Eine Person wird anhand der E-Mail-Adresse zugeordnet, andernfalls anhand des Namens und der Organisation. Eine Organisation wird anhand der Website oder des Namens zugeordnet, ein Projekt anhand des Namens.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt übereinstimmende Einträge. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt danach oder mit **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, sofern die betroffenen Einträge seitdem nicht geändert wurden. Würde dadurch eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Auf der jeweiligen Seite findest du ihn unter „Bei dir“ bei **Inhaber**. Standardmäßig bist du das, aber du kannst auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im zeitlichen Verlauf.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du die Einträge danach eingrenzen, wer sie geteilt hat, nach Organisation (bei Personen) oder Status (bei Projekten). Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Ihre Kundenarbeit wird auch auf deiner Machine angezeigt. In jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).
