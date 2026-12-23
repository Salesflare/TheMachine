---
title: Der Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, immer auf dem neuesten Stand.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade passiert. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, bei denen sie arbeiten, mit den zugehörigen Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, wie Deals in einem CRM.

Deine eigenen Änderungen sind sofort sichtbar. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück zur vorherigen Ansicht

Auf der Seite einer Person, Organisation, eines Projekts oder Versprechens gibt es einen Zurück-Link, sowohl am Computer als auch auf dem Handy. Er führt zurück zum Tab, von dem aus du die Seite geöffnet hast, zum Beispiel **Posteingang**, **Aufgaben** oder **Kalender**, oder zur entsprechenden Liste, etwa **‹ Personen**.

Mit **‹ Posteingang** kehrst du zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste zurück. Über „Zurück“ im Browser gelangst du ebenfalls dorthin.

## Suche

Das Suchfeld bei Personen, Organisationen oder Projekten durchsucht deinen gesamten Graph. Die Einträge auf der aktuellen Seite erscheinen zuerst, der Rest unter **Anderswo in deinem Graph**.

Du kannst auch in deiner eigenen Sprache beschreiben, wonach du suchst: *Softwaregründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn es keine Person oder keinen Eintrag mit diesem Namen gibt, drücke Enter oder wähle **Personen nach „…“ filtern**. Deine Machine richtet dann die Filter für dich ein. Sie erscheinen wie alle anderen Filter oberhalb der Liste, damit du siehst, was deine Machine verstanden hat.

Was sich nicht filtern lässt oder zu dem es keine passenden Einträge in deinem Graph gibt, wird in einer Zeile angezeigt. Die übrigen Filter werden trotzdem angewendet. Eine neue Beschreibung ersetzt die bisherigen Filter. Unter **Team** und ohne ein Modell dient das Feld nur der Suche.

Dein Modell erhält deinen Satz und die Filterwerte, die du ausgewählt hast, zum Beispiel Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte aus der Liste.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, bei wem und was sich geändert hat. Über einen Namen öffnest du die jeweilige Seite mit geöffnetem Bereich **Letzte Änderungen**. Ein kleiner Punkt kennzeichnet jede Zeile und jede Board-Kachel, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine, seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs schränkst du die Liste ein. Jede Liste hat eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Organisationen: Branche, Spezialgebiet, was die Organisation für dich ist, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Bei **Jobtitel**, **Was die Person für dich ist** und **Stadt** kannst du mehrere Begriffe durch Kommas getrennt eingeben, zum Beispiel *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Das gilt auch für Land und Stadt, wenn diese Angaben zur Person selbst nicht bekannt sind. Für **In Kontakt seit** und **Kein Kontakt seit** gibst du ein Datum ein.

Die ausgewählten Filter erscheinen oberhalb der Liste. Tippe auf einen Filter, um ihn zu ändern, auf **×**, um ihn zu entfernen, oder auf **Entfernen**, um alle Filter zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter in einem Sheet geöffnet.

Im Sortiermenü legst du die Reihenfolge der Liste fest. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen lassen sich außerdem nach Größe sortieren. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den aktuellen Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du bei einer Person, Organisation oder einem Projekt auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder Enter übernimmst du die Änderung, mit **Abbrechen** oder Escape verwirfst du sie, und mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** oder, wenn es noch keine Felder gibt, **Feld hinzufügen** kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Mit **Neues Feld** fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du ihn. Tags erscheinen in den Listen. Auf dem Handy werden die Tags einer Person auf ihrer Seite angezeigt. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Herkunft der Angabe: aus den Google-Kontakten, einem Geburtstag in Google Calendar (die Routine „Geburtstage“ speichert ihn für enge Kontakte), einem Facebook-Import, deinen Notizen oder von dir. Mit **Bearbeiten** kannst du ihn eintragen oder korrigieren: Monat und Tag sowie, falls bekannt, das Jahr. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Ein Kontakt oder ein Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn unter „Felder“ mit **Geburtstag hinzufügen** hinzufügen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist eine persönliche Angabe und wird niemals mit deinem Team geteilt, auch nicht bei einem gemeinsam genutzten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Prüfe die Spalten. Deine Machine ermittelt anhand der Überschriften und Inhalte, wofür die einzelnen Spalten stehen. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Spalten ebenfalls und nennt kurz den Grund, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Prüfe die Korrekturen. Unter **Prüfen** werden sie als vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ wird zu 12000), mehrere Tags in einer Zelle, eine anders geschriebene Phase und doppelte Zeilen. Deaktiviere eine Art von Korrektur oder eine Zeile, wenn du sie unverändert lassen möchtest.
3. Prüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem Eintrag in deinem Graph entspricht oder übersprungen wird, und warum. Eine Person wird anhand der E-Mail-Adresse abgeglichen, andernfalls anhand von Name und Organisation. Bei einer Organisation wird die Website oder der Name abgeglichen, bei einem Projekt der Name.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt die passenden vorhandenen Einträge. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betreffenden Einträge seitdem nicht geändert wurden. Wenn dadurch eine spätere Korrektur überschrieben würde, erfährst du stattdessen warum. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn unter „Bei dir“ auf der jeweiligen Seite. Standardmäßig bist du der Inhaber, du kannst aber auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ werden nur deine Einträge angezeigt. Jede Änderung erscheint im Verlauf des Eintrags.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du nach der Person filtern, die den Eintrag geteilt hat, nach einer Organisation bei Personen oder nach dem Status bei Projekten. Was du dort hinzufügst, gehört dir.

Die Arbeit mit Kunden wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Ihre Einträge werden auch auf deiner Machine angezeigt. Jeder Thread ist mit **Team** oder **Nur du** gekennzeichnet. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags fügt **Team** geteilte Nachrichten zu deinen eigenen hinzu. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die verkürzte Liste unter **via** oder tippe darauf, um alle zu sehen, die den Eintrag geteilt haben.
