---
title: Organisationsdetails
area: graph
summary: Branche, Größe, Standort und Logo für jede Organisation, ermittelt anhand ihrer Webadresse.
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## Woher die Angaben stammen

- Auf einer gehosteten Machine werden Organisationsdetails kostenlos für dich ermittelt.
- Auf deinem eigenen Computer ist die Funktion deaktiviert, bis du einen Schlüssel für einen Abfragedienst wie Apollo, People Data Labs oder Hunter hinzufügst. In der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) erfährst du mehr.

Übermittelt wird nur die Webadresse einer Organisation, niemals deine Nachrichten oder, mit wem du dort zu tun hast. Eine gehostete Machine oder eine Machine im The Machine Network kann bis zu 1.000 Abfragen pro Tag durchführen, sonst sind es bis zu 50. Die Angaben werden alle 90 Tage aktualisiert. Gemeinsam genutzte Websites und Mailanbieter wie gmail.com werden nie abgefragt. Für Personen gibt es eine eigene Abfrage: siehe [Berufsbezeichnung und Foto](people.md#job-title-and-photo).

Wenn die Abfrage kein Logo liefert, verwendet The Machine das Symbol, das auf der Website der Organisation angegeben ist, und speichert es auf deiner Machine. Kein Logo-Dienst erfährt, mit wem du zu tun hast. Wenn beides vorhanden ist, wird an kleinen Stellen wie der Aufgabenzeile das quadratische Symbol angezeigt.

Wenn die Abfrage Fachgebiete liefert, werden bis zu 5 davon unter der Beschreibung der Organisation angezeigt. Außerdem kannst du die Organisationsliste danach filtern: **Filtern**, dann **Fachgebiet**. Wenn bei der Abfrage einer Person auch Details zu ihrem Unternehmen ermittelt werden, werden diese auch für die Organisation übernommen. Eine eigene Abfrage ist dann nicht nötig. Details, die in den letzten 90 Tagen abgefragt wurden, bleiben unverändert.

## Falsche Angaben korrigieren

Auf der Seite der Organisation:

- Mit **Bearbeiten** kannst du Name, Branche, Größe, Standort, Gründungsjahr, Beschreibung, Website, LinkedIn, Notizen und deine Beziehung zur Organisation ändern. Deine Änderungen bleiben erhalten. Leere ein Feld, um wieder den abgefragten Wert zu verwenden.
- Wähle unter **Bearbeiten** **Falsche Firma, Details löschen**, wenn die falsche Firma ausgewählt wurde.
- Mit **Neu nachschlagen** kannst du neue Details abrufen. Die Option wird angezeigt, sobald die bisherigen Details gelöscht wurden.
