---
title: Overdrachten
area: fleet
summary: Deel een to-do met een teamgenoot of draag die over aan diens Machine met **Overdragen…** op de to-do. Volg later op of neem de to-do terug.
covers: handoffs
code: fleet_requests.py, dashboard.html
order: 3
translated: 39a578de6d90a75f
---
## Een to-do overdragen

1. Open op de to-do **…**, kies **Overdragen…** en selecteer **Een teamgenoot**.
2. Kies aan wie je de to-do wilt overdragen, controleer wat er meegaat (× laat een onderdeel weg) en voeg een notitie toe. Er gaat niets mee uit een persoonlijk account of van een ander bedrijf.
3. Verstuur de to-do. De Machine van de ander toont die als een to-do.

De Machine van de ander stuurt een melding naar diens telefoon of Telegram. Als geen van beide is ingesteld, stuurt de Machine één e-mail met wie de to-do heeft overgedragen, de titel en een link. Zie [Meldingen](notifications.md).

Een gesprek in Intercom gaat ook mee. Als de Machine van de ander dezelfde Intercom-werkruimte kan lezen, opent **Bericht lezen** het gesprek en gaat het antwoord terug naar Intercom. Zo niet, dan bevat de to-do een link naar het gesprek.

In afwachting staat op de to-do wat je hebt gevraagd en wanneer ("Gevraagd aan Pat op di 3 nov: …"), maar alleen als dat iets toevoegt aan de titel. De to-do staat onder **Komt later terug**, met de status "Bij Pat · wacht op antwoord" en een opvolgdatum. Met **Nu opvolgen** maak je een korte herinnering voor Pat die je kunt versturen. Met **Tijd wijzigen** verzet je de opvolging.

Als de Machine van Pat geen meldingen kan sturen, staat er op de to-do: "Pat krijgt geen melding. Laat het Pat weten." Breng Pat zelf op de hoogte. De melding verdwijnt zodra Pat meldingen inschakelt.

De to-do komt alleen weer bovenaan als er iets te beslissen is: Pat heeft geantwoord, geweigerd of de to-do afgerond, de overdracht is mislukt of er is een deadline. De opvolging hangt af van de deadline: een paar uur voor vandaag, de werkdag ervoor als de deadline binnenkort is, de volgende ochtend als het dringend is, en anders na 3 werkdagen.

Als de to-do terugkomt voor een opvolging, staat er "Nog bij Pat". Met **Nu opvolgen** maak je op de to-do een korte herinnering voor Pat, via het kanaal waar je de vraag hebt gesteld (Slack, WhatsApp, Telegram of e-mail). Er wordt niets verstuurd voordat je **Versturen** kiest. Daarna wacht de to-do weer op Pat. Als geen van je gekoppelde diensten Pat een bericht kan sturen, wordt de chat geopend met uitleg. **Terugnemen** en **Overdragen aan iemand anders** vind je onder **…** en daarna **Overdragen…**.

In de chat van de to-do zie je wanneer die is overgedragen ("Overgedragen aan de Machine van Pat · 14:02") en wat er is teruggekomen: geaccepteerd, geweigerd (met diens notitie) of afgerond. Als er nog geen antwoord is, kun je **Als gedaan markeren**, **Snoozen** of **Niet nodig** kiezen. Als je Pat een herinnering wilt sturen of de to-do wilt terugnemen, zeg dat dan in de chat.

Als de overdracht niet is verstuurd, staat dat op de to-do en in de chat, met **Opnieuw proberen**.

## Wat de ander ziet

Alleen die to-do: je verzoek, je notitie, de deadline en contactgegevens, en kopieën van de berichten die meegaan (maximaal drie, zonder bijlagen). Niet je mailbox en ook geen andere to-do's. De ander kiest **Accepteren** of **Weigeren**.

Zodra de ander accepteert, is het diens to-do. Die van jou is gedaan, of wacht op het resultaat als er een **Klaar als** bij staat. Jullie werken niet allebei aan dezelfde to-do. Wil je dat iemand ernaar kijkt terwijl de to-do van jou blijft, gebruik dan [Vraag om review](ask-to-review.md).

## Overdragen aan iemand anders

Zolang een teamgenoot de to-do heeft, staat dat op één regel ("Bij Pat · wacht op antwoord"). Onder **…** en daarna **Overdragen…** vind je **Terugnemen** en **Overdragen aan iemand anders**. Met **Terugnemen** wordt de to-do weer van jou. De Machine van Pat krijgt een melding en het antwoord van Pat heeft daarna geen invloed meer op de to-do.

Met **Overdragen aan iemand anders** open je het overdrachtsformulier. Je kunt het ook zeggen in de chat van de to-do ("deze moet naar Kim"). Dan staat er op de to-do: "Nog bij Pat totdat je de to-do naar Kim verstuurt", met **Bekijk overdracht aan** Kim.

Een to-do wordt maar één keer aan elke teamgenoot overgedragen. Zolang Pat de to-do heeft, is Pat opnieuw kiezen in het overdrachtsformulier een opvolging. Met **Even polsen** maak je dezelfde herinnering, met een regel van jou als je die toevoegt.

**Terugnemen van** Pat staat standaard aan. Zet dit uit als jullie de to-do allebei willen hebben. Er wordt niets verstuurd voordat je **Overdragen** kiest. De Machine van Pat krijgt een melding en Pat's kopie van de to-do verdwijnt.

## Als de ander weigert

De ander kan aangeven waarom: de to-do is niet van diegene, is al gedaan of er is deze week geen tijd voor. Kies daarna **Zelf doen**, **Snoozen** of **Als gedaan markeren**, of kies onder **…** **Overdragen aan iemand anders**. Dat geldt ook als de ander niet op tijd antwoordt. Met **Zelf doen** wordt de to-do weer van jou en staat die onder Voor jou.

## Iemand buiten de Network

Kies **Via e-mail**. Je Machine maakt een e-mailconcept dat je kunt versturen. Terwijl je typt, worden eerst mensen uit je Fleet voorgesteld en daarna mensen van je bedrijf. Voeg een taakpagina toe, zodat de ander met één tik kan antwoorden. Zie [Taakpagina's](task-pages.md).

Alleen voor Werk-to-do's. Vink aan wat je wilt meesturen: een paar regels over de to-do, het concept, links en bestanden. Persoonlijke inhoud en inhoud die alleen voor jou is, wordt niet meegestuurd. Met **E-mail klaarzetten** zet je de e-mail bij de to-do. Lees die en verstuur hem daarna vanuit je eigen mailbox. Er wordt niets bijgehouden.

Een to-do uit Intercom of Slack heeft geen eigen mailbox, dus de e-mail wordt vanuit je Werk-mailbox verstuurd.

Daarna wordt de to-do bijgehouden als een belofte totdat de ander antwoordt dat die is afgerond, of totdat jij de to-do als gedaan markeert. De e-mail eindigt met "Neem dit op in je eigen Machine". Als de ander zich via die link inschrijft, kan diegene lid worden van je Fleet en wordt de to-do overgedragen aan diens Machine. Zet die regel uit via **Instellingen**, onder Fleet.
