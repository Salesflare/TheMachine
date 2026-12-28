---
title: Beloftes
area: cards
summary: Wat je hebt beloofd en wat anderen jou hebben beloofd. Wordt automatisch bijgehouden.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Houd bij wat je hebt beloofd en wat anderen jou hebben beloofd. Je Machine herkent beloftes in je berichten automatisch.

## Waar je ze vindt

Onder **Beloftes** op de pagina To-do's:

- Wat jij hebt gezegd dat je gaat doen, en voor wie: **Jouw beloftes**.
- Wat anderen hebben gezegd dat ze gaan doen: **Aan jou beloofd**.

Bij elke belofte staat een menu **⋯**:

- **Doe het** bij jouw beloftes: de belofte wordt meteen een to-do en je Machine bereidt die voor. **Herinneren** bij hun beloftes: je Machine maakt een korte opvolgmail als concept op de plek waar ze het hebben beloofd. Jij blijft op de lijst. Er verschijnt een korte melding dat de mail onderweg is, met **Open to-do**, en bij de belofte staat ‘nu een to-do’. Er wordt niets verstuurd totdat jij dat doet. Een belofte die al een to-do is, opent die to-do.
- **Als gedaan markeren**: de belofte is nagekomen.
- **Gaat niet door**: het gaat niet gebeuren, dus je Machine houdt de belofte niet langer bij en maakt er geen to-do van.

Een open belofte wordt rond de datum ook automatisch een to-do: die van jou de ochtend ervoor, zodat je een dag hebt om het te doen; die van iemand anders de ochtend erna, als de belofte nog openstaat. De belofte staat ook op de betreffende dag in de [Agenda](calendar.md). Een belofte die nu een to-do is, bevat een link naar die to-do. Als je **Als gedaan markeren** of **Gaat niet door** kiest, wordt ook die to-do gesloten. Wanneer je Machine ziet dat de belofte is nagekomen, worden beide gesloten en verschijnt er een melding.

Een antwoord waarin iemand alleen belooft het werk te doen, zoals ‘Ik stuur de bestanden uiterlijk dinsdag’, voltooit de to-do niet. De to-do blijft open met die datum en de belofte bevat een link ernaartoe. Je ziet dit in de controle voordat je het bericht verstuurt. Bewerk je het bericht eerst, dan verwijdert je Machine bij het versturen de oude belofte en datum. Daarna controleert hij wat je hebt verstuurd en voegt hij de belofte en datum toe die nog in je bericht staan.

Heb je iets terug beloofd, zoals een gratis maand zodra ze hun opmerkingen sturen? Dan is dat één to-do: die wacht op hun deel en vermeldt dat jouw deel daarna komt. Zodra hun deel binnen is, is jouw deel aan de beurt.

Is de belofte al nagekomen, bijvoorbeeld met een antwoord dat je hebt verstuurd of in een meeting? Dan wordt die automatisch gesloten, zonder to-do.

Wanneer iemand antwoordt op een belofte die diegene heeft gedaan, blijft de belofte open totdat uit het antwoord blijkt dat die is nagekomen. Een ‘Zeker’ of een gedeeltelijke uitvoering is niet genoeg. Staat er een herinnering klaar om te versturen, dan wordt die geannuleerd en blijft de to-do open met de melding ‘Ze hebben opnieuw geschreven’. Een automatisch afwezigheidsbericht verandert niets.

Krijgt de belofte een latere datum, bijvoorbeeld ‘toch volgende week’? Dan wordt dezelfde belofte verplaatst, samen met de to-do. Er komt geen tweede to-do bij. Op de pagina van de belofte staan de nieuwe datum en het nieuwere bericht.

Een belofte zonder datum krijgt een dag voor **opvolging**: drie dagen nadat jij die hebt gedaan, of een week nadat iemand anders die heeft gedaan. Staat de belofte dan nog open? Dan wordt die een to-do.

Bij beloftes uit Slack staat de naam van de persoon.

Ook een belofte per e-mail van iemand aan wie je nooit eerder hebt geschreven, wordt bijgehouden. Die krijgt het label **niet-geverifieerde afzender**: het is alleen hun woord. De to-do begint met ‘Niet geverifieerd: je hebt die persoon niet eerder gemaild.’

## Terugbetalingen

Wanneer een winkel, luchtvaartmaatschappij, verhuurder of verzekeraar je geld terug belooft, zoals een terugbetaling voor een geannuleerde bestelling of een goedgekeurde claim, houdt je Machine het bedrag, de betaler en de verwachte datum bij. De belofte staat onder **Aan jou beloofd**. Dit gebeurt alleen als het bericht alle drie vermeldt.

Komt het geld eerst terug, bijvoorbeeld via een e-mail met ‘terugbetaling verwerkt’, een melding van een betaaldienst of een melding van je bankapp op je telefoon? Dan wordt de belofte automatisch gesloten, zonder to-do.

Is het geld die dag nog niet binnen? Dan verschijnt er één discrete to-do: ‘Vraag de terugbetaling van €42 van … na’, met een korte e-mail waarin het bestel- of zaaknummer staat. Er wordt niets verstuurd totdat jij dat doet. Gaat het om een boeking voor een van je [Reizen](calendar.md#your-next-trip-above-your-to-dos), dan kan de naam van de reis in de to-do staan. Komt het geld alsnog binnen, dan wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je die een dag terug.

In het [weekoverzicht](weekly-recap.md) staan de nagekomen en open beloftes. Op je eigen computer geeft `assistant promises` ze weer in een terminal.
