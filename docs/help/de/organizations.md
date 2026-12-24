---
title: Organisationen
area: graph
summary: Unternehmen aus deinen Nachrichten: ihre Seite, Kontakte und Projekte sowie wie du sie hinzufügst, bearbeitest oder zusammenführst.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: 7ee170ec5f4e1e4e
---
Unternehmen, erkannt anhand der Adressen und Namen in deinen Nachrichten. Branche, Größe, Standort und Logo werden ermittelt. Mehr dazu unter [Organisationsdetails](organization-data.md).

## Die Seite einer Organisation

Sie ist ähnlich aufgebaut wie die Seite einer Person: Logo, Name und Beschreibung, eine Zeile dazu, wie ihr in Kontakt steht, dann **Kontakt** (Website und LinkedIn), **Mit dir** (was sie für dich ist), die Personen dort und der **Verlauf**.

Unter **Projekte** stehen offene Projekte zuerst, jeweils mit ihrer Phase. Unter **Dokumente** findest du Dateien und Links, die du mit den Personen ausgetauscht hast, sowie Dokumente und Notizen über die Organisation oder diese Personen ([Dokumente](docs.md#on-people-and-projects)). Im Verlauf siehst du Nachrichten der Personen, Intercom-Unterhaltungen über die Domain der Organisation und Änderungen an ihren Projekten. Mehr dazu unter [Verlauf](people.md#timeline).

**Frag die Fleet, wer sie kennt** findet über deine Fleet einen Weg zu ihr.

## Eine Organisation hinzufügen

Wähle oben in „Organisationen“ **Neue Organisation** oder auf dem Handy **+** in der oberen Leiste. Gib einen Namen und die Website ein. Wenn es in deinem Graph bereits eine ähnliche Organisation gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine von dir hinzugefügte Organisation kannst du über das Menü **⋯** löschen, solange ihr keine Personen zugeordnet sind.

## Eine Organisation bearbeiten

Mit **Bearbeiten** oben kannst du die Angaben und ändern, was die Organisation für dich ist. Um das Logo zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Logo oder **Bild entfernen**. Ein neues Logo wird vollständig im Zuschneidekreis auf weißem Hintergrund angezeigt, damit auch ein breites Logo hineinpasst. Zieh es und passe den Zoom an, dann wähle **Speichern**.

## Zwei Organisationen zusammenführen

Ähnlich aussehende Organisationen werden oben in „Organisationen“ gezählt. Mit **Prüfen** kannst du sie unter **Gleiche Organisation?** überprüfen: Wähle **Zusammenführen** oder **Nicht dieselbe**.

Du kannst Organisationen auch selbst zusammenführen: Über **⋯** und **Gleiche Organisation wie…** auf der Seite einer Organisation wird sie Teil einer anderen, zusammen mit ihren Personen, Projekten und Notizen.

Mit **Website hinzufügen…** kannst du eine weitere Website hinzufügen, zum Beispiel die .io-Adresse neben der .com-Adresse. Personen mit einer E-Mail-Adresse unter dieser Domain werden der Organisation zugeordnet. Die Angaben zur Organisation werden für jede Website ermittelt.

Die Websites stehen unter **Websites**. Über **Abtrennen** kannst du die Zusammenführung rückgängig machen. Spätere Änderungen an der zusammengeführten Organisation bleiben erhalten.

## Warm-up-Mails

Mails von E-Mail-Warm-up-Tools werden unter „Als Warm-up ausgeblendet“ ausgeblendet. Für jede Domain gibt es **Rückgängig**.
