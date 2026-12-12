---
title: Der Graph
area: graph
summary: Die Personen, Organisationen und Projekte aus deinen Nachrichten, immer aktuell.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
Deine Machine erstellt aus deinen Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Zeitverlauf.
- [Organisationen](organizations.md): die Unternehmen, bei denen sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Zeitverläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück, wo du warst

Auf der Seite einer Person gibt es auf Computer und Handy denselben Zurück-Link: **‹ Posteingang**, wenn du die Seite aus einer Unterhaltung im Posteingang geöffnet hast, oder **‹ Personen**, um zur Personenliste zu gelangen.

Mit **‹ Posteingang** kehrst du zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste zurück. Die Zurück-Funktion deines Browsers macht dasselbe. Auch andere Graph-Einträge können zurück zum Tab führen, von dem aus du sie geöffnet hast, zum Beispiel **‹ Aufgaben** oder **‹ Kalender**.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, wer und was sich geändert hat. Wenn du einen Namen auswählst, öffnet sich die zugehörige Seite mit geöffneten **Letzte Änderungen**. Ein kleiner Punkt kennzeichnet jede Zeile und jede Kachel auf einem Board, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs grenzt du die Liste ein. Jede Liste hat eigene Filter. Personen: Nähe, letzter Kontakt, Organisation, Inhaber, Tag und **Hat ein offenes Projekt**. Organisationen: Branche, Spezialgebiet, Größe, Land, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**. Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Die ausgewählten Filter werden über der Liste angezeigt, zusammen mit **Entfernen**. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter in einem Fenster geöffnet.

Über das Sortiermenü sortierst du die Liste. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen außerdem nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste wird er übernommen, mit **Abbrechen** oder Escape werden die Änderungen verworfen, mit **Entfernen** wird das Feld geleert.

Mit **Felder verwalten** (oder **Feld hinzufügen**, wenn es noch keine Felder gibt) fügst du Felder für alle Einträge dieser Art hinzu oder entfernst sie. Mit **Neues Feld** fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit **+ Tag** fügst du ein Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du es. Tags werden in den Listen angezeigt. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Quelle: der Google-Kontakt, ein Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für enge Kontakte), ein Facebook-Import, deine Notizen oder du selbst. Mit **Bearbeiten** kannst du den Geburtstag festlegen oder korrigieren: Monat und Tag sowie, falls bekannt, das Jahr. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn unter „Felder“ mit **Geburtstag hinzufügen** ergänzen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich: Er wird nie mit deinem Team geteilt, auch nicht bei einem gemeinsam genutzten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten fügst du eine als CSV gespeicherte Tabelle hinzu.

1. Prüfe die Spalten. Deine Machine erkennt anhand der Überschriften und Inhalte, um welche Spalten es sich handelt. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Spalten ebenfalls und gibt kurz an, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Prüfe die Korrekturen. Unter **Prüfen** werden die Änderungen vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format ("€12k" entspricht 12000), mehrere Tags in einer Zelle, eine abweichend geschriebene Phase und doppelte Zeilen. Entferne das Häkchen bei einer Art von Korrektur oder einer Zeile, wenn sie unverändert bleiben soll.
3. Prüfe die Vorschau. Jede Zeile wird als neu, bereits in deinem Graph vorhanden oder übersprungen angezeigt, jeweils mit Begründung. Eine Person wird anhand der E-Mail-Adresse zugeordnet (sonst anhand von Name und Organisation), eine Organisation anhand ihrer Website oder ihres Namens, ein Projekt anhand seines Namens.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt die passenden vorhandenen Einträge. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder mit **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betroffenen Einträge seitdem nicht geändert wurden. Wenn dadurch eine spätere Korrektur überschrieben würde, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber: **Inhaber** unter „Bei dir“ auf der jeweiligen Seite. Das bist du, sofern du niemanden aus deiner Work Fleet auswählst. Mit **Inhaber** unter „Filtern“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im Zeitverlauf.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** grenzt du die Ansicht danach ein, wer die Einträge geteilt hat, nach Organisation (Personen) oder Status (Projekte). Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Deren Kundenarbeit wird auch auf deiner Machine angezeigt. Bei jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).
