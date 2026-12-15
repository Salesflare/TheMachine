---
title: Beloftes
area: cards
summary: Wat je hebt beloofd en wat anderen jou hebben beloofd. Wordt automatisch bijgehouden.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Houd bij wat je hebt beloofd en wat anderen jou hebben beloofd. Je Machine herkent zelf beloftes in je berichten.

## Waar je ze vindt

Onder **Beloftes** op de pagina To-do's:

- Wat je hebt beloofd en aan wie: **Jouw beloftes**.
- Wat anderen hebben beloofd: **Aan jou beloofd**.

Bij elke belofte staat een menu **⋯**:

- **Doe het** bij jouw beloftes: de belofte wordt meteen een to-do en je Machine bereidt die voor. **Herinneren** bij hun beloftes: je Machine maakt een kort opvolgbericht als concept op de plek waar ze het hebben beloofd, terwijl jij op de lijst blijft. Je ziet een korte melding dat het eraan komt, met **Open to-do**, en bij de belofte staat "nu een to-do". Er wordt niets verstuurd totdat jij het verstuurt. Is de belofte al een to-do, dan opent die to-do.
- **Als gedaan markeren**: de belofte is nagekomen.
- **Gaat niet door**: het gaat niet gebeuren, dus je Machine houdt het niet langer bij en maakt er geen to-do van.

Een open belofte wordt rond de afgesproken datum ook automatisch een to-do (jouw belofte de ochtend ervoor, zodat je een dag hebt om het te doen; hun belofte de ochtend erna, als die nog openstaat). De belofte staat op die dag in de [Agenda](calendar.md). Is het nu een to-do, dan linkt de belofte ernaartoe. **Als gedaan markeren** of **Gaat niet door** sluit die to-do ook. Zodra je Machine ziet dat de belofte is nagekomen, worden beide gesloten en verschijnt er een melding.

Een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, zoals "Ik stuur de bestanden uiterlijk dinsdag", maakt de to-do niet af. De to-do blijft open met die datum en de belofte linkt ernaartoe. De controle vóór het versturen meldt dit. Bewerk je het antwoord eerst, dan vervallen de oude belofte en datum zodra je het verstuurt. Je Machine controleert daarna de tekst die je hebt verstuurd en voegt de belofte en datum toe die daarin nog worden gedaan.

Iets beloofd in ruil voor iets anders, zoals een gratis maand zodra ze hun opmerkingen sturen? Dat is één to-do: die wacht op hun deel en vermeldt dat jouw deel daarna komt. Zodra hun deel binnen is, is jouw deel aan de beurt.

Al nagekomen, bijvoorbeeld met een antwoord dat je hebt verstuurd of een meeting waarin het is afgehandeld? Dan wordt de belofte automatisch gesloten, zonder to-do.

Als iemand antwoordt op een belofte die diegene heeft gedaan, blijft die open totdat uit het antwoord blijkt dat de belofte is nagekomen. Een "Zeker" of een deel ervan betekent niet dat er iets is nagekomen. Staat er een herinnering klaar om te versturen, dan wordt die geannuleerd en blijft de to-do open met de melding "Ze hebben opnieuw geschreven". Een afwezigheidsbericht verandert niets.

Krijgt de belofte een nieuwe datum, bijvoorbeeld "toch volgende week"? Dan wordt dezelfde belofte verplaatst, net als de bijbehorende to-do. Er komt geen tweede to-do bij. De pagina van de belofte toont de nieuwe datum en het nieuwere bericht.

Een belofte zonder datum krijgt een **opvolgdag**: drie dagen nadat jij de belofte hebt gedaan, of een week nadat de ander dat heeft gedaan. Staat die dan nog open? Dan wordt het een to-do.

Bij beloftes uit Slack staat de naam van de persoon.

Een belofte per e-mail van iemand aan wie je nooit eerder hebt geschreven, wordt ook bijgehouden, met de markering **niet-geverifieerde afzender**: je hebt alleen hun woord. De to-do begint met "Niet geverifieerd: je hebt deze persoon nog niet eerder geschreven."

## Terugbetalingen

Als een winkel, luchtvaartmaatschappij, verhuurder of verzekeraar belooft je geld terug te betalen, bijvoorbeeld na een geannuleerde bestelling of een goedgekeurde claim, houdt je Machine het bedrag, de betaler en de verwachte datum bij. De belofte staat onder **Aan jou beloofd**. Alleen als het bericht alle drie duidelijk maakt.

Komt het geld eerst terug, bijvoorbeeld volgens een e-mail met "terugbetaling verwerkt", een melding van een betaaldienst of een melding van je bankapp op je telefoon? Dan wordt de belofte automatisch gesloten, zonder to-do.

Is het geld die dag nog niet binnen? Dan verschijnt er één rustige to-do: "Vraag naar de terugbetaling van €42 bij …", met een korte e-mail aan de betaler waarin het bestel- of zaaknummer staat. Er wordt niets verstuurd totdat jij het verstuurt. Komt het geld uiteindelijk toch binnen, dan wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je die een dag terug.

De [wekelijkse samenvatting](weekly-recap.md) telt de nagekomen en open beloftes. Op je eigen computer toont `assistant promises` ze in een terminal.
