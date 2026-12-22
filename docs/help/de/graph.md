---
title: The Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, die sich selbst auf dem neuesten Stand halten.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
Deine Machine erstellt anhand deiner Nachrichten, Meetings und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du Kontakt hast, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, für die sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Änderungen von dir werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück zu deiner vorherigen Ansicht

Die Seite einer Person hat auf Computer und Handy denselben Zurück-Link: **‹ Posteingang**, wenn du sie aus einer Unterhaltung im Posteingang geöffnet hast, oder **‹ Personen**, um zur Personenliste zu gelangen.

**‹ Posteingang** bringt dich zurück zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste. Mit der Zurück-Funktion deines Browsers kommst du ebenfalls dorthin. Eine Organisation, ein Projekt oder ein Versprechen führt zurück zum Tab, über den du es geöffnet hast, zum Beispiel **‹ Aufgaben** oder **‹ Kalender**, andernfalls zur zugehörigen Liste.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekten durchsucht deinen gesamten Graph. Die Einträge der aktuellen Seite erscheinen zuerst, der Rest unter **Anderswo in deinem Graph**.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, was sich geändert hat und bei wem. Öffnest du einen Namen, wird die Seite der Person mit geöffneten **Letzte Änderungen** angezeigt. Ein kleiner Punkt markiert jede Zeile und jede Kachel auf einem Board, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine, seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs kannst du die Liste eingrenzen. Jede Liste hat eigene Filter. Personen: Nähe, letzter Kontakt, Organisation, Inhaber, Tag und **Hat ein offenes Projekt**. Organisationen: Branche, Spezialgebiet, Größe, Land, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**. Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Die ausgewählten Filter stehen über der Liste, zusammen mit **Entfernen**. Bei Projekten gilt derselbe Filter für Liste und Board. Auf dem Handy öffnen sich die Filter in einem Blatt.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen zusätzlich nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste übernimmst du die Änderung, mit **Abbrechen** oder Escape verwirfst du sie und mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** (**Feld hinzufügen**, solange noch keine Felder vorhanden sind) kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Über **Neues Feld** fügst du ein Text-, Zahlen- oder Datumsfeld oder eine Auswahl aus einer Liste hinzu.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Über **×** entfernst du ihn wieder. Tags erscheinen in den Listen. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person steht unter „Kontakt“, zusammen mit der Herkunft der Angabe: aus ihren Google-Kontakten, einem Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für enge Kontakte), einem Facebook-Import, deinen Notizen oder von dir. Mit **Bearbeiten** kannst du ihn eintragen oder korrigieren: Monat und Tag sowie das Jahr, falls du es weißt. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Ein Kontakt oder Import trägt sie nicht erneut ein.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn über **Geburtstag hinzufügen** unter „Felder“ hinzufügen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich: Er wird nie mit deinem Team geteilt, auch nicht bei einem gemeinsam genutzten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine ordnet sie anhand der Überschriften und Inhalte zu. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Spalten ebenfalls und gibt kurz an, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die die Regeln nicht lesen konnten.
2. Überprüfe die Korrekturen. Unter **Prüfen** werden sie als vorher und nachher angezeigt: zusätzliche Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ entspricht 12000), mehrere Tags in einer Zelle, eine anders geschriebene Phase und dieselbe Zeile zweimal. Entferne das Häkchen bei einer Art von Korrektur oder einer Zeile, wenn du sie unverändert lassen möchtest.
3. Überprüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem vorhandenen Eintrag in deinem Graph entspricht oder übersprungen wird, und warum. Eine Person wird anhand der E-Mail-Adresse zugeordnet, andernfalls anhand von Name und Organisation. Eine Organisation wird anhand der Website oder des Namens zugeordnet, ein Projekt anhand des Namens.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt die passenden vorhandenen. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt danach oder **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betreffenden Einträge seitdem nicht geändert wurden. Würde dadurch eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Auf der jeweiligen Seite findest du **Inhaber** unter „Bei dir“. Standardmäßig bist du das, außer du wählst jemanden aus deiner Work Fleet aus. Mit **Inhaber** unter „Filtern“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im Verlauf des Eintrags.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du die Ansicht danach eingrenzen, wer etwas geteilt hat, nach einer Organisation bei Personen oder nach dem Status bei Projekten. Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Ihre Kundenarbeit erscheint auch auf deiner Machine. In jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Auf dem **Verlauf** eines Eintrags fügt **Team** die geteilten Nachrichten zu deinen eigenen hinzu. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über eine verkürzte **via**-Liste oder tippe darauf, um alle zu sehen, die sie geteilt haben.
