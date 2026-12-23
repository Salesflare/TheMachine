---
title: Organisationen
area: graph
summary: Die Unternehmen in deinen Nachrichten: ihre Seite, die Menschen und Projekte dort und wie du sie hinzufügst, bearbeitest oder zusammenführst.
code: machine/graph/core.py, crm.py, enrichment.py, dashboard.html
order: 3
translated: d6dcb422a36d56b1
---
Unternehmen, erkannt an den Adressen und Namen in deinen Nachrichten. Branche, Größe, Standort und Logo werden automatisch ermittelt. Mehr dazu unter [Organisationsdetails](organization-data.md).

## Die Seite einer Organisation

Sie ist ähnlich aufgebaut wie die Seite einer Person: Logo, Name und Tätigkeit, eine Zeile dazu, wie du mit ihr in Kontakt stehst, dann **Kontakt** (Website und LinkedIn), **Mit dir** (was sie für dich ist), die Menschen dort und ihr **Verlauf**.

Unter **Projekte** stehen offene Projekte zuerst, jeweils mit ihrer Phase. Unter **Dokumente** findest du Dateien, die Personen dort besitzen oder zuletzt bearbeitet haben ([Dokumente](docs.md#on-people-and-projects)). Im Verlauf stehen die Nachrichten der Personen dort, die Intercom-Unterhaltungen von ihrer Domain und die Änderungen an ihren Projekten. Mehr dazu unter [Verlauf](people.md#timeline).

**Frag die Fleet, wer die Organisation kennt** findet über deine Fleet einen Kontaktweg.

## Eine Organisation hinzufügen

Über **Neue Organisation** oben auf der Seite „Organisationen“ oder über **+** in der oberen Leiste auf dem Handy. Gib einen Namen und die Website an. Wenn es in deinem Graph schon eine ähnliche Organisation gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen diese öffnen. Über **Hinzufügen** öffnest du die neue Seite.

Eine von dir hinzugefügte Organisation kannst du über ihr Menü **⋯** löschen, solange ihr keine Personen zugeordnet sind.

## Eine Organisation bearbeiten

Über **Bearbeiten** oben kannst du die Angaben und ändern, was die Organisation für dich ist. Um das Logo zu ändern, klick darauf: **Bild hochladen**, eines der gefundenen Logos auswählen oder **Bild entfernen**. Ein neues Logo wird vollständig im Zuschneiderahmen auf weißem Hintergrund angezeigt, damit auch ein breites Logo hineinpasst. Zieh es und passe die Größe an, dann **Speichern**.

## Zwei Organisationen zusammenführen

Ähnlich aussehende Organisationen werden oben auf der Seite „Organisationen“ gezählt. Über **Prüfen** kannst du sie unter **Gleiche Organisation?** überprüfen: **Zusammenführen** oder **Nicht dieselbe**.

Um zwei Organisationen selbst zusammenzuführen, wähl auf der Seite einer Organisation **⋯** und dann **Gleiche Organisation wie…**. Dadurch wird sie mit ihren Personen, Projekten und Notizen Teil der anderen Organisation.

Über **Website hinzufügen…** kannst du eine weitere Website hinzufügen, zum Beispiel ihre .io neben ihrer .com. Personen mit einer E-Mail-Adresse dieser Domain werden der Organisation zugeordnet. Ihre Angaben werden für jede Website ermittelt.

Die Websites stehen unter **Websites**. Über **Abtrennen** kannst du die Zusammenführung rückgängig machen. Spätere Änderungen an der zusammengeführten Organisation bleiben erhalten.

## Warm-up-Mails

Mails von E-Mail-Warm-up-Tools werden ausgeblendet. Du findest sie unter „Als Warm-up ausgeblendet“ und kannst sie für jede Domain über **Rückgängig** wieder einblenden.
