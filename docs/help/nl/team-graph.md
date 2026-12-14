---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, zoals in een CRM. Wat je wel en niet deelt en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, zoals in een gedeelde CRM. Dit is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze e-mails mag delen en de medewerkers hierover heeft geïnformeerd. Iedereen kan zien of delen is ingeschakeld.

Als de Werkmail of Werkagenda van iedereen verplicht wordt, wordt delen ook ingeschakeld. Iedereen kiest daarna bij **Je koppelingen** wat er nog meer wordt gedeeld. De eerste keer dat een nieuwe teamgenoot iets deelt, gebeurt dat pas na een uur. Zo heeft diegene eerst de tijd om iets privé te houden.

## Je koppelingen

Bij **Je koppelingen** onder **Wat gedeeld wordt** staat elke koppeling met een schakelaar. Werkgerelateerde koppelingen op het domein van je Fleet staan standaard aan. Koppelingen op het domein van een ander bedrijf staan standaard uit en hebben de melding ‘Ander bedrijf, niet gedeeld’. Persoonlijke koppelingen worden nooit gedeeld. Als je een koppeling uitzet, wordt alles wat ermee is gedeeld weer verwijderd.

Een agenda van iemand anders die je via je eigen login leest, staat onder de eigen naam als persoonlijk.

Ook binnen een ingeschakelde koppeling wordt elke thread apart beoordeeld. De Slack van je bedrijf telt alleen als contact met collega's. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke, alleen voor collega's bedoelde, gevoelige en automatische threads blijven privé, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** de **Werkmail** en **Werkagenda** van iedereen verplicht stellen op het domein van de Fleet, nadat die heeft bevestigd dat het bedrijf de medewerkers hierover heeft geïnformeerd. Werkmail is eigendom van het bedrijf, net als bij elk CRM. Verplichte koppelingen hebben de melding ‘Vereist door de Fleet’ en kunnen niet worden uitgezet. Threads die je privé houdt, blijven privé.

## Wat met het team wordt gedeeld

- Threads met klanten: werkmails met mensen buiten je bedrijf, inclusief bijlagen.
- Meetings met klanten: een korte regel in de **Tijdlijn**, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** jouw kopieën. **Team** toont ook wat teamgenoten met je hebben gedeeld. Kopieën van hetzelfde bericht tellen maar één keer mee, en jouw kopie behoudt de bijbehorende acties. Beweeg de muis over of tik op **via … +3** om te zien welke teamgenoten dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de werkfoto van een persoon, afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een afbeelding uit Google-contacten, WhatsApp, Telegram of Facebook, of een afbeelding die je hebt gewijzigd of verwijderd.
- Op een Team-bord: de meetings, Zoom-notities, Intercom-gesprekken en chats van een project. Gevoelige items, zoals deals, en chats die alleen voor collega's zijn, blijven privé.
- Aantallen en datums voor de [teambrief](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden als een teamgenoot vraagt wie iemand kent of context bij een meeting zoekt. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Team-inzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Wat niet automatisch wordt gedeeld

- Gevoelige threads: over het kopen of verkopen van een bedrijf, investeringen, dealbesprekingen, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs niet dat ze bestaan.
- Automatische e-mails: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en facturen van leveranciers.
- Threads met alleen collega's, persoonlijke e-mails en alles van een persoonlijk account. Persoonlijke items worden nooit gedeeld, ook niet als je op **Team** tikt.
- Alles wat je op **Privé houden** hebt gezet, en borden en projecten die op Alleen jij staan.
- Iemand die voor jou Persoonlijk is, zoals je Familie of Vrienden, en diens e-mails. Een project waar die persoon aan meewerkt, wordt wel met het bord gedeeld, maar zonder die persoon.

Elke thread wordt beoordeeld op basis van de inhoud. Dat kan verkeerd gaan. Controleer wat er gedeeld zou worden en gebruik **Privé houden** om dit aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, wordt een gevoeligheidslabel genegeerd. Controleer dus wie de thread krijgt.

## Een bord delen met specifieke mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en selecteer teamgenoten. Alleen zij krijgen de projecten op het bord, met de volledige tijdlijn: e-mails, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Ook gevoelige items, zoals deals, worden gedeeld.

Persoonlijke threads en threads die alleen voor collega's zijn, blijven privé. Dat geldt ook voor je Familie en Vrienden, automatische e-mails en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Als een project van het bord wordt gehaald, wordt de toegang weer ingetrokken.
- Als je iemand verwijdert of niemand selecteert, wordt het project verwijderd van de Machine van die persoon.
- Tik op het label van een thread en daarna op **Delen met…** om die thread met specifieke mensen te delen. Dit kan ook gevoelige of automatische werkmails bevatten, maar nooit persoonlijke threads of threads die alleen voor collega's zijn.

## Twijfel? Dan wacht het

Als je Machine het niet zeker weet, deelt hij niets. Die threads wachten onder **Deze delen?**, gegroepeerd op soort, bijvoorbeeld ‘Uitwisselingen met partners en aanbieders’. Bij elke groep staat een voorstel:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft alleen voor jou zichtbaar.

Met één tik kies je voor een hele groep. Open een groep om de vinkjes weg te halen bij threads waarover je afzonderlijk wilt beslissen.

Gesprekken over het kopen, verkopen of investeren in een bedrijf en bestuurszaken zijn gevoelig. Ze verschijnen daarom niet hier. Dagelijks werk met een partnerbedrijf geldt als klantwerk.

## Voordat je voor het eerst deelt

Je eerste items worden automatisch gedeeld, een uur nadat je Machine je hierover informeert. Open in dat uur **Fleet** en daarna **Wat gedeeld wordt** om per organisatie te zien welke threads met klanten worden gedeeld. Tik bij een thread op **Privé houden**, of tik op **Nu delen** om alles meteen te delen. Beheerders zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Bij **Fleet** › **Wat gedeeld wordt** zie je alles: aantallen per soort, elke gedeelde thread en waarom die is gedeeld, de threads onder **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het te lezen. Ook **Instellingen** en het label van elke thread verwijzen hiernaartoe.

Een nieuwe thread met een klant wacht een uur voordat hij wordt gedeeld, zodat je nog van gedachten kunt veranderen. Daarna wordt hij binnen een halfuur gedeeld. Het delen ongedaan maken en **Privé houden** instellen, is binnen 5 minuten zichtbaar voor je team.

## Delen ongedaan maken

Tik op het label **Team** van een thread en daarna op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de regels in de tijdlijn, of doet dat zodra hij weer online is. Iemand kan de thread al gelezen hebben.

Als je bij een persoon, organisatie of project **Privé houden** kiest, wordt alles daarvan niet meer gedeeld.

Als je twee threads met hetzelfde bedrijf privé houdt, vraagt je Machine één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan het zien

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. The Machine Network geeft ze door, maar kan ze niet lezen.

## Lid worden en nieuwe apparaten

Een beheerder geeft iedereen één keer toegang. De aanvraag verschijnt bij **To-do's** voor alle beheerders. Het eerste antwoord telt. Daarna is er geen toestemming meer nodig om te delen.

Tot die tijd geven de Graph en Fleet van de nieuwe persoon aan op welke beheerders die wacht. **Van mij** en **Team** verschijnen een paar seconden nadat de aanvraag is goedgekeurd, zonder dat je de pagina opnieuw hoeft te laden.

Een nieuwe Machine van iemand die al toegang heeft, krijgt na 24 uur de Graph van het team. Tot die tijd kunnen beheerders op **Niet van hen** tikken om te voorkomen dat die Graph wordt gedeeld.

## Als iemand vertrekt

Vanaf dat moment krijgt die persoon niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder zet **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws gedeeld.

**Uitzetten** laat staan wat teamgenoten al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine die gegevens. Als delen weer wordt ingeschakeld, controleert iedereen eerst opnieuw wat er wordt gedeeld.

## Stoppen met je eigen werk delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Alles wat via die koppelingen is gedeeld, wordt weer verwijderd.

Zie ook [Fleets](fleet.md) en [Beveiliging en privacy](security-and-privacy.md).
