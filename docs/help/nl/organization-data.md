---
title: Organisatiegegevens
area: graph
summary: Branche, omvang, locatie en een logo bij elke organisatie, opgezocht via het webadres.
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## Waar ze vandaan komen

- Op een gehoste Machine worden organisatiegegevens gratis voor je opgezocht.
- Op je eigen computer staat dit uit totdat je een sleutel toevoegt voor een opzoekservice, zoals Apollo, People Data Labs of Hunter. Bekijk de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Alleen het webadres van een organisatie wordt verstuurd, nooit je berichten of met wie je daar contact hebt. Een gehoste Machine of een Machine op The Machine Network zoekt tot 1.000 organisaties per dag op. In andere gevallen zijn dat er maximaal 50. Gegevens worden elke 90 dagen vernieuwd. Gedeelde websites en e-mailproviders, zoals gmail.com, worden nooit opgezocht. Voor personen wordt apart informatie opgezocht: zie [Functietitel en foto](people.md#job-title-and-photo).

Als er bij de opzoeking geen logo wordt gevonden, gebruikt The Machine het pictogram dat de website van de organisatie opgeeft. Dat wordt opgeslagen op je Machine. Geen enkele logoservice komt te weten met wie je zaken doet. Als er zowel een logo als een pictogram is, wordt het vierkante pictogram gebruikt in kleine weergaven, zoals een to-do-regel.

Als de gegevens beschikbaar zijn, worden maximaal 5 specialisaties van de organisatie onder de beschrijving getoond. Je kunt de lijst met organisaties filteren op een specialisatie: **Filteren** en dan **Specialisatie**. Als bij het opzoeken van een persoon ook gegevens over diens bedrijf worden gevonden, worden die ook bij de organisatie ingevuld. De organisatie hoeft dan niet apart te worden opgezocht. Gegevens die in de afgelopen 90 dagen zijn opgezocht, blijven ongewijzigd.

## Foutieve gegevens aanpassen

Op de pagina van de organisatie:

- Kies **Bewerken** om de naam, branche, omvang, locatie, het oprichtingsjaar, de beschrijving, website, LinkedIn, notities en wat de organisatie voor je is aan te passen. Je wijzigingen blijven staan. Maak een veld leeg om de opgezochte waarde weer te gebruiken.
- Kies **Verkeerd bedrijf, details wissen** onder **Bewerken** als de verkeerde organisatie is gevonden.
- **Opnieuw opzoeken** verschijnt zodra de gegevens zijn gewist en haalt actuele gegevens op.
