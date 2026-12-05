---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben in deiner Machine. Deine Aufgaben in der Machine erscheinen auch in Todoist. Erledigst du eine Aufgabe auf einer Seite, ist sie auf beiden erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## Was gelesen wird

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe in deiner Machine, wenn sie jetzt wichtig ist:

- Sie ist heute fällig oder war in den letzten zwei Wochen fällig.
- Du hast sie in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht als Aufgabe übernommen. Eine Aufgabe wird übernommen, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

Todoist enthält sowohl Arbeit als auch Privates. Deshalb wird jede Aufgabe je nach Inhalt Arbeit oder Privates zugeordnet, wie eine Aufgabe, die du selbst hinzufügst. Eine Aufgabe, die du in **Work - The Machine** oder **Personal - The Machine** legst, gehört zu diesem Bereich. Verschiebst du sie in den anderen Bereich, wird auch die zugehörige Aufgabe verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die zugehörige Aufgabe wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Eine wiederkehrende Aufgabe, die du dort erledigst, wird für diesen Termin geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch die zugehörige Aufgabe verschoben.
- In Todoist wieder geöffnet: Die zugehörige Aufgabe wird ebenfalls wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die zugehörige Aufgabe wird entsprechend aktualisiert.
- In Todoist gelöscht: Die zugehörige Aufgabe bleibt hier bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine Aufgaben unter **Für dich** erscheinen auch in Todoist. Sie erhalten das Label **machine** und ihr Fälligkeitsdatum. Private Aufgaben kommen in ein Projekt namens **Personal - The Machine**, Aufgaben für die Arbeit in **Work - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch nicht feststeht, kommt in den Arbeitsbereich und wird verschoben, sobald ihr Bereich bekannt ist.

Im kostenlosen Todoist-Tarif kommen Aufgaben in deinen Eingang, wenn kein Platz für ein weiteres Projekt ist. Das passiert auch, wenn du das Projekt teilst. Jede Aufgabe enthält einen Link zurück zu ihrer Aufgabe und ihrem Chat.

Wenn eine Aufgabe **Für dich** verlässt, weil sie auf andere wartet oder du sie zurückstellst, wird ihre Kopie in Todoist als erledigt markiert. Sie wird wieder geöffnet, sobald die Aufgabe zurück ist. Die Nachrichten zur Aufgabe bleiben hier. Ein früher erstelltes Projekt namens **The Machine** wird zu **Work - The Machine**, mitsamt seinen Aufgaben.

- Hier erledigt oder als Nicht nötig markiert: Die Aufgabe wird auch in Todoist erledigt, selbst wenn sie eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Kopie in Todoist gelöscht: Die zugehörige Aufgabe wird als Nicht nötig geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die zugehörige Aufgabe wird auch hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind, zum Beispiel Todoist und Microsoft To Do oder zwei Todoist-Konten, erhält jede App alle Aufgaben. Erledigst du eine Aufgabe in einer App, wird sie hier und in den anderen Apps geschlossen.

Um das zu deaktivieren, schalte **Aufgaben hinzufügen und abschließen** unter **Details** aus. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder einschaltest, werden nur die Aufgaben an Todoist gesendet, die du ab diesem Zeitpunkt dafür auswählst.

## Todoist verbinden

1. Im Dashboard: **Verbindungen**, **+ Hinzufügen**, Todoist. Auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Todoist. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Wähle **Mit Todoist anmelden** und erlaube den Zugriff.
3. Zurück in The Machine prüft sie sofort die Anmeldung und zeigt dein Todoist-Konto an.

Du wirst nicht gefragt, ob es um Arbeit oder Privates geht. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Wähle unter **Oder füge einen API-Token ein** die Option **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und wähle **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Todoist entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle Todoist und dann **Details** und **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du Todoist auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
