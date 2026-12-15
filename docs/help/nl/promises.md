---
title: Beloftes
area: cards
summary: Wat je hebt beloofd en wat anderen jou hebben beloofd. Wordt automatisch bijgehouden.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Houd bij wat je hebt beloofd en wat anderen jou hebben beloofd. Je Machine herkent beloftes automatisch in je berichten.

## Waar je ze vindt

Onder **Beloftes** op de pagina To-do's:

- Wat jij hebt beloofd, en aan wie: **Jouw beloftes**.
- Wat anderen hebben beloofd: **Aan jou beloofd**.

Bij elke belofte staat een menu **⋯**:

- **Doe het** bij jouw beloftes: de belofte wordt meteen een to-do en je Machine bereidt die voor. **Herinneren** bij hun beloftes: je Machine maakt een kort opvolgbericht als concept op de plek waar ze het hebben beloofd, terwijl jij op de lijst blijft. Je ziet een korte melding dat het bericht klaarstaat, met **Open to-do**, en bij de belofte staat ‘nu een to-do’. Er wordt niets verstuurd tot jij het verstuurt. Is het al een to-do, dan wordt die geopend.
- **Als gedaan markeren**: de belofte is nagekomen.
- **Gaat niet door**: de belofte wordt niet nagekomen, dus je Machine houdt die niet meer bij en maakt er geen to-do van.

Een open belofte wordt rond de datum vanzelf ook een to-do (jouw belofte de ochtend ervoor, zodat je een dag hebt om die na te komen; hun belofte de ochtend erna, als die nog openstaat) en verschijnt op de betreffende dag in de [Agenda](calendar.md). Is de belofte nu een to-do, dan linkt die naar de to-do. Als je **Als gedaan markeren** of **Gaat niet door** kiest, wordt die to-do ook gesloten. Zodra je Machine ziet dat de belofte is nagekomen, worden beide gesloten en verschijnt er een melding.

Een antwoord waarin je alleen belooft het werk te doen, zoals ‘Ik stuur de bestanden uiterlijk dinsdag’, rondt de to-do niet af. De to-do blijft open met die datum en de belofte linkt ernaar. Voordat je iets verstuurt, staat dit ook in de verzendcontrole. Pas je de tekst eerst aan, dan vervallen de oude belofte en datum. De to-do blijft open tot je Machine ziet dat het werk is gedaan. Een belofte in wat je verstuurt, wordt eraan gekoppeld.

Heb je iets beloofd in ruil, zoals een gratis maand zodra ze hun opmerkingen sturen? Dan is het één to-do: die wacht op hun deel en vermeldt dat jouw deel daarna komt. Zodra hun deel binnen is, ben jij aan de beurt.

Is de belofte al nagekomen, bijvoorbeeld in een antwoord dat je hebt verstuurd of tijdens een meeting? Dan wordt die automatisch gesloten, zonder to-do.

Als iemand antwoordt op een belofte die diegene heeft gedaan, blijft de belofte open tot uit het antwoord blijkt dat die is nagekomen. Een ‘Zeker’ of een gedeeltelijke uitvoering is niet genoeg. Stond er een herinnering klaar om te versturen, dan wordt die geannuleerd en blijft de to-do open met ‘Diegene heeft opnieuw geschreven’. Een automatisch afwezigheidsbericht verandert niets.

Krijg je een latere datum, zoals ‘toch volgende week’? Dan wordt dezelfde belofte verplaatst, net als de bijbehorende to-do. Er komt geen tweede bij. Op de pagina van de belofte staan de nieuwe datum en het nieuwere bericht.

Een belofte zonder datum krijgt een dag voor **opvolging**: drie dagen nadat jij de belofte hebt gedaan, of een week nadat de ander dat deed. Staat die dan nog open? Dan wordt het een to-do.

Bij beloftes uit Slack wordt de naam van de persoon getoond.

Ook een belofte per e-mail van iemand aan wie je nog nooit hebt geschreven, wordt bijgehouden. Die krijgt het label **niet-geverifieerde afzender**: het is alleen hun woord. De to-do begint met ‘Niet geverifieerd: je hebt diegene nog niet eerder geschreven.’

## Terugbetalingen

Als een winkel, luchtvaartmaatschappij, verhuurder of verzekeraar belooft je geld terug te betalen, bijvoorbeeld voor een geannuleerde bestelling of een goedgekeurde claim, houdt je Machine het bedrag, de betaler en de datum waarop het geld binnen moet zijn bij. Je vindt dit onder **Aan jou beloofd**. Alleen als het bericht alle drie duidelijk vermeldt.

Als het geld eerst wordt terugbetaald, bijvoorbeeld via een e-mail met ‘terugbetaling verwerkt’, een melding van een betaaldienst of een melding van je bankapp op je telefoon, wordt de belofte automatisch gesloten, zonder to-do.

Op die datum nog niets ontvangen? Dan verschijnt er een stille to-do: ‘Vraag naar de terugbetaling van €42 bij …’, met een korte e-mail aan de betreffende partij waarin het bestel- of zaaknummer staat. Er wordt niets verstuurd tot jij het verstuurt. Komt het geld alsnog binnen, dan wordt de to-do automatisch gesloten. Met **Ongedaan maken** kun je die een dag lang terugzetten.

In het [wekelijkse overzicht](weekly-recap.md) staan de nagekomen en open beloftes. Op je eigen computer laat `assistant promises` ze zien in een terminal.
