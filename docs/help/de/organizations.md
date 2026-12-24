---
title: Organisationen
area: graph
summary: Unternehmen aus deinen Nachrichten: ihre Seite, Kontakte und Projekte sowie wie du sie hinzufügst, bearbeitest oder zusammenführst.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: e5677147ceb7cacb
---
Unternehmen, die anhand der Adressen und Namen in deinen Nachrichten erkannt werden. Branche, Größe, Standort und Logo werden ermittelt. Mehr dazu unter [Organisationsdetails](organization-data.md).

## Die Seite einer Organisation

Sie ist ähnlich aufgebaut wie die Seite einer Person: Logo, Name und Tätigkeitsbereich, eine Zeile dazu, wie ihr in Kontakt steht, dann **Kontakt** (Website und LinkedIn), **Mit dir** (was sie für dich bedeutet), die Personen dort und ihr **Verlauf**.

Unter **Projekte** stehen zuerst die offenen Projekte, jeweils mit ihrer Phase. Unter **Dokumente** findest du Dokumente, deren Inhaber Personen aus der Organisation sind oder die sie zuletzt bearbeitet haben ([Dokumente](docs.md#on-people-and-projects)). Im Verlauf findest du Nachrichten der Personen, Intercom-Unterhaltungen von der Organisationsdomain und Änderungen an den Projekten. Mehr dazu unter [Verlauf](people.md#timeline).

**Frag die Fleet, wer sie kennt** findet über deine Fleet einen Einstieg.

## Eine Organisation hinzufügen

Wähle oben in „Organisationen“ **Neue Organisation** oder auf dem Handy **+** in der oberen Leiste. Gib einen Namen und die Website an. Wenn es in deinem Graph bereits eine ähnliche Organisation gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. **Hinzufügen** öffnet die neue Seite.

Eine von dir hinzugefügte Organisation kannst du über ihr Menü **⋯** löschen, solange ihr niemand angehört.

## Eine Organisation bearbeiten

Über **Bearbeiten** oben kannst du die Details und ihre Bedeutung für dich ändern. Um das Logo zu ändern, klicke darauf: **Bild hochladen**, wähle ein dafür gefundenes Bild oder **Bild entfernen**. Ein neues Logo wird vollständig und auf weißem Hintergrund im Zuschneidekreis angezeigt, damit auch ein breites Logo hineinpasst. Ziehe und zoome, um den Ausschnitt anzupassen, und wähle dann **Speichern**.

## Zwei Organisationen zusammenführen

Organisationen, die wie Duplikate aussehen, werden oben in „Organisationen“ angezeigt. Unter **Prüfen** kannst du sie bei **Gleiche Organisation?** als **Zusammenführen** oder **Nicht dieselbe** markieren.

Um Organisationen selbst zusammenzuführen, wähle auf der Seite einer Organisation **⋯** und dann **Gleiche Organisation wie…**. So wird sie mit ihren Personen, Projekten und Notizen Teil einer anderen Organisation.

Mit **Website hinzufügen…** kannst du eine weitere Website hinzufügen, zum Beispiel die .io neben der .com. Personen mit einer E-Mail-Adresse dieser Domain werden der Organisation zugeordnet. Die Details werden für jede Website ermittelt.

Die Websites werden unter **Websites** aufgelistet. Neben jeder gibt es **Abtrennen**, um sie wieder zu entfernen. Spätere Änderungen an der zusammengeführten Organisation bleiben erhalten.

## Aufwärm-Mails

Mails von E-Mail-Aufwärmtools werden unter „Als Warm-up ausgeblendet“ ausgeblendet. Für jede Domain gibt es die Option **Rückgängig**.
