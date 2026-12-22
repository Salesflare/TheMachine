---
title: Graph
area: graph
summary: Die Personen, Organisationen und Projekte aus deinen Nachrichten, immer auf dem neuesten Stand.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
Deine Machine erstellt aus deinen Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, in denen sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, wie Deals in einem CRM.

Deine eigenen Änderungen sind sofort zu sehen. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details werden innerhalb von 30 Minuten angezeigt.

## Zurück zur vorherigen Seite

Die Seite einer Person, Organisation, eines Projekts oder Versprechens hat einen Zurück-Link, sowohl am Computer als auch am Handy. Er führt zurück zum Tab, von dem aus du die Seite geöffnet hast, zum Beispiel **Posteingang**, **Aufgaben** oder **Kalender**, oder zur entsprechenden Liste, etwa **‹ Personen**.

Mit **‹ Posteingang** kehrst du zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste zurück. Mit der Zurück-Funktion deines Browsers geht das genauso.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekten durchsucht deinen gesamten Graph. Die Inhalte der aktuellen Seite stehen zuerst, der Rest unter **Anderswo in deinem Graph**.

Du kannst auch in deiner eigenen Sprache beschreiben, wonach du suchst: *Softwaregründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn es keinen passenden Namen gibt, drück die Eingabetaste oder wähle **Personen nach „…“ filtern**. Deine Machine richtet dann die Filter für dich ein. Sie werden wie jeder andere Filter über der Liste angezeigt. So siehst du, was sie verstanden hat.

Was sich nicht filtern lässt oder wozu es in deinem Graph keine Treffer gibt, wird in einer Zeile angezeigt. Der Rest wird angewendet. Eine neue Beschreibung ersetzt deine bisherigen Filter. Unter **Team** und ohne ein Modell kann das Feld nur suchen.

Dein Modell erhält deinen Satz und die Filterwerte, die du eingestellt hast, zum Beispiel Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte in der Liste.

## Heute aktualisiert

Oben in jeder Liste steht dezent, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, was sich geändert hat und bei wem. Wenn du einen Namen öffnest, wird die Seite mit geöffneten **Letzte Änderungen** angezeigt. Ein kleiner Punkt kennzeichnet jede Zeile und Board-Kachel, die heute geändert wurde. Gezählt werden nur eigene Änderungen deiner Machine seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs kannst du die Liste eingrenzen. Für jede Liste gibt es eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Organisationen: Branche, Spezialgebiet, was die Organisation für dich ist, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Für **Jobtitel**, **Was die Person für dich ist** und **Stadt** kannst du mehrere Begriffe eingeben, getrennt durch Kommas, zum Beispiel *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Das gilt auch für Land und Stadt, sofern die eigenen Angaben der Person fehlen. Für **In Kontakt seit** und **Kein Kontakt seit** gibst du ein Datum ein.

Deine ausgewählten Filter werden über der Liste angezeigt. Tippe auf einen Filter, um ihn zu ändern, auf **×**, um ihn zu entfernen, oder auf **Entfernen**, um alle Filter zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter in einem Fenster geöffnet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Name sortieren. Organisationen außerdem nach Größe. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du den aktuellen Tab als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du einen Wert bei einer Person, Organisation oder einem Projekt anklicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste übernimmst du ihn, mit **Abbrechen** oder Escape verwirfst du die Änderung, und mit **Entfernen** löschst du den Wert.

Mit **Felder verwalten** oder, wenn es noch keine Felder gibt, **Feld hinzufügen** kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Über **Neues Feld** fügst du ein Feld hinzu: Text, Zahl, Datum oder eine Auswahl aus einer Liste.

Mit **+ Tag** fügst du ein Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du es. Tags werden in den Listen angezeigt. Auf dem Handy siehst du die Tags einer Person auf ihrer Seite. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ mit Angabe der Quelle angezeigt: aus ihren Google-Kontakten, einem Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für einen engen Kontakt), einem Facebook-Import, deinen Notizen oder von dir. Mit **Bearbeiten** kannst du ihn eingeben oder korrigieren: Monat und Tag sowie, falls bekannt, das Jahr. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt bestehen. Mit **Entfernen** löschst du sie. Sie wird nicht wieder hinzugefügt, wenn du den Kontakt erneut importierst.

Wenn noch kein Geburtstag angegeben ist, kannst du ihn unter „Felder“ mit **Geburtstag hinzufügen** eintragen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich und wird niemals mit deinem Team geteilt, auch nicht bei einem geteilten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Überprüfe die Spalten. Deine Machine versucht anhand der Überschriften und Inhalte zu erkennen, wofür die Spalten stehen. Du kannst sie ändern. Wenn dein Modell verfügbar ist, überprüft es die Zuordnung ebenfalls und nennt kurz den Grund, wenn es unsicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Überprüfe die Korrekturen. Unter **Prüfen** werden die vorherigen und neuen Werte angezeigt: zusätzliche Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ wird zu 12000), mehrere Tags in einer Zelle, eine abweichende Schreibweise einer Phase und doppelte Zeilen. Deaktiviere eine Art von Korrektur oder eine Zeile, wenn du sie unverändert lassen möchtest.
3. Überprüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem Eintrag in deinem Graph entspricht oder übersprungen wird, und warum. Eine Person wird anhand der E-Mail-Adresse gefunden, sonst anhand des Namens und der Organisation. Eine Organisation wird anhand der Website oder des Namens gefunden, ein Projekt anhand des Namens.
4. Mit **Importieren** werden neue Einträge hinzugefügt und bestehende ergänzt. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder **Letzten Import rückgängig machen** unter dem Sortiermenü kannst du den letzten Import rückgängig machen, sofern die Einträge seitdem nicht geändert wurden. Wenn dadurch eine spätere Korrektur überschrieben würde, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn auf der jeweiligen Seite unter „Mit dir“. Standardmäßig bist du der Inhaber. Du kannst aber auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ kannst du nur deine eigenen Einträge anzeigen. Jede Änderung wird im Verlauf angezeigt.

## Team

Unter **Team** neben **Meine** siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du die Einträge danach eingrenzen, wer sie geteilt hat, nach Organisation (bei Personen) oder nach Status (bei Projekten). Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Die Einträge deiner Teammitglieder werden auch bei dir angezeigt. In jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags fügt **Team** geteilte Nachrichten zu deinen eigenen hinzu. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die gekürzte Liste **über** oder tippe darauf, um zu sehen, wer den Eintrag geteilt hat.
