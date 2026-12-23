---
title: Der Graph
area: graph
summary: Die Menschen, Organisationen und Projekte in deinen Nachrichten, die sich selbst aktuell halten.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
Deine Machine erstellt anhand deiner Nachrichten, Besprechungen und Entscheidungen eine Übersicht darüber, mit wem du zu tun hast und was gerade passiert. Du musst nichts einrichten, und alles bleibt auf deiner Machine.

- [Personen](people.md): alle, mit denen du in Kontakt bist, mit einer Zusammenfassung und einem Verlauf für jede Person.
- [Organisationen](organizations.md): die Unternehmen, für die sie arbeiten, mit ihren Personen und Projekten.
- [Projekte](projects.md): was gerade läuft, auf Boards mit Phasen, ähnlich wie Deals in einem CRM.

Deine eigenen Änderungen werden sofort angezeigt. Neue Personen, neue Nachrichten in ihren Verläufen und nachgeschlagene Details werden innerhalb von 30 Minuten angezeigt.

## Zurück zur vorherigen Seite

Die Seite einer Person, Organisation, eines Projekts oder Versprechens hat einen Zurück-Link, sowohl am Computer als auch am Handy. Er führt zu dem Tab zurück, von dem aus du die Seite geöffnet hast, zum Beispiel **Posteingang**, **Aufgaben** oder **Kalender**, oder zur entsprechenden Liste, zum Beispiel **‹ Personen**.

Mit **‹ Posteingang** gelangst du zurück zum selben Filter, zur geöffneten Unterhaltung und an dieselbe Stelle in der Liste. Die Zurück-Funktion deines Browsers macht dasselbe.

## Suche

Das Suchfeld unter Personen, Organisationen oder Projekte durchsucht deinen gesamten Graph. Die Einträge auf der aktuellen Seite werden zuerst angezeigt, der Rest unter **Anderswo in deinem Graph**.

Du kannst auch in deinen eigenen Worten beschreiben, wonach du suchst: *Software-Gründer in Belgien, mit denen ich seit dem Sommer nicht gesprochen habe*. Wenn es keinen Eintrag mit diesem Namen gibt, drück die Eingabetaste oder wähl **Personen nach „…“ filtern**. Deine Machine stellt dann die Filter für dich ein. Sie werden wie alle anderen Filter über der Liste angezeigt, damit du siehst, was verstanden wurde.

Was sich nicht filtern lässt oder wozu es keine passenden Einträge in deinem Graph gibt, wird in einer Zeile erklärt. Die übrigen Filter werden angewendet. Eine neue Beschreibung ersetzt die bisherigen Filter. Unter **Team** und ohne Modell dient das Feld nur der Suche.

Dein Modell erhält deinen Satz und die Filterwerte, die du angegeben hast, zum Beispiel Branchen, Tags und Boards. Es erhält niemals die Personen, Organisationen oder Projekte in der Liste.

## Heute aktualisiert

Eine unauffällige Zeile oben in jeder Liste zeigt, was deine Machine heute aktualisiert hat, zum Beispiel **Heute 4 Personen aktualisiert**. Tippe darauf, um zu sehen, bei wem und was sich geändert hat. Wenn du einen Namen auswählst, wird die Seite der Person mit geöffneten **Letzte Änderungen** angezeigt. Ein kleiner Punkt markiert jede Zeile und jede Board-Kachel, die heute geändert wurde. Es zählen nur Änderungen deiner Machine seit Mitternacht.

## Filtern und sortieren

Mit **Filtern** neben den Tabs kannst du die Liste eingrenzen. Jede Liste hat eigene Filter.

- Personen: Jobtitel, was die Person für dich ist, Organisation, Branche, Land, Stadt, Nähe, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Organisationen: Branche, Spezialgebiet, was sie für dich sind, Größe, Land, Stadt, letzter Kontakt, Inhaber, Tag und **Hat ein offenes Projekt**.
- Projekte: Inhaber, Board, Phase, Tag, Organisation, Wert, voraussichtliches Abschlussdatum und **Keine Antwort seit 10+ Tagen**.

Mit **Jobtitel**, **Was die Person für dich ist** und **Stadt** kannst du mehrere Begriffe angeben, getrennt durch Kommas, zum Beispiel *Gründer, CEO*. Die Branche einer Person entspricht der ihrer Organisation. Das gilt auch für Land und Stadt, wenn diese Angaben zur Person nicht bekannt sind. **In Kontakt seit** und **Kein Kontakt seit** erwarten ein Datum.

Die ausgewählten Filter werden über der Liste angezeigt. Tippe auf einen Filter, um ihn zu ändern, auf **×**, um ihn zu entfernen, oder auf **Entfernen**, um alle Filter zu löschen. Bei Projekten verwenden Liste und Board denselben Filter. Auf dem Handy werden die Filter in einem Fenster eingeblendet.

Über das Sortiermenü kannst du die Liste sortieren. Personen und Organisationen lassen sich nach Nähe, neuestem oder ältestem Kontakt und Namen sortieren. Organisationen kannst du außerdem nach Größe sortieren. Projekte lassen sich nach letzter Aktivität, Name, Phase, **Wert** und **Abschlussdatum** sortieren. Mit **CSV herunterladen** unter dem Sortiermenü kannst du den aktuellen Tab als Tabelle speichern.

## Felder und Tags

Unter „Felder“ auf der Seite einer Person, Organisation oder eines Projekts kannst du auf einen Wert klicken, um ihn zu ändern: Mit **Speichern** oder der Eingabetaste übernimmst du die Änderung, mit **Abbrechen** oder Escape verwirfst du sie und mit **Entfernen** leerst du das Feld.

Mit **Felder verwalten** (oder **Feld hinzufügen**, wenn es noch keine Felder gibt) kannst du Felder für alle Einträge dieser Art hinzufügen oder entfernen. Über **Neues Feld** kannst du ein Text-, Zahlen- oder Datumsfeld oder ein Auswahlfeld hinzufügen.

Mit **+ Tag** fügst du einen Tag hinzu, zum Beispiel VIP oder Partner. Mit **×** entfernst du ihn. Tags werden in den Listen angezeigt. Auf dem Handy erscheinen die Tags einer Person auf ihrer Seite. Über **Filtern** kannst du nach Tags suchen.

## Geburtstag

Der Geburtstag einer Person wird unter „Kontakt“ angezeigt, zusammen mit der Quelle: ihr Google-Kontakt, ein Geburtstag in Google Calendar (die Geburtstagsroutine speichert ihn für Kontakte, die dir nahestehen), ein Facebook-Import, deine Notizen oder du selbst. Mit **Bearbeiten** kannst du den Geburtstag eingeben oder korrigieren: Monat und Tag sowie das Jahr, wenn du es kennst. Dann wird auch das Alter angezeigt.

Deine Angabe hat Vorrang vor allen anderen Quellen und bleibt bestehen. Mit **Entfernen** löschst du sie. Ein Kontakt oder Import fügt sie nicht wieder hinzu.

Wenn noch kein Geburtstag eingetragen ist, kannst du ihn unter „Felder“ mit **Geburtstag hinzufügen** hinzufügen. Die Geburtstagsroutine verwendet denselben Geburtstag, der auf der Seite angezeigt wird. Ein Geburtstag ist privat und wird niemals mit deinem Team geteilt, auch nicht bei einem geteilten Eintrag.

## Tabelle importieren

Mit **CSV importieren…** unter dem Sortiermenü in Personen, Organisationen oder Projekte kannst du eine als CSV gespeicherte Tabelle hinzufügen.

1. Prüfe die Spalten. Deine Machine schätzt anhand der Überschriften und Inhalte, wofür die Spalten stehen. Du kannst die Zuordnung ändern. Wenn dein Modell verfügbar ist, prüft es die Spalten ebenfalls und nennt kurz den Grund, wenn es sich nicht sicher ist. Es sieht nur die Überschriften, einige Werte pro Spalte und die Zellen, die sich anhand der Regeln nicht lesen ließen.
2. Prüfe die Korrekturen. Unter **Prüfen** werden sie vorher und nachher angezeigt: zusätzliche Leerzeichen, Namen in Großbuchstaben, Telefonnummern im internationalen Format, Tippfehler in E-Mail-Adressen (gmial.com), Websites als Domain, Datumsangaben und Werte in beliebigem Format („€12k“ entspricht 12000), mehrere Tags in einer Zelle, anders geschriebene Phasen und doppelte Zeilen. Deaktiviere eine Art von Korrektur oder eine Zeile, wenn sie unverändert bleiben soll.
3. Prüfe die Vorschau. Für jede Zeile wird angezeigt, ob sie neu ist, einem Eintrag in deinem Graph entspricht oder übersprungen wird, und warum. Eine Person wird anhand der E-Mail-Adresse abgeglichen (sonst anhand von Name und Organisation), eine Organisation anhand der Website oder des Namens und ein Projekt anhand des Namens.
4. Mit **Importieren** werden neue Einträge hinzugefügt und vorhandene ergänzt. Leere Zellen ändern nichts.

Mit **Rückgängig** direkt nach dem Import oder **Letzten Import rückgängig machen** unter dem Sortiermenü kannst du den letzten Import zurücknehmen, solange sich die betreffenden Einträge seitdem nicht geändert haben. Falls dadurch eine spätere Korrektur überschrieben würde, wird stattdessen erklärt, warum der Import nicht rückgängig gemacht werden kann. Die Datei bleibt auf deiner Machine.

## Inhaber

In einer Work Fleet hat jede Person, Organisation und jedes Projekt einen Inhaber. Du findest ihn unter „Mit dir“ auf der jeweiligen Seite. Standardmäßig bist du das, aber du kannst auch jemanden aus deiner Work Fleet auswählen. Mit **Inhaber** unter „Filtern“ kannst du nur deine eigenen Einträge anzeigen. Jede Änderung erscheint im Verlauf des Eintrags.

## Team

Unter **Team** neben „Meine“ siehst du, was deine Teammitglieder teilen, mit denselben Tabs und demselben Sortiermenü. Mit **Filtern** kannst du nach der Person filtern, die den Eintrag geteilt hat, nach einer Organisation (Personen) oder nach dem Status (Projekte). Was du dort hinzufügst, gehört dir.

Kundenarbeit wird mit den Machines deiner Teammitglieder geteilt, einschließlich Inhaber, Feldern und Tags. Die Einträge deiner Teammitglieder werden auch auf deiner Machine angezeigt. In jedem Thread steht **Team** oder **Nur du**. Weitere Informationen findest du unter [Team Graph](team-graph.md).

Unter **Verlauf** eines Eintrags kannst du mit **Team** geteilte Nachrichten zu deinen eigenen hinzufügen. Wenn mehrere Machines dieselbe Nachricht haben, wird sie im Verlauf und in den Filtern nur einmal gezählt. Bewege den Mauszeiger über die verkürzte Liste unter „über“ oder tippe darauf, um zu sehen, wer den Eintrag geteilt hat.
