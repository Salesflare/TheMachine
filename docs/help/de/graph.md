---
title: Graph
area: graph
summary: Die Personen, Organisationen und Projekte in deinen Nachrichten, immer auf dem neuesten Stand.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade läuft. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, jeweils mit einer Zusammenfassung und einem Verlauf.
- [Organisationen](organizations.md): die Unternehmen, bei denen sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details erscheinen innerhalb von 30 Minuten.

## Zurück zur vorherigen Ansicht

Die Seite einer Person hat auf dem Computer und dem Handy denselben Zurück-Link: **‹ Posteingang**, wenn du sie aus einer Unterhaltung im Posteingang geöffnet hast, oder **‹ Personen**, um zur Personenliste zu gelangen.

**‹ Posteingang** bringt dich zurück zum selben Filter, zur geöffneten Unterhaltung und zur selben Stelle in der Liste. Mit der Zurück-Funktion deines Browsers gelangst du ebenfalls dorthin. Auch andere Graph-Einträge können zurück zur Registerkarte führen, über die du sie geöffnet hast, zum Beispiel **‹ Aufgaben** oder **‹ Kalender**.

## Heute aktualisiert

Oben in jeder Liste steht unauffällig, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, was sich geändert hat und bei wem. Wenn du einen Namen öffnest, wird die Seite mit geöffneten **Letzte Änderungen** angezeigt. Ein kleiner Punkt kennzeichnet jede Zeile und jede Board-Kachel, die heute geändert wurde. Gezählt werden nur Änderungen deiner Machine seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Registerkarten grenzt du die Liste ein. Jede Liste hat eigene Filter. Personen: Kontaktstärke, letzter Kontakt, Organisation, Inhaber, Tag und **Hat ein offenes Projekt**. Organisationen: Branche, Spezialgebiet, Größe, Land, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**. Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Die ausgewählten Filter werden über der Liste angezeigt, zusammen mit **Entfernen**. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter als Einblendung geöffnet.

Über das Sortiermenü legst du die Reihenfolge der Liste fest. Personen und Organisationen werden nach Kontaktstärke, neuestem oder ältestem Kontakt und Name sortiert. Organisationen lassen sich außerdem nach Größe sortieren. Projekte werden nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortiert. Mit **CSV herunterladen** unter dem Sortiermenü speicherst du die aktuelle Registerkarte als Tabelle.

## Felder und Tags

Unter „Felder“ kannst du den Wert einer Person, Organisation oder eines Projekts ändern. Mit **Speichern** oder der Eingabetaste übernimmst du die Änderung, mit **Abbrechen** oder Escape verwirfst du sie und mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** oder, wenn noch keine Felder vorhanden sind, **Feld hinzufügen** fügst du Felder für alle Einträge dieser Art hinzu oder entfernst sie. Über **Neues Feld** fügst du ein Text-, Zahlen- oder Datumsfeld hinzu oder wählst eine Option aus einer Liste.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Über **×** entfernst du ihn. Tags werden in den Listen angezeigt. Auf dem Handy findest du die Tags einer Person auf ihrer Seite. Mit **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Quelle: ihrem Google-Kontakt, einem Geburtstag in Google Kalender (die Routine „Geburtstage“ speichert ihn für enge Kontakte), einem Facebook-Import, deinen Notizen oder dir. Mit **Bearbeiten** kannst du ihn festlegen oder korrigieren: Monat und Tag sowie das Jahr, falls du es weißt. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt erhalten. Mit **Entfernen** löschst du sie. Sie wird nicht wieder hinzugefügt, auch nicht aus einem Kontakt oder Import.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn unter „Felder“ mit **Geburtstag hinzufügen** ergänzen. Die Routine „Geburtstage“ verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist persönlich und wird nie mit deinem Team geteilt, auch nicht bei einem gemeinsamen Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü bei Personen, Organisationen oder Projekten kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Prüfe die Spalten. Deine Machine ordnet sie anhand der Überschriften und Inhalte zu. Du kannst die Zuordnung ändern. Wenn dein Modell ausgeführt werden kann, prüft es die Spalten ebenfalls und nennt kurz den Grund, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die die Regeln nicht lesen konnten.
2. Prüfe die Korrekturen. Unter **Prüfen** werden sie als vorher und nachher angezeigt: überflüssige Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ entspricht 12000), mehrere Tags in einer Zelle, eine anders geschriebene Phase und doppelte Zeilen. Hebe die Auswahl einer Korrekturart oder Zeile auf, wenn du sie unverändert lassen möchtest.
3. Prüfe die Vorschau. Jede Zeile wird als neu erkannt, einem bereits vorhandenen Graph-Eintrag zugeordnet oder übersprungen. Der Grund wird jeweils angezeigt. Eine Person wird anhand der E-Mail-Adresse zugeordnet, sonst anhand von Name und Organisation. Eine Organisation wird anhand der Website oder des Namens zugeordnet, ein Projekt anhand des Namens.
4. Mit **Importieren** fügst du neue Einträge hinzu und ergänzt passende vorhandene Einträge. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder **Letzten Import rückgängig machen** unter dem Sortiermenü machst du den letzten Import rückgängig, solange die betreffenden Einträge seitdem nicht geändert wurden. Würde dadurch eine spätere Korrektur überschrieben, wird stattdessen der Grund angezeigt. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, jede Organisation und jedes Projekt einen Inhaber. Du findest **Inhaber** unter „Bei dir“ auf der jeweiligen Seite. Standardmäßig bist du das, aber du kannst jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter Filtern zeigst du nur deine Einträge an. Jede Änderung erscheint im jeweiligen Verlauf.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Registerkarten und demselben Sortiermenü. Mit **Filtern** grenzt du die Einträge danach ein, wer sie geteilt hat, nach Organisation bei Personen oder nach Status bei Projekten. Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Die Einträge deiner Teammitglieder werden auch auf deiner Machine angezeigt. Bei jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags ergänzt **Team** die geteilten Nachrichten um deine eigenen. Wenn dieselbe Nachricht auf mehreren Machines vorhanden ist, wird sie im Verlauf und in den Filtern nur einmal gezählt. Zeige auf die gekürzte Liste **via** oder tippe darauf, um alle Personen zu sehen, die sie geteilt haben.
