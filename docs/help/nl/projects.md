---
title: Projecten
area: graph
summary: Wat er speelt, gevonden in je berichten of handmatig toegevoegd, op borden met fases zoals deals in een CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
Je Machine geeft projecten een naam op basis van waar je berichten over gaan. Berichten die erbij lijken te horen, worden getoond als ‘waarschijnlijk onderdeel van dit project’. Als je een project op de projectpagina hernoemt naar de naam van een ander project, worden ze samengevoegd. Bij **Bewerken** krijg je in plaats daarvan te zien dat die naam al in gebruik is. Of beheer je projecten zelf, zoals deals in een CRM.

## Een project toevoegen

**Nieuw project** bovenaan een bord, **+ Toevoegen** onder een fase, **Nieuw project** bovenaan de lijst, **+** in de bovenbalk op een telefoon of vanaf de pagina van een persoon of organisatie.

Geef het project een naam, kies een bord en fase (of **+ Nieuw bord**: geef het een naam, controleer de fases die The Machine voorstelt, verwijder er een of voeg er zelf een toe. Het project komt op de eerste fase te staan wanneer je het opslaat), een organisatie (zoek in je Graph of **Toevoegen** om een nieuwe aan te maken), een waarde, een verwachte sluitingsdatum, mensen en notities. Projecten in je Graph met een vergelijkbare naam worden als eerste getoond.

## Een project bewerken, winnen of verliezen

- Met **Bewerken** op de projectpagina of via **Bewerken** in het **⋯**-menu op het bord (of druk op E) wijzig je al het bovenstaande. **Opslaan** wordt actief zodra er iets is gewijzigd. Een project dat niet op een bord staat, heeft **Zet het op een bord** op de projectpagina. Als je nog geen borden hebt, wordt er een nieuw bord aangemaakt.
- Kies **Gewonnen** of **Verloren**, met een reden, voor een deal: een project met een waarde of verwachte sluitingsdatum, of op een bord waarop een project dat heeft. Bij Gewonnen wordt het project naar de laatste fase van het bord verplaatst, bij Verloren naar Vastgelopen of afgewezen. Andere projecten eindigen met **Gedaan**. Met **Heropenen** maak je dit ongedaan.
- Met **Archiveren** haal je het project van het bord en uit de lijsten. Een nieuw bericht over het project zet het terug.
- Met **Verwijderen** verwijder je het definitief. De berichten en mensen blijven behouden.

## Beschrijving

Een of twee zinnen onder de naam van een project: wat het is en hoe het ervoor staat. Je Machine schrijft de beschrijving op basis van de berichten, to-do's, beloftes, feiten en fase van het project. Hij werkt de beschrijving bij als er iets verandert, zoals een nieuw bericht, een fasewijziging of winst of verlies. Als er nog niets specifieks te melden is, wordt er geen beschrijving getoond.

Wijzig de beschrijving via **Beschrijving** onder **Bewerken** van het project. Daarna is de beschrijving van jou: er staat ‘Bewerkt door jou’ en je Machine laat hem met rust. Met **Automatisch bijwerken**, eronder of onder **Bewerken**, geef je het weer aan je Machine over. Als je de beschrijving leeg opslaat, wordt er geen beschrijving getoond.

Bij een gedeeld Werk-project ziet je team de beschrijving alleen als alles waarop die is gebaseerd ook met hen is gedeeld. Je eigen bewerking blijft alleen voor jou zichtbaar.

## Een project verplaatsen

Sleep het project naar een andere fasekolom, ook als die ver naar beneden staat. Als je een bord dat horizontaal kan scrollen naar de rand sleept, schuift het bord mee. Op een telefoon of met het toetsenbord gebruik je **⋯** en **Verplaatsen naar**. Je verplaatsing blijft staan totdat een nieuwer bericht het project verplaatst.

Met **Fases** bovenaan een bord kies je welke fases je op dat bord ziet. Met **Wissen** worden ze allemaal weer getoond.

Onder een fase kan bijvoorbeeld ‘4 zonder antwoord in 10+ dagen’ staan. Tik erop om alleen die projecten op het bord en in de lijst te tonen. Tik er nogmaals op om alles te tonen.

Op elke kaart staat de volgende stap, waarom en wanneer het project is verplaatst, en in de hoek hoelang het geleden is dat je voor het laatst contact had, zoals ‘3d’ of ‘vandaag’. Een naam die begint zoals veel andere namen, zoals ‘Verkoop: Acme’ met Acme als organisatie, wordt weergegeven als ‘Acme’.

Als er een gesprek voor dit project is ingepland, vervangt de datum ervan de oudere volgende stap. Na het gesprek controleert je Machine de notities en nieuwere berichten op de volgende stap. De oude stap blijft verborgen terwijl hij dit controleert. Als je een project zelf verplaatst, blijft het op de fase staan die je hebt gekozen. Een controle kan de volgende stap nog steeds bijwerken.

De telling van berichten zonder antwoord begint bij het nieuwste bericht dat je over het project hebt verstuurd. Een nieuwer antwoord zet de teller terug.

## Een project opsplitsen

Als een project meer dan één onderwerp omvat, vraagt **Opsplitsen…** in het **⋯**-menu je Machine om twee tot vier nieuwe projecten. Elk project krijgt een naam, een regel over wat het inhoudt en een overzicht van de threads, to-do's en mensen die erbij horen. Er verandert nog niets: hernoem de projecten, verplaats items naar een ander deel, laat ze bij het project staan of haal ze eruit en bevestig daarna.

De nieuwe projecten komen op hetzelfde bord en in dezelfde fase te staan en worden met dezelfde mensen gedeeld als het oorspronkelijke project, nooit met meer mensen. Op de pagina staat daarna waarin het project is opgesplitst, met **Ongedaan maken** om alles terug te zetten.

## Eén project per opdracht

Een project is één opdracht met dezelfde mensen of één doel, zoals een deal met de partner en klant, of één evenement. Berichten van hetzelfde soort aan veel verschillende mensen, zoals uitnodigingen, pitches of kandidaten, vormen niet één project. Iedereen die antwoordt, krijgt een eigen project. Een bericht waarop niemand heeft geantwoord, komt niet in een project terecht.

Je Machine voegt een nieuw gesprek niet toe aan een project met meerdere van zulke afzonderlijke contacten met wie het geen mensen deelt. En als een controle een nieuw project voorstelt voor een mail- of Slack-thread die al bij een project op een bord hoort, blijft de thread bij dat project. Eén gesprek, één kaart. Je eigen keuzes gaan altijd voor.

Als twee projecten op een bord hetzelfde lijken, kies je **Samenvoegen** of **Allebei houden**. Door ze samen te voegen, worden hun berichten, mensen, to-do's en verplaatsingen samengevoegd. De fase die je zelf hebt gekozen blijft behouden, net als de nieuwste volgende stap. Met **Ongedaan maken** herstel je de twee projecten.

Als een project al veel afzonderlijke contacten door elkaar bevat, staat dat op de projectpagina, bijvoorbeeld ‘Bevat 40 afzonderlijke contacten, 35 hebben nooit geantwoord.’ **Opsplitsen…** stelt daar één project voor per contact dat heeft geantwoord. Dat project wordt toegevoegd aan het eigen project van die contactpersoon, als die er een heeft. De berichten waarop niemand heeft geantwoord, worden verwijderd. Er wordt niets definitief verwijderd. Met **Ongedaan maken** zet je alles terug. Met **Als één geheel houden** laat je het project zoals het is.

## To-do's van een project

Een to-do kan bij één project horen. Je Machine koppelt hem aan een project als de thread of de mensen op wie de to-do betrekking heeft bij één open project horen. De naam van het project staat dan onder de titel van de to-do. Met **Project** onder **Details** van de to-do of **Aan een project koppelen** in het opdrachtmenu (Ctrl K) wijzig je het project of koppel je de to-do los. Je keuze blijft staan.

Op de projectpagina staan de to-do's onder **To-do's**, met open to-do's bovenaan. Op het bord staat hoeveel er nog open zijn. Onder **Documenten** staan bestanden en links uit de berichten van het project, plus documenten en notities die ernaar zijn vernoemd of erover gaan ([Documenten](docs.md#on-people-and-projects)). Als je een to-do aan een gedeeld project koppelt, wordt er niets extra's gedeeld. Je team ziet nog steeds alleen wat uit gedeelde berichten komt.

Een keer per week zoekt je Machine naar projecten waar al een tijdje niets is gebeurd: minstens 10 dagen geen nieuwe activiteit, geen open to-do en geen belofte. Voor maximaal drie projecten voegt hij een to-do toe met één concrete volgende stap, zoals ‘Stuur Sam het ondertekende bestelformulier’, gekoppeld aan het bericht waarop die is gebaseerd. Als er geen duidelijke stap is, voegt hij niets toe. Wijs een suggestie af en dat project wordt vier weken lang niet opnieuw voorgesteld.

Als de stap iets is waar ze je schriftelijk om hebben gevraagd, zoals een plan of antwoorden, krijgt die de status **Klaargezet**. Er wordt niets verstuurd totdat je het goedkeurt. De rest, zoals een keuze of iets wat je persoonlijk doet, blijft aan jou.

## De organisatie van een project

Elk project kan aan één organisatie gekoppeld zijn. De organisatie staat met een link op de projectpagina, in de lijst en op het bord.

Als niemand een organisatie heeft gekozen, bepaalt je Machine die op basis van de mensen en berichten in het project. Collega's worden daarbij niet meegerekend. Dat doet hij alleen als één organisatie duidelijk de andere partij is. Persoonlijke e-mail zoals Gmail telt nooit mee. Een project met meerdere bedrijven blijft zonder organisatie. In het projectformulier staat dan ‘Op basis van de mensen’.

Hij wacht ook tot je iemand bij die organisatie hebt gemaild of ontmoet, zodat een bericht van een onbekende nooit een organisatie aan een project koppelt.

Bij een controle wordt vervolgens gekeken of de organisatie past bij het project. Als die organisatie alleen de werkplek is van iemand in het project, zoals de werkgever van een vriend bij een concert, wordt ze verwijderd.

Je keuze onder **Bewerken** blijft altijd staan, ook als je de organisatie verwijdert. Met **Zelfde organisatie als…** verplaats je projecten naar een andere organisatie. Met **Afsplitsen** verplaats je ze terug.

## Borden

Projecten van één soort, ingedeeld in fases, zoals een pipeline voor evaluaties. Via **⋯** op een bord kun je **Bord bewerken** (naam, fases en welke projecten erop staan), **Openen op dit bord** en **Nieuw bord** kiezen.

Controles blijven passende projecten toevoegen en ze in een fase zetten. Als je Machine het niet zeker weet, toont het bord bijvoorbeeld ‘2 projecten kunnen hierbij horen’: kies **Toevoegen** of **Weglaten**. Vink er een paar aan of kies **Alles selecteren** om ze tegelijk te verwerken. Met **Ongedaan maken** kun je dit meteen terugdraaien. Een project met meerdere tegenpartijen wordt bij het toevoegen opgesplitst in één project per tegenpartij.

Een nieuw bord, of een voorgesteld bord dat je opslaat, doorzoekt je volledige geschiedenis één keer. Het maakt één project per passende organisatie en zet elk project in een fase. Tijdens het zoeken staat er bovenaan ‘Je geschiedenis doorzoeken…’. Daarna zie je hoeveel projecten zijn toegevoegd en hoeveel nog op je wachten. Een bord dat alleen voor jou is, houdt de gevonden projecten voor jou.

Met **Opvolging…** in het **⋯**-menu van een bord kun je automatisch opvolgen als iemand niet antwoordt. Zie [Opvolgingen](follow-ups.md).

## Klaar als

Met **Klaar als** onder **Bewerken** bij elk project, op een bord of niet, geef je in gewone woorden aan wanneer het project is afgerond en welk bewijs dat aantoont: **Een live pagina** (The Machine opent de link uit hun bericht en controleert of die naar jou linkt) of **Hun bericht**. Controles stellen er een voor bij vermeldingen van partners.

Een controle verplaatst een project alleen naar de laatste fase als er bewijs is, dat op de projectpagina wordt gelinkt. Een project dat niet op een bord staat, wordt in plaats daarvan gemarkeerd als voltooid. Met **Ongedaan maken** onder **Recente wijzigingen** in het **⋯**-menu maak je dat ongedaan.

Wijzig je **Klaar als** later en voldoet het bewijs van een voltooid project er niet meer aan, dan wordt het project heropend. De to-do wordt aangepast aan de nieuwe voorwaarde. Zelf **Gedaan** of **Gewonnen** kiezen blijft ook mogelijk. Op de projectpagina staat ook wat het project tegenhoudt (geen antwoord in 10+ dagen, een verlopen belofte). Als er nog geen to-do voor is, wordt er een toegevoegd. De controle wordt elke werkdag uitgevoerd, ook als er geen nieuwe berichten zijn binnengekomen. Er wordt niets verstuurd zonder jouw toestemming.

## Pipeline

Met **Pipeline** bovenaan een bord zie je de totale waarde van de open projecten per fase en wat er naar verwachting per maand wordt afgerond, op basis van de sluitingsdatums. Gewonnen, verloren en vastgelopen projecten zijn niet open. Wat je deze maand hebt gewonnen, wordt apart getoond.

Bedragen zijn in euro's, tenzij je Machine op een andere valuta is ingesteld. Met **Eigenaar** onder Filter worden alleen jouw projecten meegeteld.

## Het bord van een teamgenoot

Onder **Team** staan gedeelde borden van teamgenoten naast die van jou. Borden met de meeste projecten van jou staan bovenaan. Bovenaan staat van wie het bord is en met wie het is gedeeld: met het hele team (‘Bord van Ada, gedeeld met het team’) of alleen met de gekozen teamgenoten (‘Ada heeft dit bord met je gedeeld’).

Bij elk project staat wat er het laatst is gebeurd, met de datum: de nieuwste regel die met het team is gedeeld, of de laatste verplaatsing als die later was. Op een bord met projecten van meerdere teamgenoten staat achter die regel van wie het project is (‘door Ada’).

Op het bord van een teamgenoot kunnen minder projecten staan dan diegene zelf ziet. Een project dat diegene privé heeft gehouden of waarin een persoonlijk gesprek staat, verlaat diens Machine nooit. Iemand die voor diegene persoonlijk is, wordt niet opgenomen in projecten die worden gedeeld. Op je eigen bord staat bovenaan ‘Gedeeld met het team’ en hoeveel projecten alleen voor jou zijn. Die projecten hebben een slotje.

Met **Van mij**, **Wacht op mij** en **Alle** kies je welke projecten een gedeeld bord toont en welke projecten met het bord in de teamlijst staan. Van mij toont projecten waarbij je betrokken bent: een thread, een project waarvan jij de eigenaar bent of een to-do van jou over het project. Wacht op mij toont projecten waarvoor jij aan zet bent: een open to-do over het project of een thread waarvan het nieuwste bericht aan jou is gericht.

Elk project ziet eruit zoals op het bord van de eigenaar, in dezelfde volgorde: de organisatie, hoelang geleden de nieuwste gedeelde regel was, de volgende stap en ‘Geen antwoord in N dagen’. Een volgende stap of reden uit een bericht dat alleen voor de eigenaar zichtbaar blijft, wordt niet getoond. De rest van een fase wordt samengevouwen onder **N meer weergeven**. Dit verandert niets aan wat er wordt gedeeld.

Op elk bord wordt de naam van het bord weggelaten bij projecten die ernaar zijn vernoemd (‘Vermeldingen: Acme’ wordt op Vermeldingen getoond als ‘Acme’).
