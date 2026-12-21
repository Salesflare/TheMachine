---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, bijvoorbeeld als CRM. Lees wat wel en niet wordt gedeeld en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, bijvoorbeeld als een gedeeld CRM. Deze functie is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze e-mail mag delen en zijn medewerkers hierover heeft geïnformeerd. Iedereen kan zien of delen aanstaat.

Als je verplicht stelt dat iedereen zijn werkmail of agenda deelt, wordt delen ook ingeschakeld. Daarna kiest iedereen bij **Je koppelingen** wat er nog meer wordt gedeeld. Het eerste deelmoment van een nieuwe teamgenoot wordt een uur uitgesteld, zodat diegene eerst iets privé kan houden.

## Je koppelingen

Bij **Wat gedeeld wordt** zie je onder **Je koppelingen** elke koppeling met een schakelaar. Werk-koppelingen op het domein van je Fleet staan standaard aan. Koppelingen op het domein van een ander bedrijf staan standaard uit en hebben de melding ‘Ander bedrijf, niet gedeeld’. Persoonlijke koppelingen worden nooit gedeeld. Als je een koppeling uitzet, wordt ingetrokken wat ermee is gedeeld.

Een agenda van iemand anders die je via je eigen login kunt lezen, staat onder de eigen naam als persoonlijk.

Binnen een ingeschakelde koppeling wordt elk gesprek nog steeds apart beoordeeld. De Slack van je eigen bedrijf telt alleen als communicatie met collega's. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke gesprekken, gesprekken alleen met collega's, gevoelige gesprekken en geautomatiseerde gesprekken worden niet gedeeld, tenzij je ze zelf deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** verplicht stellen dat iedereen zijn **Werkmail** en **Werkagenda** op het domein van de Fleet deelt, nadat die heeft bevestigd dat het bedrijf de medewerkers hierover heeft geïnformeerd. Werkmail is eigendom van het bedrijf, net als bij elk CRM. Bij verplichte koppelingen staat ‘Vereist door’ met de naam van je Fleet. Je kunt ze niet uitzetten. Gesprekken die je privé houdt, blijven privé.

## Wat er met het team wordt gedeeld

- Klantgesprekken: werkmail met mensen buiten je bedrijf, inclusief bijlagen.
- Meetings met klanten: een korte regel op de Tijdlijn, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** jouw kopieën. **Team** toont ook wat teamgenoten met je hebben gedeeld. Kopieën van hetzelfde bericht tellen één keer mee, en jouw kopie behoudt de bijbehorende acties. Beweeg de muis over **via … +3** of tik erop om alle teamgenoten te zien die dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de werkfoto van een persoon, afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een foto uit Google Contacts, WhatsApp, Telegram of Facebook, en ook geen foto die je hebt gewijzigd of verwijderd.
- Op een teambord: de meetings van een project, Zoom-notities, Intercom-gesprekken en chats. Gevoelige gesprekken, zoals over deals, en chats alleen met collega's worden niet gedeeld.
- Aantallen en datums uit de [teambrief](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden als een teamgenoot vraagt wie iemand kent of om context bij een meeting. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Team-inzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Niet automatisch delen

- Gevoelige gesprekken over het kopen of verkopen van een bedrijf, investeringen, onderhandelingen over deals, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs niet dat ze bestaan.
- Geautomatiseerde e-mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en leveranciersfacturen.
- Gesprekken alleen met collega's, persoonlijke e-mail en alles van een persoonlijk account. Persoonlijke gegevens worden nooit gedeeld, ook niet als je op Team tikt.
- Alles wat je hebt gemarkeerd met **Privé houden**, en borden en projecten die zijn ingesteld op ‘Alleen voor jou’.
- Iemand die voor jou als persoonlijk is aangemerkt, zoals je familie of vrienden, en diens e-mail. Een project waar die persoon aan werkt, wordt wel met het bord gedeeld, maar zonder die persoon.

Elk gesprek wordt beoordeeld op basis van de inhoud, en dat kan misgaan. Controleer wat er gedeeld zou worden en gebruik Privé houden om dit aan te passen. Als je zelf een gesprek met het team of met bepaalde mensen deelt, gaat dat vóór een gevoeligheidslabel. Controleer dus wie er toegang toe krijgt.

## Een bord delen met bepaalde mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten op het bord met de volledige tijdlijnen: e-mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Ook gevoelige projecten, zoals deals, worden gedeeld.

Persoonlijke gesprekken en gesprekken alleen met collega's blijven privé. Dat geldt ook voor je familie en vrienden, geautomatiseerde e-mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Een project dat van het bord wordt gehaald, wordt niet meer gedeeld.
- Als je iemand verwijdert of niemand selecteert, wordt het bord niet meer gedeeld met die persoon en haalt diens Machine het bord op.
- Wil je één gesprek met bepaalde mensen delen? Tik op het label en daarna op **Delen met…**. Dit kan ook gevoelig of geautomatiseerd werkmailverkeer zijn, maar nooit persoonlijke gesprekken of gesprekken alleen met collega's.

## Twijfel? Het wacht

Als je Machine het niet zeker weet, deelt hij niets. De gesprekken blijven staan onder **Deze delen?**, gegroepeerd per soort, zoals ‘Uitwisselingen met partners en makelaars’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een teamgenoot die bij het bord hoort voor gesprekken over investeerders.
- **Privé houden**: het gesprek blijft van jou.

Met één tik kies je voor een hele groep. Open een groep om gesprekken uit te vinken die je afzonderlijk wilt beoordelen.

Gesprekken over het kopen, verkopen of investeren in een bedrijf en zaken voor het bestuur zijn gevoelig. Ze komen daarom niet hier te staan. Dagelijks werk met een partnerbedrijf geldt als klantwerk.

## Voor het eerste deelmoment

Een uur nadat je Machine je dit laat weten, wordt je eerste deelmoment automatisch uitgevoerd. Open in dat uur **Fleet** en daarna **Wat gedeeld wordt** om per organisatie te zien welke klantgesprekken zouden worden gedeeld. Tik bij een gesprek op **Privé houden**, of tik op **Nu delen** om alles meteen te delen. Beheerders kunnen zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Bij **Fleet** › **Wat gedeeld wordt** zie je alles: aantallen per soort, elk gedeeld gesprek en waarom het is gedeeld, gesprekken onder **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het gesprek te lezen. Je vindt hier ook links naartoe in **Instellingen** en bij het label van elk gesprek.

Een nieuw klantgesprek wordt een uur uitgesteld voordat het wordt gedeeld, zodat je tijd hebt om van gedachten te veranderen. Daarna wordt het binnen een halfuur gedeeld. Het delen ongedaan maken en **Privé houden** worden binnen 5 minuten doorgevoerd voor je team.

## Delen ongedaan maken

Tik op het label **Team** bij een gesprek en daarna op **Niet meer delen**. De Machine van elke teamgenoot verwijdert het gesprek, de bijlagen en de regels op de tijdlijn. Als een Machine offline is, gebeurt dat zodra hij weer online is. Iemand kan het gesprek al hebben gelezen.

Als je bij een persoon, organisatie of project **Privé houden** kiest, wordt alles daarvan niet meer gedeeld.

Als je twee gesprekken met hetzelfde bedrijf privé houdt, vraagt je Machine één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan het zien?

Alleen de Machines van je teamgenoten. Alles is end-to-end versleuteld. The Machine Network geeft de gegevens door, maar kan ze niet lezen.

## Toetreden en nieuwe apparaten

Een beheerder laat iedereen één keer toe. Het verzoek verschijnt bij **To-do's** voor elke beheerder. Het eerste antwoord telt. Daarna is delen niet meer afhankelijk van toestemming.

Tot die tijd geeft de Graph en Fleet van de nieuwe persoon aan op welke beheerders die wacht. **Van mij** en **Team** verschijnen een paar seconden nadat het verzoek is goedgekeurd, zonder dat je de pagina opnieuw hoeft te laden.

Een nieuwe Machine van iemand die al is toegetreden, krijgt na 24 uur de Graph van het team. Tot die tijd kunnen beheerders op **Niet van hen** tikken om te voorkomen dat de Graph naar dat apparaat gaat.

## Als iemand vertrekt

Vanaf dat moment ontvangt die persoon niets nieuws. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later weer **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder zet **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws gedeeld.

Met **Uitzetten** behoud je wat teamgenoten al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine die gegevens. Als delen weer wordt ingeschakeld, beoordeelt iedereen eerst opnieuw wat er wordt gedeeld.

## Stoppen met het delen van je eigen werk

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Wat ermee is gedeeld, wordt ingetrokken.

Zie ook [Fleets](fleet.md) en [Beveiliging en privacy](security-and-privacy.md).
