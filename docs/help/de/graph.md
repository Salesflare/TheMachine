---
title: Der Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, die sich selbst auf dem neuesten Stand halten.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
Deine Machine erstellt aus deinen Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade ansteht. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, in denen sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade ansteht, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Deine Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück zur vorherigen Ansicht

Die Seite einer Person, Organisation, eines Projekts oder Versprechens hat immer denselben Zurück-Link, am Computer und auf dem Handy. Er führt zurück zu dem Tab, von dem aus du die Seite geöffnet hast, zum Beispiel **Posteingang**, **Aufgaben** oder **Kalender**, oder andernfalls zur entsprechenden Liste, zum Beispiel **‹ Personen**.

Mit **‹ Posteingang** kehrst du zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste zurück. Die Zurück-Funktion deines Browsers macht dasselbe.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekte durchsucht deinen gesamten Graph. Die Einträge auf der aktuellen Seite werden zuerst angezeigt, der Rest unter **Anderswo in deinem Graph**.

Du kannst auch in deinen eigenen Worten beschreiben, wonach du suchst: *Softwaregründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn es keinen Eintrag mit diesem Namen gibt, drücke die Eingabetaste oder wähle **Personen nach „…“ filtern**. Deine Machine richtet dann die Filter für dich ein. Sie werden wie alle anderen Filter über der Liste angezeigt, damit du siehst, was verstanden wurde.

Was sich nicht filtern lässt oder wozu es in deinem Graph keine Treffer gibt, wird in einer Zeile angezeigt. Der Rest wird angewendet. Eine neue Beschreibung ersetzt deine bisherigen Filter. Unter **Team** und ohne ein Modell dient das Feld nur der Suche.

Dein Modell erhält deinen Satz und die Filterwerte, die du ausgewählt hast, etwa Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte in der Liste.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, wer und was geändert wurde. Wenn du einen Namen auswählst, öffnet sich die entsprechende Seite mit geöffnetem Bereich **Letzte Änderungen**. Ein kleiner Punkt kennzeichnet jede Zeile und jede Board-Kachel, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine, ab Mitternacht.

## Filtern und sortieren

**Filtern** neben den Tabs schränkt die Liste ein. Jede Liste hat eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Organisationen: Branche, Spezialgebiet, was die Person für dich ist, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, erwartetes Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Mit **Jobtitel**, **Was die Person für dich ist** und **Stadt** kannst du mehrere Begriffe eingeben, getrennt durch Kommas, zum Beispiel *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Das gilt auch für Land und Stadt, sofern die Angaben zur Person selbst nicht bekannt sind. Für **In Kontakt seit** und **Kein Kontakt seit** gibst du ein Datum ein.

Deine ausgewählten Filter werden über der Liste angezeigt. Tippe auf einen Filter, um ihn zu ändern, auf **×**, um ihn zu entfernen, oder auf **Entfernen**, um alle Filter zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter in einem Einblendmenü geöffnet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt sowie nach Name sortieren. Organisationen lassen sich außerdem nach Größe sortieren. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Klicke unter „Felder“ bei einer Person, Organisation oder einem Projekt auf einen Wert, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste übernimmst du ihn, mit **Abbrechen** oder Escape verwirfst du die Änderung, mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** oder, wenn noch keine Felder vorhanden sind, **Feld hinzufügen** kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Mit **Neues Feld** fügst du ein Feld hinzu: ein Textfeld, Zahlenfeld, Datumsfeld oder eine Auswahl aus einer Liste.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du ihn. Tags erscheinen in den Listen. Auf dem Handy werden die Tags einer Person auf ihrer Seite angezeigt. Über **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Quelle: ihr Google-Kontakt, ein Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für einen engen Kontakt), ein Facebook-Import, deine Notizen oder du selbst. Mit **Bearbeiten** kannst du ihn eintragen oder korrigieren: Monat und Tag sowie das Jahr, falls du es weißt. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn über **Geburtstag hinzufügen** unter „Felder“ ergänzen. Die Routine „Geburtstage“ liest denselben Geburtstag aus, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich: Er wird niemals mit deinem Team geteilt, auch nicht bei einem geteilten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine schätzt anhand der Überschriften und Inhalte, wofür die Spalten stehen. Du kannst alles ändern. Wenn dein Modell verfügbar ist, prüft es die Spalten ebenfalls und nennt kurz den Grund, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Überprüfe die Korrekturen. Unter **Prüfen** werden sie vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigen Formaten („€12k“ entspricht 12000), mehrere Tags in einer Zelle, eine anders geschriebene Phase und doppelte Zeilen. Deaktiviere eine Art von Korrektur oder eine Zeile, wenn sie unverändert bleiben soll.
3. Überprüfe die Vorschau. Jede Zeile ist entweder neu, stimmt mit einem bestehenden Eintrag in deinem Graph überein oder wird übersprungen. Der Grund wird jeweils angezeigt. Eine Person wird anhand ihrer E-Mail-Adresse zugeordnet, andernfalls anhand von Name und Organisation. Eine Organisation wird anhand ihrer Website oder ihres Namens zugeordnet, ein Projekt anhand seines Namens.
4. Mit **Importieren** werden neue Einträge hinzugefügt und bestehende ergänzt. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betreffenden Einträge seitdem nicht geändert wurden. Würde dabei eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn unter „Mit dir“ auf der jeweiligen Seite bei **Inhaber**. Standardmäßig bist du das, du kannst aber auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ kannst du nur deine eigenen Einträge anzeigen. Jede Änderung erscheint im Verlauf des Eintrags.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du nach der Person filtern, die etwas geteilt hat, bei Personen auch nach Organisation und bei Projekten nach Status. Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Ihre geteilten Inhalte erscheinen auch auf deiner Machine. In jedem Thread steht **Team** oder **Nur du**. Weitere Infos findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags kannst du mit **Team** geteilte Nachrichten zu deinen eigenen hinzufügen. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die gekürzte Liste unter **via** oder tippe darauf, um alle zu sehen, die den Eintrag geteilt haben.
