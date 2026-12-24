---
title: Organisationsdetails
area: graph
summary: Branche, Größe, Standort und Logo für jede Organisation, ermittelt anhand ihrer Webadresse.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## Woher die Daten stammen

- Auf einer gehosteten Machine werden Organisationsdetails kostenlos für dich ermittelt.
- Auf deinem eigenen Computer ist die Funktion deaktiviert, bis du einen Schlüssel für einen Suchdienst wie Apollo, People Data Labs oder Hunter hinzufügst. Eine Anleitung findest du im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Gesendet wird nur die Webadresse einer Organisation, niemals deine Nachrichten oder wen du dort kennst. Eine gehostete Machine oder eine Machine im The Machine Network führt bis zu 1.000 Abfragen pro Tag durch, alle anderen bis zu 50. Die Daten werden alle 90 Tage aktualisiert. Gemeinsam genutzte Websites und Mailanbieter wie gmail.com werden nie abgefragt. Für Personen gibt es eine eigene Suche: siehe [Berufsbezeichnung und Foto](people.md#job-title-and-photo).

Findet die Suche kein Logo, verwendet The Machine das Symbol, das auf der Website der Organisation angegeben ist. Es wird auf deiner Machine gespeichert. Kein Logo-Dienst erfährt, mit wem du zu tun hast. Wenn beides vorhanden ist, wird in kleinen Ansichten wie der Aufgabenzeile das quadratische Symbol angezeigt.

Wenn die Suche Fachgebiete findet, werden bis zu 5 davon unter der Beschreibung der Organisation angezeigt. Die Liste „Organisationen“ lässt sich nach einem Fachgebiet filtern: **Filtern** und dann **Fachgebiet**. Wenn bei der Suche nach einer Person auch Details zu ihrem Unternehmen gefunden werden, werden diese auch für die Organisation verwendet. Dafür ist keine eigene Suche nötig. Details, die in den letzten 90 Tagen ermittelt wurden, bleiben unverändert.

## Falsche Angaben korrigieren

Auf der Seite „Organisation“:

- **Bearbeiten**, um Name, Branche, Größe, Standort, Gründungsjahr, Beschreibung, Website, LinkedIn, Notizen und deine Beziehung zur Organisation zu ändern. Deine Änderungen bleiben erhalten. Leere ein Feld, um wieder den ermittelten Wert zu verwenden.
- **Falsche Firma, Details löschen** unter **Bearbeiten**, wenn die falsche Firma ausgewählt wurde.
- **Neu nachschlagen** wird angezeigt, sobald die Details gelöscht sind, und ruft neue Daten ab.
