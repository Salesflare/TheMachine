---
title: Pagina’s
area: graph
summary: Privépagina’s die je zelf vormgeeft, met je borden, to-do’s en agenda, cijfers van gekoppelde services, tabellen uit je berichten en je eigen tekst.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
**Pagina’s** is een experiment. Als je het inschakelt voor je Machine, verschijnt het in de zijbalk. Pagina’s blijven privé.

## Een pagina maken

Kies **Nieuwe pagina**. Beschrijf in het veld onderaan wat de pagina moet laten zien, in welke taal dan ook, bijvoorbeeld ‘onze zichtbaarheid in AI-antwoorden vergeleken met twee concurrenten’ of ‘een tabel met de offertes voor de tuin’. Of begin gewoon met schrijven. Je kunt ook in de chat van een to-do om een pagina vragen.

Je Machine maakt op basis daarvan de best mogelijke pagina. Daarna kun je die aanpassen. ‘Onze twee grootste concurrenten’ wordt opgezocht in de cijfers. Als je Machine iets terugvraagt, antwoord je in hetzelfde veld.

Een pagina kijkt eerst naar wat je Machine zelf bijhoudt: je borden, projecten, mensen, to-do’s, doelen, routines en agenda. Vraag bijvoorbeeld ‘wie doorloopt de testerpipeline’ en de pagina vindt het juiste bord, ook als de naam andere woorden gebruikt. De pagina laat vervolgens zien:

- hoeveel projecten er in elke fase zitten en hoelang ze daar gemiddeld al in staan
- wie er is verplaatst, van welke fase naar welke en wanneer
- wie gedurende de hele periode niet is verplaatst
- wie de laatste fase heeft bereikt en hoeveel dagen dat duurde

Als je meerdere borden hebt, kun je er naast de periode een ander kiezen. De hele pagina gaat dan over dat bord. Een naam die de pagina zelf heeft gekregen, verandert mee. Een naam die jij hebt gekozen, blijft staan. Als je op de naam van een project klikt, wordt het project geopend.

Het veld past alleen de pagina aan. Voor advies of iets wat je wilt laten doen, zoals ‘stuur dit elke maandag per e-mail’, biedt de pagina **Openen in chat**. Dat maakt een nieuwe to-do met jouw zin ingevuld. Die wordt pas ergens naartoe gestuurd als je hem toevoegt.

## De pagina aanpassen

Beschrijf in hetzelfde veld wat je wilt veranderen: ‘de afgelopen 90 dagen’, ‘zet de tabel bovenaan’ of ‘verwijder de bronnen’. Je kunt de pagina ook zelf aanpassen:

- **Periode**: kies een periode onder de naam van de pagina. Een grafiek kan een eigen periode hebben, via het menu ⋯.
- **Vergelijken**: voeg maximaal drie concurrenten toe aan een grafiek. Met × verwijder je er een.
- **⋯** op een blok: sleep het blok om het te verplaatsen, of tik erop om het te verplaatsen, een andere naam te geven of te verwijderen. Je kunt een grafiek ook als tabel weergeven.
- **Je eigen tekst**: typ onder het laatste blok. Regels die beginnen met een streepje worden een lijst. Met **Voeg openstaande items toe aan To-do's** in het ⋯-menu van de lijst maak je er to-do’s van.
- **Tabellen**: tik op een cel in een tabel die uit je berichten is gemaakt om die aan te passen. Jouw versie blijft staan.
- **Volgorde**: zeg ‘sorteer op datum’. De nieuwste items komen bovenaan, of de items die het eerst aan de beurt zijn als alles nog moet gebeuren. Zeg ‘oudste eerst’ om de volgorde om te draaien.

**Merken in AI-antwoorden** en **Per AI-model** tonen het gemiddelde voor de gekozen periode en of dat hoger of lager is dan in de periode ervoor. Als er te weinig dagen zijn voor een eerlijke vergelijking, wordt dat bij de cel vermeld. Een service die alleen het nieuwste cijfer per AI-model geeft, toont alleen dat cijfer.

Als er niets verandert, vertelt het veld waarom: de pagina laat het al zien, een pagina kan dat niet (en wat wel mogelijk is), of er is niets over gevonden.

Elke wijziging heeft **Ongedaan maken**. Als iets te lang duurt of mislukt, verandert er niets en blijft je zin in het veld staan, zodat je het opnieuw kunt proberen.

## Waar de informatie vandaan komt

Wat je Machine zelf bijhoudt, wordt elke keer dat je de pagina opent zonder AI berekend op basis van je eigen gegevens. Verplaatsingen op een bord zijn bekend vanaf de eerste die is bijgehouden. De regel onder de naam van de pagina geeft aan vanaf wanneer. Voor een periode die verder teruggaat, is er niets om mee te vergelijken. Daarom zie je alleen wat er is bijgehouden.

Cijfers komen van de services die je hebt gekoppeld, zoals Rankshift, Trakkr, Stripe of Salesforce. Ze worden ingelezen elke keer dat je de pagina opent. Tabellen worden gemaakt op basis van je berichten en meetings. Ze worden gevonden op basis van woorden en betekenis, en opnieuw ingelezen als die berichten veranderen.

Tik op de regel onder de naam van de pagina om de bronnen te bekijken en te zien hoe actueel ze zijn. Je browsergeschiedenis wordt nooit gebruikt.

Als er voor een doel [experimenten](experiments.md) lopen, kan een pagina ook de vragen laten zien die je service voor zichtbaarheid in AI-antwoorden stelt, met de vragen waarin je het minst vaak wordt genoemd bovenaan.

Als een pagina een service nodig heeft die je nog niet hebt gekoppeld, staat erbij om welke service het gaat. Koppel die daar. De pagina wordt vanzelf ingevuld zodra de eerste gegevens zijn ingelezen.
