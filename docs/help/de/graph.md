---
title: Graph
area: graph
summary: Die Personen, Organisationen und Projekte aus deinen Nachrichten, immer auf dem neuesten Stand.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
Deine Machine erstellt anhand deiner Nachrichten, Meetings und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade ansteht. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Menschen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, für die sie arbeiten, mit den dazugehörigen Personen und Projekten.
- [Projekte](projects.md): was gerade ansteht, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück zu deiner vorherigen Ansicht

Auf der Seite einer Person, Organisation, eines Projekts oder Versprechens gibt es einen Zurück-Link, am Computer und auf dem Handy. Er führt zu dem Tab zurück, von dem aus du die Seite geöffnet hast, zum Beispiel **Posteingang**, **Aufgaben** oder **Kalender**, oder zur entsprechenden Liste, etwa **‹ Personen**.

**‹ Posteingang** bringt dich zurück zum selben Filter, zur geöffneten Unterhaltung und zur gleichen Stelle in der Liste. Mit der Zurück-Funktion deines Browsers geht das ebenfalls.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekten durchsucht deinen gesamten Graph. Die Einträge der jeweiligen Seite erscheinen zuerst, der Rest unter **Anderswo in deinem Graph**.

Du kannst auch in deinen eigenen Worten beschreiben, wen oder was du suchst: *Software-Gründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn niemand diesen Namen hat, drück die Eingabetaste oder wähl **Personen filtern nach „…“**. Deine Machine richtet dann die Filter für dich ein. Sie erscheinen wie alle Filter über der Liste, damit du siehst, was sie verstanden hat.

Was sich nicht filtern lässt oder wozu es keine passenden Einträge in deinem Graph gibt, wird in einer Zeile angezeigt. Die übrigen Filter werden angewendet. Eine neue Beschreibung ersetzt deine bisherigen Filter. Unter **Team** und ohne Modell kann das Feld nur suchen.

Dein Modell erhält deinen Satz und die Filterwerte, die du verwendest, zum Beispiel Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte in der Liste.

## Heute aktualisiert

Über jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, wer und was sich geändert hat. Wenn du einen Namen auswählst, öffnet sich die zugehörige Seite mit geöffneten **Letzte Änderungen**. Ein kleiner Punkt markiert jede Zeile und jede Board-Kachel, die heute geändert wurde. Gezählt werden nur die eigenen Änderungen deiner Machine seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs kannst du die Liste eingrenzen. Für jede Liste gibt es eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Organisationen: Branche, Spezialgebiet, was die Organisation für dich ist, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, erwartetes Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Für **Jobtitel**, **Was die Person für dich ist** und **Stadt** kannst du mehrere Begriffe durch Kommas getrennt eingeben, zum Beispiel *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Das gilt auch für Land und Stadt, wenn diese Angaben zur Person selbst nicht bekannt sind. Für **In Kontakt seit** und **Kein Kontakt seit** gibst du ein Datum ein.

Deine ausgewählten Filter erscheinen über der Liste. Tippe auf einen Filter, um ihn zu ändern, auf **×**, um ihn zu entfernen, oder auf **Entfernen**, um alle Filter zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter als Ansicht eingeblendet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Namen sortieren. Organisationen außerdem nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den geöffneten Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste wird die Änderung übernommen, mit **Abbrechen** oder Escape verworfen und mit **Entfernen** der Wert gelöscht.

Mit **Felder verwalten** oder, wenn noch keine Felder vorhanden sind, **Feld hinzufügen** kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Über **Neues Feld** fügst du ein Text-, Zahlen- oder Datumsfeld oder eine Auswahl aus einer Liste hinzu.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du ihn. Tags werden in den Listen angezeigt. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Über **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person steht unter „Kontakt“, zusammen mit der Herkunft der Angabe: aus ihren Google-Kontakten, einem Geburtstag in Google Calendar (die Routine „Geburtstage“ speichert ihn für enge Kontakte), einem Facebook-Import, deinen Notizen oder von dir. Mit **Bearbeiten** kannst du den Geburtstag festlegen oder korrigieren: Monat und Tag sowie das Jahr, falls du es kennst. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Sie wird nicht wieder hinzugefügt, auch nicht aus einem Kontakt oder Import.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn über **Geburtstag hinzufügen** unter „Felder“ hinzufügen. Die Routine „Geburtstage“ liest denselben Geburtstag aus, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich und wird niemals mit deinem Team geteilt, auch nicht bei einem gemeinsam genutzten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine erkennt anhand der Überschriften und Inhalte, worum es sich handelt. Du kannst jede Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, überprüft es die Zuordnungen ebenfalls und nennt kurz den Grund, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich mit den Regeln nicht auslesen ließen.
2. Überprüfe die Korrekturen. Unter **Prüfen** werden sie vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format ("€12k" wird zu 12000), mehrere Tags in einer Zelle, unterschiedlich geschriebene Phasen und doppelte Zeilen. Deaktiviere eine Art von Korrektur oder einzelne Zeilen, wenn sie unverändert bleiben sollen.
3. Überprüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem Eintrag in deinem Graph entspricht oder übersprungen wird, jeweils mit einer Begründung. Personen werden anhand der E-Mail-Adresse zugeordnet (andernfalls anhand von Name und Organisation), Organisationen anhand der Website oder des Namens und Projekte anhand des Namens.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt die zugeordneten. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt danach oder **Letzten Import rückgängig machen** unter dem Sortiermenü kannst du den letzten Import zurücknehmen, solange die betreffenden Einträge seitdem nicht geändert wurden. Wenn dabei eine spätere Korrektur überschrieben würde, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest **Inhaber** unter „Bei dir“ auf der jeweiligen Seite. Standardmäßig bist du der Inhaber. Du kannst auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im jeweiligen Verlauf.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du nach der Person filtern, die den Eintrag geteilt hat, nach einer Organisation (unter „Personen“) oder nach dem Status (unter „Projekte“). Alles, was du dort hinzufügst, gehört dir.

Die Arbeit mit Kunden wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Ihre Einträge erscheinen auch auf deiner Machine. In jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags fügt **Team** geteilte Nachrichten zu deinen eigenen hinzu. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Zeig auf eine verkürzte **via**-Liste oder tippe darauf, um alle Personen zu sehen, die den Eintrag geteilt haben.
