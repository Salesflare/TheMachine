---
title: Overdrachten
area: fleet
summary: Deel een to-do met een teamgenoot of draag hem met **Overdragen…** over aan diens Machine. Volg later op of neem hem terug.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Een to-do overdragen

1. Open bij de to-do **…**, kies **Overdragen…** en selecteer **Een teamgenoot**.
2. Kies aan wie je de to-do wilt overdragen, controleer wat er meegaat (× betekent dat een onderdeel niet meegaat) en voeg een notitie toe. Er gaat niets mee uit een persoonlijk account of van een ander bedrijf.
3. Verstuur de to-do. Diens Machine toont hem als een to-do.

Diens Machine stuurt een melding naar diens telefoon of Telegram. Is geen van beide ingesteld, dan stuurt de Machine één e-mail met wie de to-do heeft overgedragen, de titel en een link. Bekijk [Meldingen](notifications.md).

Een Intercom-gesprek gaat ook mee. Als diens Machine dezelfde Intercom-werkruimte kan lezen, opent **Bericht lezen** het gesprek en komt diens antwoord terug in Intercom. Zo niet, dan bevat de to-do een link naar het gesprek.

Zolang je wacht, staat op de to-do wat je hebt gevraagd en wanneer ("Gevraagd aan Pat op di 3 nov: …"), maar alleen als dat iets toevoegt aan de titel. De to-do staat onder **Komt later terug**, met de status "Bij Pat · wacht op antwoord" en een opvolgdatum. Met **Nu opvolgen** maak je een kort herinneringsbericht voor Pat dat je zelf kunt versturen. Met **Tijd wijzigen** verzet je de opvolging.

Kan de Machine van Pat geen melding sturen, dan staat op de to-do: "Pat krijgt geen melding. Laat het Pat weten." Laat het Pat zelf weten. Deze regel verdwijnt zodra Pat meldingen inschakelt.

De to-do komt alleen weer bovenaan als er iets te beslissen is: Pat heeft geantwoord, de to-do geweigerd of afgerond, de overdracht is mislukt of er is een deadline. De opvolging hangt af van de deadline: een paar uur voor vandaag, de werkdag ervoor als het binnenkort is, de volgende ochtend als het dringend is en anders na 3 werkdagen.

Als de to-do terugkomt voor opvolging, staat er "Nog steeds bij Pat". Met **Nu opvolgen** maak je op de to-do een kort herinneringsbericht voor Pat, op de plek waar je erom hebt gevraagd (Slack, WhatsApp, Telegram of e-mail). Er wordt niets verstuurd totdat je **Versturen** kiest. Daarna wacht de to-do weer op Pat. Als geen van de gekoppelde apps Pat een bericht kan sturen, wordt de chat geopend en staat daar waarom. **Terugnemen** en **Overdragen aan iemand anders** vind je onder **…**, via **Overdragen…**.

In de chat van de to-do zie je wanneer die is verstuurd ("Overgedragen aan de Machine van Pat · 14:02") en wat er terugkwam: geaccepteerd, geweigerd (met diens notitie) of afgerond. Heeft Pat nog niet geantwoord, dan kun je **Als gedaan markeren**, **Snoozen** of **Niet nodig** kiezen. Wil je Pat herinneren of de to-do terugnemen, zeg dat dan in de chat.

Als de overdracht niet is verstuurd, staat dat op de to-do en in de chat, met **Opnieuw proberen**.

## Wat de ander ziet

Alleen die to-do: je verzoek, je notitie, de deadline en contactgegevens, plus kopieën van de berichten die meegaan (maximaal drie, zonder bijlagen). Niet je mailbox of andere to-do's. De ander kiest **Accepteren** of **Weigeren**.

Zodra de ander de to-do accepteert, is die van die persoon. Jouw to-do is afgerond, of wacht op het resultaat als er een **Klaar als** bij staat. Jullie werken niet allebei aan dezelfde to-do. Wil je iemand ernaar laten kijken terwijl de to-do van jou blijft, gebruik dan [Vraag om review](ask-to-review.md).

## Aan iemand anders overdragen

Zolang een teamgenoot de to-do heeft, staat dat in één regel ("Bij Pat · wacht op antwoord"). Onder **…**, via **Overdragen…**, vind je **Terugnemen** en **Overdragen aan iemand anders**. Met **Terugnemen** krijg je de to-do terug. De Machine van Pat krijgt bericht en diens antwoord heeft er geen invloed meer op.

Met **Overdragen aan iemand anders** open je het overdrachtsformulier. Je kunt het ook in de chat van de to-do zeggen ("deze moet naar Kim"). Op de to-do staat dan "Nog steeds bij Pat tot je hem naar Kim verstuurt", met **Bekijk overdracht aan** Kim.

Een to-do wordt maar één keer aan elke teamgenoot overgedragen. Zolang Pat de to-do heeft, is Pat opnieuw kiezen in het overdrachtsformulier een opvolging. Met **Even polsen** maak je hetzelfde herinneringsbericht, met een regel van jezelf als je die toevoegt.

**Terugnemen van** Pat is standaard ingeschakeld. Schakel dit uit om de to-do bij jullie allebei te laten staan. Er wordt niets verstuurd totdat je **Overdragen** kiest. De Machine van Pat krijgt bericht en diens kopie van de to-do verdwijnt.

## Als de ander weigert

De ander kan aangeven waarom: de to-do is niet voor die persoon, is al afgerond of er is deze week geen tijd voor. Kies daarna **Zelf doen**, **Snoozen** of **Als gedaan markeren**, of kies onder **…** voor **Overdragen aan iemand anders**. Hetzelfde geldt als de ander niet op tijd antwoordt. Met **Zelf doen** wordt de to-do weer van jou en staat die onder Voor jou.

De to-do komt ook weer bij je terug als de ander die heeft geaccepteerd en later **Niet nodig** kiest. Updates die 's nachts binnenkomen, zie je zodra je dag begint.

## Iemand buiten het Network

Kies **Via e-mail**. Je Machine stelt een e-mail op die je zelf verstuurt. Terwijl je typt, stelt de Machine eerst mensen uit je Fleet voor en daarna mensen bij je bedrijf. Voeg een taakpagina toe zodat die persoon met één tik kan antwoorden. Bekijk [Taakpagina's](task-pages.md).

Dit kan alleen voor werkto-do's. Selecteer wat je wilt meesturen: een paar regels over de to-do, het concept, links en bestanden. Persoonlijke content en content die alleen voor jou is, gaat niet mee. Met **E-mail klaarzetten** zet je de e-mail bij de to-do. Lees hem door en verstuur hem daarna vanuit je eigen mailbox. Er wordt niets bijgehouden.

Een to-do uit Intercom of Slack heeft geen eigen mailbox. De e-mail wordt daarom verstuurd vanuit je Werk-mailbox.

Daarna houdt de to-do de belofte bij totdat de ander antwoordt dat die is afgerond, of totdat je de to-do als gedaan markeert. De e-mail eindigt met "Neem dit op in je eigen Machine". Meldt de ander zich via die link aan, dan kan die persoon lid worden van je Fleet en wordt de to-do overgezet naar diens Machine. Je kunt die regel uitschakelen via **Instellingen**, onder Fleet.
