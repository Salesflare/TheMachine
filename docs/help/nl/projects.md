---
title: Projecten
area: graph
summary: Wat er speelt, gevonden in je berichten of handmatig toegevoegd, op borden met fases zoals deals in een CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
Je Machine geeft projecten een naam op basis van waar je berichten over gaan. Berichten die erbij lijken te horen, worden weergegeven als ‘waarschijnlijk onderdeel hiervan’. Als je een project op de eigen pagina hernoemt naar de naam van een ander project, worden de twee samengevoegd. Bij **Bewerken** staat dan dat die naam al in gebruik is. Je kunt projecten ook handmatig uitvoeren, zoals deals in een CRM.

## Een project toevoegen

**Nieuw project** bovenaan een bord, **+ Toevoegen** onder een fase, **Nieuw project** bovenaan de lijst, **+** in de bovenbalk op een telefoon of via de pagina van een persoon of organisatie.

Geef het project een naam, een bord en een fase (of **+ Nieuw bord**: geef het een naam, controleer de fases die The Machine voorstelt, verwijder er een of voeg zelf fases toe. Wanneer je opslaat, komt het project in de eerste fase), een organisatie (zoek in je Graph of **Toevoegen** een nieuwe toe), een waarde, een verwachte sluitingsdatum, personen en notities. Projecten in je Graph met een vergelijkbare naam worden als eerste weergegeven.

## Een project bewerken, winnen of verliezen

- Met **Bewerken** op de projectpagina of **Bewerken** in het **⋯**-menu op het bord (of druk op E) wijzig je al het bovenstaande. **Opslaan** wordt actief zodra er iets is gewijzigd. Een project dat niet op een bord staat, heeft **Zet het op een bord** op de pagina. Als er nog geen borden zijn, wordt er een nieuw bord gemaakt.
- **Gewonnen** of **Verloren**, met de reden, is bedoeld voor een deal: een project met een waarde of verwachte sluitingsdatum, of op een bord waarop er een is. Gewonnen verplaatst het project naar de laatste fase van het bord, Verloren naar Vastgelopen of afgewezen. Andere projecten eindigen met **Gedaan**. Met **Heropenen** maak je dit ongedaan.
- Met **Archiveren** haal je het project van het bord en uit de lijsten. Een nieuw bericht erover zet het terug.
- Met **Verwijderen** verwijder je het definitief. De berichten en personen blijven bestaan.

## Beschrijving

Een of twee zinnen onder de projectnaam: wat het is en hoe het ervoor staat. Je Machine schrijft de beschrijving op basis van de berichten, to-do's, beloftes, feiten en fase van het project. Hij werkt de beschrijving bij als er iets verandert, bijvoorbeeld bij een nieuw bericht, een fasewijziging of winst of verlies. Als er nog niets specifieks te zeggen is, wordt er niets weergegeven.

Je kunt de beschrijving wijzigen via **Beschrijving** onder **Bewerken** van het project. Daarna is de beschrijving van jou: er staat ‘Door jou bewerkt’ en je Machine laat hem met rust. Met **Automatisch bijwerken**, eronder of onder **Bewerken**, geef je de beschrijving weer aan je Machine. Als je de beschrijving leeg opslaat, wordt er niets weergegeven.

Bij een gedeeld Werkproject ziet je team de beschrijving alleen als alles waarop die is gebaseerd ook met hen is gedeeld. Je eigen bewerking blijft alleen voor jou zichtbaar.

## Een project verplaatsen

Sleep het project naar een andere fasekolom, ook als die ver naar beneden loopt. Als je bij de rand van een bord komt dat horizontaal scrolt, scrolt het bord mee. Op een telefoon of met het toetsenbord gebruik je **⋯**, **Verplaatsen naar**. Je verplaatsing blijft staan totdat een nieuwer bericht het project verplaatst.

Met **Fases** bovenaan een bord kies je welke fases je op dat bord wilt zien. Met **Wissen** worden ze allemaal weer weergegeven.

‘4 zonder antwoord in meer dan 10 dagen’ onder een fase: tik erop om alleen die projecten op het bord en in de lijst weer te geven. Tik nogmaals om alles weer te geven.

Op elke kaart staat de volgende stap, waarom het project is verplaatst en wanneer dat gebeurde. In de hoek staat hoelang geleden je voor het laatst contact had, bijvoorbeeld ‘3d’ of ‘vandaag’. Een naam die begint zoals veel andere namen, zoals ‘Verkoop: Acme’ met Acme als organisatie, wordt weergegeven als ‘Acme’.

Als er een gesprek voor dit project is ingepland, vervangt de datum daarvan de eerdere volgende stap. Na het gesprek controleert je Machine de notities en nieuwere berichten op een volgende stap. De oude stap blijft verborgen zolang hij dit controleert. Als je een project zelf verplaatst, blijft de door jou gekozen fase staan. Een controle kan de volgende stap nog wel bijwerken.

De telling van berichten zonder antwoord begint bij het laatste bericht dat je over het project hebt verstuurd. Een nieuwer antwoord zet de telling terug.

## Een project opsplitsen

Als een project meer dan één onderwerp bevat, vraagt **Opsplitsen…** in het **⋯**-menu je Machine om twee tot vier nieuwe projecten voor te stellen. Elk project krijgt een naam, een beschrijving van wat het is en een overzicht van de threads, to-do's en personen die erbij horen. Er verandert nog niets: hernoem de projecten, verplaats items naar een ander deel, laat ze bij het project staan of haal ze eruit en bevestig daarna.

De nieuwe projecten komen op hetzelfde bord en in dezelfde fase te staan en worden met dezelfde mensen gedeeld als het oorspronkelijke project, nooit met meer mensen. Daarna staat op de pagina waarin het project is opgesplitst, met **Ongedaan maken** om alles terug te zetten.

## Eén project per stuk werk

Een project is één stuk werk met dezelfde mensen of één doel, zoals een deal met de partner en klant, of één feest. Berichten van hetzelfde type aan veel verschillende mensen, zoals uitnodigingen, pitches of berichten aan kandidaten, vormen niet samen één project. Iedereen die antwoordt, krijgt een eigen project. Berichten waarop niemand heeft geantwoord, blijven buiten projecten.

Je Machine houdt een nieuw gesprek buiten een project waarin al meerdere van zulke afzonderlijke contacten staan waarmee het gesprek niets gemeen heeft. En als een controle een nieuw project voorstelt voor een mail- of Slack-thread die al bij een project op een bord hoort, blijft de thread bij dat project: één gesprek, één kaart. Je eigen keuzes gaan altijd voor.

Als twee projecten op een bord hetzelfde lijken, kies je **Samenvoegen** of **Allebei houden**. Door samen te voegen, worden de berichten, personen, to-do's en verplaatsingen gecombineerd. De fase die je zelf hebt gekozen blijft behouden, net als de nieuwste volgende stap. Met **Ongedaan maken** zet je de twee projecten terug.

Als een project al veel afzonderlijke contacten door elkaar bevat, staat dat op de pagina, bijvoorbeeld: ‘Bevat 40 afzonderlijke contacten, van wie 35 nooit hebben geantwoord.’ **Opsplitsen…** stelt daar één project voor per contact dat heeft geantwoord. Het contact wordt toegevoegd aan het eigen project als dat er al is. Berichten waarop niemand heeft geantwoord, worden eruit gehaald. Er wordt niets verwijderd en met **Ongedaan maken** zet je alles terug. Met **Als één geheel houden** blijft het project zoals het is.

## To-do's van een project

Een to-do kan bij één project horen. Je Machine kiest het project als de thread of de personen over wie de to-do gaat bij één open project horen. De naam van het project staat dan onder de titel van de to-do. Met **Project** onder **Details** van de to-do of **Aan een project koppelen** in het opdrachtmenu (Ctrl K) wijzig je het project of haal je de to-do eruit. Je keuze blijft staan.

Op de projectpagina staan de to-do's onder **To-do's**, met open to-do's bovenaan. Op het bord staat hoeveel er open zijn. De **Documenten** van een project zijn documenten waarnaar de berichten verwijzen of die de projectnaam bevatten ([Documenten](docs.md#on-people-and-projects)). Als je een to-do aan een gedeeld project koppelt, deel je niets extra's. Je team ziet nog steeds alleen wat afkomstig is uit gedeelde berichten.

Een keer per week zoekt je Machine naar projecten waar het stil is geworden: er is al minstens 10 dagen niets nieuws, er is geen open to-do en er is niets beloofd. Voor maximaal drie projecten voegt hij een to-do toe met één concrete volgende stap, zoals ‘Stuur Sam het ondertekende bestelformulier’, gekoppeld aan het bericht waarop hij verdergaat. Als er geen duidelijke stap is, voegt hij niets toe. Wijs een suggestie af en dat project wordt vier weken lang niet opnieuw voorgesteld.

Als de stap iets is waar ze je om hebben gevraagd, zoals een plan of antwoorden, wordt die **Klaargezet**. Er wordt niets verstuurd totdat je akkoord geeft. Al het andere, zoals een keuze of iets wat je persoonlijk doet, blijft aan jou.

## De organisatie van een project

Elk project kan aan één organisatie worden gekoppeld. De organisatie staat op de pagina, in de lijst en op het bord, met een link.

Als niemand er een heeft gekozen, stelt je Machine de organisatie vast op basis van de personen en berichten bij het project, zonder je collega's mee te tellen. Dat doet hij alleen als duidelijk is welke organisatie de andere partij is. Persoonlijke e-mail zoals Gmail telt nooit mee en een project met meerdere bedrijven blijft zonder organisatie. In het projectformulier staat dan ‘Op basis van de personen’.

Hij wacht ook totdat je iemand van die organisatie hebt gemaild of ontmoet. Zo wordt een project nooit gekoppeld aan de organisatie van een onbekende die je mailt.

Daarna controleert hij of de organisatie past bij het project: een organisatie die alleen de werkplek is van iemand die erbij betrokken is (de werkgever van een vriend bij een concert), wordt verwijderd.

Je keuze onder **Bewerken** blijft altijd staan, ook als je de organisatie verwijdert. Met **Zelfde organisatie als…** verplaats je de projecten van een organisatie mee. Met **Afsplitsen** verplaats je ze weer terug.

## Borden

Projecten van hetzelfde type, ingedeeld in fases, zoals een verkooppijplijn. In het **⋯**-menu op een bord vind je **Bord bewerken** (naam, fases en welke projecten erbij horen), **Openen op dit bord** en **Nieuw bord**.

Controles blijven passende projecten toevoegen en ze in een fase zetten. Als er twijfel is, staat er op het bord ‘2 projecten kunnen hierbij horen’: **Toevoegen** of **Weglaten**. Vink er een paar aan of kies **Alles selecteren** om ze in één keer te verwerken. Als je van gedachten verandert, kun je meteen daarna **Ongedaan maken** kiezen. Een project met meerdere contactpersonen wordt bij het toevoegen opgesplitst in één project per contactpersoon.

Een nieuw bord, of een voorgesteld bord dat je opslaat, doorzoekt één keer je volledige geschiedenis. Het maakt één project per passende organisatie en plaatst elk project in een fase. Tijdens het zoeken staat er bovenaan ‘Je geschiedenis wordt doorzocht…’. Daarna zie je hoeveel projecten zijn toegevoegd en hoeveel er op je wachten. Op een bord dat alleen voor jou is, blijven de gevonden projecten alleen voor jou zichtbaar.

Met **Opvolging…** in het **⋯**-menu van een bord wordt er automatisch opgevolgd als iemand niet antwoordt. Zie [Opvolgingen](follow-ups.md).

## Klaar als

Met **Klaar als** onder **Bewerken** van een project, op een bord of niet, beschrijf je in gewone woorden wat het project afrondt en welk bewijs daarvoor nodig is: **Een live pagina** (The Machine opent de link uit hun bericht en controleert of die naar jou verwijst) of **Hun bericht**. Controles stellen dit voor bij partnervermeldingen.

Een controle verplaatst een project alleen naar de laatste fase als het bewijs daarvoor aanwezig is en op de projectpagina staat. Een project dat niet op een bord staat, wordt in plaats daarvan als afgerond gemarkeerd. Je vindt **Ongedaan maken** in het **⋯**-menu onder Recente wijzigingen.

Als je **Klaar als** later wijzigt en het bewijs van een afgerond project niet meer overeenkomt, wordt het project opnieuw geopend. De to-do volgt de nieuwe voorwaarde. **Gedaan** of **Gewonnen** handmatig kiezen blijft ook mogelijk. Op de pagina staat ook wat het project tegenhoudt (geen antwoord in meer dan 10 dagen, een verlopen belofte). Als er nog geen to-do voor is, wordt er een toegevoegd. Dit wordt elke werkdag gecontroleerd, ook als er geen nieuwe berichten zijn binnengekomen. Zonder jouw toestemming wordt er niets verstuurd.

## Pipeline

Met **Pipeline** bovenaan een bord tel je de waarde van de open projecten per fase op, en zie je wat er naar verwachting per maand wordt afgerond op basis van de sluitingsdatums. Gewonnen, verloren en vastgelopen projecten zijn niet open. Wat je deze maand hebt gewonnen, wordt apart weergegeven.

Bedragen zijn in euro's, tenzij je Machine is ingesteld op een andere valuta. Als je in Filter **Eigenaar** selecteert, telt hij alleen jouw projecten mee.

## Het bord van een teamgenoot

Onder **Team** staan borden die je teamgenoten met je delen naast je eigen borden. De borden met de meeste projecten van jou staan bovenaan. Bovenaan staat van wie het bord is en met wie het is gedeeld: met het hele team (‘Bord van Ada, gedeeld met het team’) of alleen met de teamgenoten die die persoon heeft gekozen (‘Ada heeft dit bord met je gedeeld’).

Bij elk project staat wat er het laatst is gebeurd, met de datum: de nieuwste regel die met het team is gedeeld, of de laatste verplaatsing als die later was. Op een bord met projecten van meerdere teamgenoten staat aan het eind van die regel van wie het project is (‘door Ada’).

Een bord van een teamgenoot kan minder projecten bevatten dan diegene zelf ziet: een project dat privé is gehouden of een persoonlijk gesprek bevat, verlaat diens Machine nooit. Iemand die voor diegene als Persoonlijk is aangemerkt, blijft buiten de projecten die worden gedeeld. Op je eigen bord staat bovenaan ‘Gedeeld met het team’ en hoeveel projecten alleen voor jou blijven. Bij die projecten staat een slotje.

Met **Van mij**, **Wacht op mij** en **Alle** kies je wat een gedeeld bord weergeeft en welke projecten erbij staan in de teamlijst. Van mij toont projecten waarbij je betrokken bent: een thread ervan, een project waarvan jij eigenaar bent of een to-do van jou erover. Wacht op mij toont projecten waarvoor jij aan zet bent: een open to-do erover of een thread waarvan het nieuwste bericht aan jou is gericht.

Elk project ziet eruit zoals op het bord van de eigenaar, in dezelfde volgorde: de organisatie, hoelang geleden de nieuwste gedeelde regel was, de volgende stap en ‘Geen antwoord in N dagen’. Een volgende stap of reden uit een bericht dat alleen voor de eigenaar zichtbaar is, wordt niet weergegeven. De rest van een fase wordt samengevouwen onder **Nog N weergeven**. Dit verandert niets aan wat er wordt gedeeld.

Op elk bord wordt de naam van het bord weggelaten uit projectnamen die met de naam van het bord beginnen (‘Vermeldingen: Acme’ wordt op Vermeldingen weergegeven als ‘Acme’).
