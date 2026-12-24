---
title: Organisatiegegevens
area: graph
summary: Branche, grootte, locatie en logo bij elke organisatie, opgezocht aan de hand van het webadres.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## Waar ze vandaan komen

- Op een gehoste Machine worden organisatiegegevens gratis voor je opgezocht.
- Op je eigen computer staat dit uit totdat je een sleutel toevoegt voor een opzoekdienst, zoals Apollo, People Data Labs of Hunter. Bekijk de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Alleen het webadres van een organisatie wordt verstuurd, nooit je berichten of met wie je daar contact hebt. Een gehoste Machine, of een Machine op The Machine Network, zoekt maximaal 1,000 organisaties per dag op. Anders zijn het er maximaal 50. De gegevens worden elke 90 dagen vernieuwd. Gedeelde websites en e-mailproviders, zoals gmail.com, worden nooit opgezocht. Voor mensen is er een eigen opzoekfunctie. Bekijk [Functietitel en foto](people.md#job-title-and-photo).

Als er bij het opzoeken geen logo wordt gevonden, gebruikt The Machine het pictogram dat de website van de organisatie aangeeft. Dat wordt opgeslagen op je Machine. Geen enkele logoservice komt te weten met wie je contact hebt. Als er zowel een pictogram als een logo is, tonen kleine onderdelen, zoals de regel van een to-do, het vierkante pictogram.

Als de gegevens beschikbaar zijn, worden maximaal 5 specialisaties van de organisatie onder de beschrijving getoond. Je kunt de lijst Organisaties ook filteren op specialisatie: **Filteren** en daarna **Specialisatie**. Als bij het opzoeken van een persoon ook gegevens over diens bedrijf worden gevonden, worden die aan de organisatie toegevoegd. Zo hoeft die niet apart te worden opgezocht. Gegevens die in de afgelopen 90 dagen zijn opgezocht, blijven ongewijzigd.

## Een verkeerde organisatie corrigeren

Op de pagina van de organisatie:

- Kies **Bewerken** om de naam, branche, grootte, locatie, het oprichtingsjaar, de beschrijving, website, LinkedIn, notities en wat de organisatie voor je betekent te wijzigen. Je wijzigingen blijven bewaard. Maak een veld leeg om de opgezochte waarde weer te gebruiken.
- Kies **Verkeerd bedrijf, details wissen** onder **Bewerken** als de verkeerde organisatie is gevonden.
- **Opnieuw opzoeken** verschijnt zodra de gegevens zijn gewist en haalt nieuwe gegevens op.
