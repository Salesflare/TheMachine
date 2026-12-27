---
title: Pagina’s
area: graph
summary: Privépagina’s die je zelf vormgeeft, met je borden, to-do’s en agenda, cijfers van je gekoppelde services, tabellen uit je berichten en je eigen tekst.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Pagina’s** is een experiment. Als je dit inschakelt voor je Machine, verschijnt het in de zijbalk. Pagina’s zijn privé.

## Een pagina maken

Kies **Nieuwe pagina**. Beschrijf in het veld onderaan wat de pagina moet laten zien, in welke taal je maar wilt. Bijvoorbeeld: "onze zichtbaarheid in AI vergeleken met twee concurrenten" of "een tabel met offertes voor de tuin". Je kunt ook meteen beginnen met schrijven. Je kunt in de chat van een to-do ook om een pagina vragen.

Je Machine maakt op basis daarvan de best mogelijke pagina. Daarna kun je die aanpassen. "Onze twee grootste concurrenten" wordt opgezocht in de cijfers. Als je Machine iets terugvraagt, antwoord je in hetzelfde veld.

Een pagina kijkt eerst naar wat je Machine zelf bijhoudt: je borden, projecten, mensen, to-do’s, doelen, routines en agenda. Zeg bijvoorbeeld "wie doorloopt de testerpipeline" en de pagina vindt het juiste bord, ook als de naam anders is geformuleerd. De pagina laat vervolgens zien:

- hoeveel projecten er in elke fase zitten en hoelang ze daar gemiddeld al zijn
- wie naar een andere fase is gegaan, van welke fase naar welke en wanneer
- wie in de hele periode niet verder is gekomen
- wie de laatste fase heeft bereikt en hoeveel dagen dat heeft geduurd

Heb je meerdere borden, kies dan een ander bord naast de periode. De hele pagina gaat dan over dat bord. Een naam die de pagina zelf heeft gekozen, verandert mee. Een naam die je zelf hebt gegeven, blijft hetzelfde. Als je op de naam van een project klikt, wordt het project geopend.

Wat de pagina al weet, verschijnt meteen. Het opzoeken in je berichten, notities en meetings duurt langer, soms een paar minuten. De pagina en de onderdelen krijgen meteen een naam. Elk onderdeel wordt ingevuld zodra het klaar is. Boven het veld zie je waar de pagina mee bezig is, met **Stoppen**.

Je kunt de pagina verlaten, de app sluiten of ondertussen verder aanpassen. Typ iets anders in het veld en de pagina neemt dat mee. In de lijst staat **Wordt gemaakt** bij de pagina. Je krijgt een melding wanneer die klaar is, als je de pagina niet bekijkt. Er wordt steeds één pagina tegelijk gemaakt.

Als iets niet te vinden is, vertelt de pagina wat er ontbreekt. Als er mogelijk meer resultaten zijn dan de pagina heeft gevonden, meldt die dat ook. Onder elke tabel staat hoeveel berichten ervoor zijn gelezen en uit welke periode. Stopt de pagina terwijl er nog onderdelen moeten worden ingevuld, dan blijven de gevonden resultaten staan. Met **Doorgaan** gaat de pagina verder met de rest. Als je de limiet van je AI-abonnement bereikt, wacht de pagina en gaat die daarna vanzelf verder. Aanpassingen waarvoor niets hoeft te worden opgezocht, blijven gewoon mogelijk.

Met het veld pas je alleen de pagina aan. Voor advies of een taak, zoals "mail dit elke maandag", biedt de pagina **Openen in chat**. Daarmee maak je een nieuwe to-do met je zin alvast ingevuld. Die wordt pas uitgevoerd als je de to-do toevoegt.

## De pagina aanpassen

Beschrijf in hetzelfde veld wat je wilt aanpassen: "afgelopen 90 dagen", "zet de tabel bovenaan" of "verwijder de bronnen". Je kunt de pagina ook zelf aanpassen:

- **Periode**: kies een periode onder de naam van de pagina. Een grafiek kan een eigen periode hebben in het menu ⋯.
- **Vergelijken**: voeg maximaal drie concurrenten toe aan een grafiek. Tik op × om er een te verwijderen.
- **⋯** op een blok: sleep het blok om het te verplaatsen of tik erop om het te verplaatsen, een andere naam te geven of te verwijderen. Je kunt een grafiek ook als tabel weergeven.
- **Je eigen tekst**: typ onder het laatste blok. Regels die met een streepje beginnen, worden een lijst. Met **Voeg openstaande items toe aan To-do's** in het menu ⋯ van de lijst maak je er to-do’s van.
- **Tabellen**: tik op een cel in een tabel die uit je berichten is gemaakt om de inhoud aan te passen. Jouw versie blijft staan.
- **Volgorde**: zeg bijvoorbeeld "sorteer op datum". De nieuwste staan dan bovenaan, of de eerstvolgende als alles nog moet gebeuren. Zeg "oudste eerst" om de volgorde om te draaien.

**Merken in AI-antwoorden** en **Per AI-model** tonen het gemiddelde van de gekozen periode en of dat hoger of lager is dan in de periode daarvoor. Als er te weinig dagen zijn voor een eerlijke vergelijking, staat dat in de cel. Een service die per AI-model alleen het nieuwste cijfer geeft, toont alleen dat cijfer.

Als er niets verandert, legt het veld uit waarom: de pagina laat dit al zien, een pagina kan dit niet (en wat wel kan), of er is niets gevonden over wat je vroeg.

Elke aanpassing heeft **Ongedaan maken**. Als je zin op dat moment niet te begrijpen is, verandert er niets en blijft de tekst in het veld staan, zodat je het opnieuw kunt proberen.

## Waar de informatie vandaan komt

Wat je Machine zelf bijhoudt, wordt elke keer dat je de pagina opent opnieuw berekend op basis van je eigen gegevens, zonder AI. Verplaatsingen op een bord zijn bekend vanaf de eerste die is opgeslagen. Onder de naam van de pagina staat vanaf wanneer. Is een periode verder terug in de tijd, dan is er niets om mee te vergelijken. De pagina toont daarom alleen wat er is opgeslagen.

Cijfers komen van de services die je hebt gekoppeld, zoals Rankshift, Trakkr, Stripe of Salesforce. Ze worden elke keer dat je de pagina opent opnieuw opgehaald. Tabellen worden gemaakt op basis van je berichten, notities en meetings, die op woorden en betekenis worden doorzocht.

Elke rij komt uit berichten die je Machine opnieuw kan vinden. Cijfers die niet in die berichten staan, worden weggelaten. Als je een pagina opent, wordt een tabel die ouder is dan een dag opnieuw ingelezen als de berichten zijn veranderd. Een pagina maken leest alleen gegevens: er wordt nooit iets verstuurd, aangepast of anders geopend.

Tik op de regel onder de naam van de pagina om de bronnen te bekijken en te zien hoe actueel ze zijn. Je browsergeschiedenis wordt nooit gebruikt.

Terwijl een doel [experimenten](experiments.md) uitvoert, kan een pagina ook de vragen tonen die je service voor AI-zichtbaarheid stelt. De vragen waarin je het minst wordt genoemd, staan bovenaan.

Als een pagina een service nodig heeft die je nog niet hebt gekoppeld, staat erbij welke service dat is. Koppel die daar. Zodra de eerste gegevens zijn opgehaald, wordt de pagina vanzelf ingevuld.
