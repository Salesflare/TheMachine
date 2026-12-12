---
title: Todoist
area: connections
summary: Deine Todoist-Aufgaben, die jetzt wichtig sind, werden zu Aufgaben in The Machine. Deine Aufgaben in The Machine erscheinen auch in Todoist. Was du auf einer Seite erledigst, ist auch auf der anderen erledigt.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## Was The Machine liest

Deine eigenen Aufgaben in Todoist. Eine Aufgabe wird zu einer Aufgabe in The Machine, wenn sie jetzt wichtig ist:

- Sie ist heute oder in den letzten zwei Wochen fällig.
- Du hast sie in der letzten Woche hinzugefügt.

Der Rest deiner Liste bleibt im Hintergrund. Er hilft dabei, Fragen zu beantworten und deinen [Graph](graph.md) zu ergänzen, wird aber nicht zu einer Aufgabe in The Machine. Eine Aufgabe wird zu einer solchen Aufgabe, sobald sie fällig ist.

Der Titel und das Fälligkeitsdatum bleiben unverändert. The Machine ergänzt den Rest, wie bei jeder Aufgabe, die du hinzufügst.

Geteilte Projekte bleiben außen vor. Das gilt auch für Aufgaben, die jemand anderes hinzugefügt oder dir zugewiesen hat.

In Todoist gibt es Arbeit und Privates. Deshalb wird jede Aufgabe je nach Inhalt dem Arbeits- oder Privatbereich zugeordnet, wie eine Aufgabe, die du hinzufügst. Eine Aufgabe, die du in **Arbeit - The Machine** oder **Privat - The Machine** legst, wird dem entsprechenden Bereich zugeordnet. Verschiebst du sie in den anderen Bereich, wird auch ihre Aufgabe in The Machine verschoben. Todoist wird nie mit einer Work Fleet geteilt.

## Auf beiden Seiten erledigt

- In Todoist erledigt: Die Aufgabe in The Machine wird automatisch geschlossen. Mit **Rückgängig** öffnest du sie wieder. Wenn du eine wiederkehrende Aufgabe in Todoist erledigst, wird ihre Aufgabe in The Machine für diesen Termin geschlossen. Verschiebst du sie auf einen anderen Tag, wird auch ihre Aufgabe verschoben.
- In Todoist wieder geöffnet: Auch die Aufgabe in The Machine wird wieder geöffnet.
- Neuer Titel oder neues Fälligkeitsdatum in Todoist: Die Aufgabe in The Machine wird entsprechend aktualisiert.
- In Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt. Verschiebst du sie auf heute oder einen früheren Tag, wird die zurückgestellte Aufgabe wieder angezeigt. Eine Aufgabe mit **Später senden** behält ihre Uhrzeit.
- In Todoist gelöscht: Die Aufgabe in The Machine bleibt bestehen, ist aber nicht mehr mit der Todoist-Aufgabe verknüpft.

## Deine Aufgaben in Todoist

Deine offenen Aufgaben erscheinen auch in Todoist, einschließlich zurückgestellter und wartender Aufgaben, samt Titel und Fälligkeitsdatum: private Aufgaben in einem Projekt namens **Privat - The Machine**, Arbeitsaufgaben in **Arbeit - The Machine**. Du kannst diese Projekte umbenennen. Eine Aufgabe, deren Bereich noch unklar ist, wird dem Arbeitsbereich zugeordnet und verschoben, sobald ihr Bereich feststeht.

Im kostenlosen Todoist-Tarif landen Aufgaben im Eingang, wenn kein Platz für ein weiteres Projekt ist. Das gilt auch, sobald du das Projekt teilst. Jede Aufgabe enthält in der Beschreibung einen Link **In The Machine öffnen**. Eine Kopie ohne diesen Link erhält stattdessen das Label **Machine**.

Wenn du eine Aufgabe zurückstellst, bleibt ihre Kopie offen und wird auf den Tag verschoben, an dem sie wieder angezeigt wird. Wartet die Aufgabe auf andere, wird ihre Kopie auf den Zeitpunkt verschoben, an dem du nachfassen solltest. Die ursprüngliche Frist bleibt in The Machine und bei Pro und Business auch im Fristenfeld von Todoist erhalten, außer du hast dort bereits eine Frist festgelegt.

In jedem Projekt erstellt deine Machine drei Abschnitte, in derselben Reihenfolge wie deine Aufgaben in The Machine: oben **Braucht dich**, dann **Wartend**, dann **Später** (zurückgestellt), jeweils mit dem Datum, an dem die Aufgabe wieder angezeigt wird. Diese Abschnitte werden einmal erstellt und nie gelöscht. Deine eigenen Abschnitte bleiben unverändert. Ziehst du eine Kopie an eine andere Stelle, bleibt sie dort, bis ihre Aufgabe in einen anderen Abschnitt verschoben wird.

Eine Kopie, die für eine geplante Benachrichtigung zurückgehalten wird, bleibt offen und erhält dieses Datum, bis die Aufgabe geschlossen wird oder die Zurückhaltung endet. Andernfalls wird eine Aufgabe, die erledigt aussieht, in Todoist abgehakt und wieder geöffnet, falls sie erneut ansteht. Ein neuer Titel hier wird auch für die Kopie übernommen, außer du hast den Titel inzwischen in Todoist geändert. In diesem Fall gilt deine Änderung.

Die Nachrichten zur Aufgabe bleiben hier. Ein Projekt namens **The Machine**, das schon vorher bestand, wird zu **Arbeit - The Machine**, einschließlich seiner Aufgaben.

- Eine Kopie in Todoist auf einen späteren Tag verschoben: Die Aufgabe in The Machine wird bis dahin zurückgestellt, ihr Fälligkeitsdatum bleibt aber unverändert.
- Hier erledigt oder als **Nicht nötig** markiert: Die Aufgabe wird auch in Todoist erledigt, selbst wenn es eine deiner eigenen Aufgaben ist. Mit **Rückgängig** öffnest du sie dort wieder. In Todoist wird nichts gelöscht.
- Die Kopie in Todoist gelöscht: Die Aufgabe in The Machine wird als **Nicht nötig** geschlossen. Mit **Rückgängig** kannst du das rückgängig machen.
- Eine Aufgabe in ein geteiltes Projekt verschoben oder einer anderen Person zugewiesen: Deine Machine ändert sie nicht mehr.
- In Todoist erledigt: Die Aufgabe wird auch hier geschlossen, wie bei deinen eigenen Aufgaben.

Wenn mehrere Aufgaben-Apps verbunden sind (Todoist und Microsoft To Do oder zwei Todoist-Konten), erhält jede App alle Aufgaben. Wenn du eine Aufgabe in einer App erledigst, wird sie hier und auch in den anderen Apps geschlossen.

Um das zu beenden, deaktiviere **Aufgaben hinzufügen und abschließen** unter **Details**. Deine Aufgaben werden weiterhin übernommen. Wenn du die Option wieder aktivierst, werden nur Aufgaben, die du ab dann auswählst, an Todoist übertragen.

## Todoist verbinden

1. Öffne im Dashboard **Verbindungen**, **+ Hinzufügen** und Todoist. Auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen** und Todoist. Auf deinem eigenen Computer musst du deine Machine zuerst mit deinem Konto koppeln.
2. Drücke **Mit Todoist anmelden** und erlaube den Zugriff.
3. Kehre zu The Machine zurück. Die Anmeldung wird sofort überprüft und dein Todoist-Konto wird angezeigt.

Du wirst nicht gefragt, ob es um Arbeit oder Privates geht. Auf der Karte steht **Arbeit und Privates**.

## Stattdessen einen API-Token einfügen

Unter **Oder füge einen API-Token ein** drückst du auf **Token holen**. Todoist öffnet **Einstellungen**, **Integrationen**, **Entwickler**. Kopiere deinen API-Token, füge ihn ein und drücke **Verbinden**. Auf deinem eigenen Computer fragt `assistant connect todoist` ebenfalls danach.

## Todoist entfernen

- Öffne im Dashboard **Verbindungen**, Todoist, **Details** und dann **Trennen**. Bereits übernommene Aufgaben bleiben erhalten und in Todoist ändert sich nichts. Deine Machine vergisst die Anmeldung.
- Auf einer gehosteten Machine kannst du Todoist auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.

## Zugriff in Todoist widerrufen

Öffne in Todoist **Einstellungen**, **Integrationen**, **Verbunden** und entferne dann The Machine. Wenn du einen Token eingefügt hast, setze ihn unter **Entwickler** zurück.
