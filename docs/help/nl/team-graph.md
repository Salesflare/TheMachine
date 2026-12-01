---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, bijvoorbeeld als CRM. Wat er wordt gedeeld, wat privé blijft en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, bijvoorbeeld als gedeelde CRM. Dit is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze e-mail mag delen en dit aan de medewerkers heeft verteld. Iedereen kan zien of delen is ingeschakeld.

Als je voor iedereen de Werkmail of Werkagenda verplicht stelt, wordt delen ook ingeschakeld. Daarna kiest iedereen bij **Je koppelingen** wat er nog meer wordt gedeeld. De eerste keer dat een nieuwe teamgenoot iets deelt, gebeurt dat pas na een uur. Zo kan diegene eerst iets privé houden.

## Je koppelingen

Bij **Wat gedeeld wordt** toont **Je koppelingen** elke koppeling met een schakelaar. Werkgerelateerde koppelingen met het domein van je Fleet staan standaard aan. Koppelingen met het domein van een ander bedrijf staan standaard uit en hebben het label ‘Ander bedrijf, niet gedeeld’. Persoonlijke koppelingen worden nooit gedeeld. Als je een koppeling uitzet, wordt de gedeelde informatie weer ingetrokken.

Een agenda van iemand anders die je via je eigen login leest, staat onder de eigen naam als persoonlijk.

Binnen een ingeschakelde koppeling wordt elke thread nog steeds apart beoordeeld. De Slack van je bedrijf geldt alleen als communicatie met collega's. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke threads, threads met alleen collega's, gevoelige threads en geautomatiseerde threads blijven privé, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** de **Werkmail** en **Werkagenda** van iedereen verplicht stellen voor het domein van de Fleet, nadat die heeft bevestigd dat het bedrijf dit aan de medewerkers heeft verteld. Werkmail is, net als in elk CRM, eigendom van het bedrijf. Verplichte koppelingen krijgen het label ‘Vereist door’ je Fleet en kunnen niet worden uitgezet. Threads die je privé houdt, blijven privé.

## Wat er met het team wordt gedeeld

- Klantthreads: werkmail met mensen buiten je bedrijf, inclusief bijlagen.
- Meetings met klanten: een korte regel in de **Tijdlijn**, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Op de **Tijdlijn** van een pagina toont **Team** elke gebeurtenis één keer, in jouw taal als de Machine van een teamgenoot die heeft gebruikt, met iedereen van wie de gebeurtenis afkomstig is: ‘via Sam, Kim en Lee’.
- Een kleine kopie van het logo van een organisatie en de werkfoto van iemand: afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een foto uit Google-contacten, WhatsApp, Telegram of Facebook, of een foto die je hebt aangepast of verwijderd.
- Op een Team-bord: de meetings, Zoom-notities, Intercom-gesprekken en chats van een project. Gevoelige dingen, zoals deals, en chats met alleen collega's blijven privé.
- Aantallen en datums voor de [teambrief](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden als een teamgenoot vraagt wie iemand kent of om context bij een meeting. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Teaminzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Wordt niet automatisch gedeeld

- Gevoelige threads over het kopen of verkopen van een bedrijf, investeringen, onderhandelingen over deals, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs niet dat ze bestaan.
- Geautomatiseerde e-mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en leveranciersfacturen.
- Threads met alleen collega's, persoonlijke e-mail en alles van een persoonlijk account. Persoonlijke informatie wordt nooit gedeeld, zelfs niet als je op Team tikt.
- Alles wat je hebt gemarkeerd met **Privé houden**, en borden en projecten die op Alleen jij staan.
- Iemand die voor jou persoonlijk is, zoals je Familie of Vrienden, en diens e-mail. Een project waar diegene aan werkt, wordt wel met het bord gedeeld, maar zonder diegene.

Elke thread wordt beoordeeld op onderwerp, en dat kan verkeerd gaan. Controleer wat er gedeeld zou worden en gebruik Privé houden om dit aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, wordt een label ‘gevoelig’ genegeerd. Controleer dus wie de thread krijgt.

## Een bord delen met specifieke mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten erop, met de volledige tijdlijn: e-mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Ook gevoelige dingen, zoals deals, worden gedeeld.

Persoonlijke threads en threads met alleen collega's blijven privé, net als je Familie en Vrienden, geautomatiseerde e-mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Als je een project van het bord verwijdert, wordt de toegang weer ingetrokken.
- Verwijder iemand uit de lijst of kies niemand. De toegang wordt dan ingetrokken op de Machine van die persoon.
- Tik op het label van een thread en daarna op **Delen met…** om één thread met specifieke mensen te delen. Dit kan ook gevoelige of geautomatiseerde werkmail zijn, maar nooit persoonlijke threads of threads met alleen collega's.

## Niet zeker? Dan wacht het

Als je Machine het niet zeker weet, deelt hij de thread niet. Deze threads staan onder **Deze delen?**, gegroepeerd op soort, bijvoorbeeld ‘Uitwisselingen met partners en overzichten’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft alleen voor jou zichtbaar.

Met één tik kies je voor de hele groep. Open een groep om het vinkje weg te halen bij threads waarover je zelf wilt beslissen.

Gesprekken over het kopen, verkopen of investeren in een bedrijf en bestuurszaken zijn gevoelig. Die staan daarom niet hier. Gewoon werk met een partnerbedrijf geldt als klantwerk.

## Voor de eerste keer delen

Je eerste deelactie wordt automatisch uitgevoerd, een uur nadat je Machine je dat heeft verteld. Open in dat uur **Fleet** en daarna **Wat gedeeld wordt** om per organisatie te zien welke klantthreads zouden worden gedeeld. Tik bij een thread op **Privé houden**, of tik op **Nu delen** om alles meteen te delen. Beheerders kunnen zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Bij **Fleet** › **Wat gedeeld wordt** zie je alles: aantallen per soort, elke gedeelde thread en waarom die is gedeeld, de threads onder **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het te lezen. Je vindt hier ook links vanuit **Instellingen** en het label van elke thread.

Een nieuwe klantthread wordt pas na een uur gedeeld, zodat je nog van gedachten kunt veranderen. Daarna wordt hij binnen een halfuur gedeeld. Het intrekken van een deelactie en **Privé houden** zijn binnen 5 minuten zichtbaar voor je team.

## Delen ongedaan maken

Tik op het label **Team** bij een thread en daarna op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de regels ervan in de tijdlijn, of doet dat zodra hij weer online is. Iemand kan de thread al hebben gelezen.

Als je bij een persoon, organisatie of project op **Privé houden** tikt, wordt alles ervan niet meer gedeeld.

Houd twee threads met hetzelfde bedrijf privé en je Machine vraagt één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan het zien?

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. Het Machine Network geeft ze door, maar kan ze niet lezen.

## Deelnemen en nieuwe apparaten

Een beheerder laat iedereen één keer toe. Het verzoek staat bij **To-do's** voor alle beheerders. Het eerste antwoord telt. Daarna is er geen toestemming meer nodig om te delen.

Tot die tijd tonen de Graph en Fleet van de nieuwe persoon op welke beheerders die wacht. **Van mij** en **Team** verschijnen een paar seconden na de toestemming, zonder de pagina opnieuw te laden.

Een nieuwe Machine van iemand die al meedoet, krijgt na 24 uur de Graph van het team. In de tussentijd kunnen beheerders op **Niet van hen** tikken om die Machine buiten de Fleet te houden.

## Als iemand vertrekt

Vanaf dat moment krijgt die persoon niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder zet **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt dan niets nieuws gedeeld.

Met **Uitzetten** behouden teamgenoten wat ze al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** worden de gegevens van alle Machines verwijderd. Als delen later weer wordt ingeschakeld, controleert iedereen eerst opnieuw wat er wordt gedeeld.

## Stoppen met je eigen werk delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij ze verplicht zijn door de Fleet. Wat ze hebben gedeeld, wordt weer ingetrokken.

Zie ook [Fleets](fleet.md) en [Beveiliging en privacy](security-and-privacy.md).
