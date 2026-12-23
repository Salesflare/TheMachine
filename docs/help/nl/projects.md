---
title: Projecten
area: graph
summary: Wat er speelt, gevonden in je berichten of handmatig toegevoegd, op borden met fases zoals deals in een CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
Je Machine geeft projecten een naam op basis van waar je berichten over gaan. Berichten die erbij lijken te horen, worden getoond als ‘waarschijnlijk onderdeel hiervan’. Als je een project op de projectpagina hernoemt naar de naam van een ander project, worden de twee samengevoegd. Bij **Bewerken** krijg je te zien dat die naam al in gebruik is. Je kunt projecten ook handmatig aanmaken, zoals deals in een CRM.

## Een project toevoegen

**Nieuw project** bovenaan een bord, **+ Toevoegen** onder een fase, **Nieuw project** bovenaan de lijst, **+** in de bovenbalk op je telefoon, of via de pagina van een persoon of organisatie.

Geef het project een naam, een bord en fase (of **+ Nieuw bord**: geef het een naam, controleer de fases die The Machine voorstelt, verwijder er een of voeg er zelf een toe. Het project komt na het opslaan in de eerste fase), een organisatie (zoek in je Graph of **Toevoegen** een nieuwe), een waarde, een verwachte sluitingsdatum, mensen en notities. Projecten in je Graph met een vergelijkbare naam worden eerst getoond.

## Een project bewerken, winnen of verliezen

- Met **Bewerken** op de projectpagina of **Bewerken** in het **⋯**-menu op het bord (of druk op E) wijzig je al het bovenstaande. **Opslaan** wordt actief zodra je iets hebt gewijzigd. Een project dat niet op een bord staat, heeft **Zet het op een bord** op de projectpagina. Heb je nog geen borden, dan maakt The Machine een nieuw bord aan.
- **Gewonnen** of **Verloren**, met de reden, voor een deal: een project met een waarde of verwachte sluitingsdatum, of op een bord waarop dat het geval is. Gewonnen verplaatst het naar de laatste fase van het bord, Verloren naar Vastgelopen of afgewezen. Andere projecten eindigen met **Gedaan**. Met **Heropenen** maak je dit ongedaan.
- Met **Archiveren** haal je het project van het bord en uit de lijsten. Een nieuw bericht over het project brengt het terug.
- Met **Verwijderen** verwijder je het definitief. De berichten en mensen blijven staan.

## Beschrijving

Een of twee zinnen onder de projectnaam die vertellen wat het project is en hoe het ervoor staat. Je Machine schrijft de beschrijving op basis van de berichten, to-do's, beloftes, feiten en fase van het project. Hij werkt die bij als er iets verandert, zoals een nieuw bericht, een verplaatsing naar een andere fase of winst of verlies. Als er nog niets specifieks te melden is, wordt er geen beschrijving getoond.

Wijzig de beschrijving via **Beschrijving** bij **Bewerken** voor het project. Daarna is de beschrijving van jou: er staat ‘Bewerkt door jou’ bij en je Machine laat de tekst met rust. Met **Automatisch bijwerken**, onder de beschrijving of bij **Bewerken**, geef je de beschrijving weer aan je Machine. Als je de beschrijving leeg opslaat, wordt er geen beschrijving getoond.

Bij een gedeeld werkproject ziet je team de beschrijving alleen als ook alle informatie waarop die is gebaseerd met hen is gedeeld. Je eigen bewerking blijft privé.

## Een project verplaatsen

Sleep het project naar een andere fasekolom, ook als die ver omlaag staat. Als je het naar de rand van een bord sleept dat horizontaal kan scrollen, scrollt het bord mee. Op je telefoon of met het toetsenbord gebruik je **⋯** en **Verplaatsen naar**. De verplaatsing blijft staan totdat een nieuwer bericht het project verplaatst.

Met **Fases** bovenaan een bord kies je welke fases je op dat bord ziet. Met **Wissen** worden ze allemaal weer getoond.

Onder een fase staat bijvoorbeeld ‘4 zonder antwoord in meer dan 10 dagen’. Tik erop om alleen die projecten te tonen, op het bord en in de lijst. Tik er nogmaals op om alles te tonen.

Op elke kaart staat de volgende stap, waarom het project is verplaatst en wanneer dat gebeurde. In de hoek staat hoelang geleden je voor het laatst contact had, bijvoorbeeld ‘3d’ of ‘vandaag’. Een naam die begint zoals veel andere namen, zoals ‘Verkoop: Acme’ met Acme als organisatie, wordt getoond als ‘Acme’.

Als er een call voor dit project is ingepland, vervangt de datum daarvan de eerdere volgende stap. Na de call controleert je Machine de notities en nieuwere berichten op de volgende stap. De oude stap blijft verborgen zolang hij dit controleert. Als je een project zelf verplaatst, blijft de gekozen fase staan. Een controle kan de volgende stap nog wel bijwerken.

De telling van onbeantwoorde berichten begint bij het laatste bericht dat je over het project hebt verstuurd. Een nieuwer antwoord wist de telling.

## Een project opsplitsen

Als een project meerdere dingen omvat, vraagt **Opsplitsen…** in het **⋯**-menu je Machine om twee tot vier nieuwe projecten voor te stellen. Elk project krijgt een naam, een korte beschrijving en een overzicht van de threads, to-do's en mensen die erbij horen. Er verandert nog niets: hernoem de projecten, verplaats items naar een ander deel, laat ze bij het project staan of haal ze eruit. Bevestig daarna.

De nieuwe projecten komen op hetzelfde bord en in dezelfde fase te staan, en worden met dezelfde mensen gedeeld als het oorspronkelijke project, nooit met meer mensen. Op de pagina staat daarna waarin het project is opgesplitst, met **Ongedaan maken** om alles terug te zetten.

## Eén project per stuk werk

Een project is één stuk werk met dezelfde mensen of één doel, zoals een deal met een partner en klant, of één feest. Berichten van hetzelfde type aan veel verschillende mensen, zoals uitnodigingen, pitches of kandidaten, vormen niet één project. Iedereen die antwoordt, krijgt een eigen project. Een bericht waarop niemand antwoordt, komt niet in een project.

Je Machine houdt een nieuw gesprek buiten een project waarin al meerdere van zulke losse contacten staan waarmee het geen mensen deelt. En als een controle een nieuw project voorstelt voor een mail- of Slack-thread die al bij een project op een bord hoort, blijft de thread bij dat project: één gesprek, één kaart. Je eigen keuzes blijven altijd gelden.

Als twee projecten op een bord hetzelfde lijken, kies je **Samenvoegen** of **Allebei houden**. Door ze samen te voegen, worden hun berichten, mensen, to-do's en verplaatsingen samengevoegd. Je keuze voor een fase blijft behouden als je die hebt gemaakt, net als de nieuwste volgende stap. Met **Ongedaan maken** zet je de twee projecten terug.

Als een project al veel losse contacten door elkaar bevat, staat dat op de projectpagina, bijvoorbeeld ‘Bevat 40 losse contacten, 35 hebben nooit geantwoord.’ **Opsplitsen…** stelt daar één project voor per contact dat heeft geantwoord. Dat project wordt toegevoegd aan het eigen project van het contact, als dat er is. Berichten waarop niemand heeft geantwoord, worden eruit gehaald. Er wordt niets verwijderd en met **Ongedaan maken** zet je alles terug. Met **Als één geheel houden** laat je het project zoals het is.

## To-do's van een project

Een to-do kan bij één project horen. Je Machine kiest het project als de thread of de mensen over wie de to-do gaat bij één open project horen. De naam van het project staat dan onder de titel van de to-do. Met **Project** bij **Details** van de to-do of **Aan een project koppelen** in het opdrachtmenu (Ctrl K) wijzig je het project of haal je de to-do eraf. Je keuze blijft staan.

Op de projectpagina staan de to-do's onder **To-do's**, met open to-do's bovenaan. Op het bord staat hoeveel to-do's er openstaan. Bij **Documenten** staan de documenten waarnaar de berichten van het project verwijzen of die de projectnaam bevatten ([Documenten](docs.md#on-people-and-projects)). Als je een to-do aan een gedeeld project koppelt, wordt er verder niets gedeeld. Je team ziet nog steeds alleen wat afkomstig is uit gedeelde berichten.

Een keer per week zoekt je Machine naar projecten die stilgevallen zijn: er is al 10 dagen of langer niets nieuws, er staan geen open to-do's en er is niets beloofd. Voor maximaal drie projecten voegt hij een to-do toe met één concrete volgende stap, zoals ‘Stuur Sam het ondertekende bestelformulier’. De to-do is gekoppeld aan het bericht waaruit de volgende stap is afgeleid. Als er geen duidelijke stap is, voegt hij niets toe. Wijs een suggestie af en dat project wordt vier weken lang niet opnieuw voorgesteld.

Als de stap iets is waar iemand je schriftelijk om heeft gevraagd, zoals een plan of antwoorden, wordt de to-do **Klaargezet**. Er wordt niets verstuurd totdat je het goedkeurt. Al het andere, zoals een keuze of iets wat je persoonlijk doet, blijft aan jou.

## De organisatie van een project

Elk project kan aan één organisatie worden gekoppeld. De organisatie wordt met een link getoond op de projectpagina, in de lijst en op het bord.

Als niemand een organisatie heeft gekozen, stelt je Machine die vast op basis van de mensen op het project en de berichten. Collega's worden daarbij buiten beschouwing gelaten. Hij doet dit alleen als duidelijk is welke organisatie de andere partij is. Persoonlijke e-mailadressen, zoals Gmail, tellen nooit mee. Een project met meerdere bedrijven blijft zonder organisatie. In het projectformulier staat dan ‘Afgeleid van de mensen’.

Hij wacht ook totdat je iemand bij die organisatie hebt gemaild of ontmoet, zodat een bericht van een onbekende nooit de organisatie aan een project koppelt.

Daarna controleert hij of de organisatie past bij het project. Een organisatie die alleen de werkplek is van iemand op het project, zoals de werkgever van een vriend bij een concert, wordt verwijderd.

Je keuze bij **Bewerken** blijft altijd staan, ook als je de organisatie verwijdert. Met **Zelfde organisatie als…** verplaats je projecten van een organisatie mee. Met **Afsplitsen** verplaats je ze weer terug.

## Borden

Projecten van hetzelfde type, ingedeeld in fases, zoals een pipeline voor evaluaties. Via **⋯** op een bord kun je **Bord bewerken** (naam, fases en welke projecten erbij horen), **Openen op dit bord** en **Nieuw bord** kiezen.

Controles blijven passende projecten toevoegen en in een fase plaatsen. Als ze niet zeker zijn, toont het bord ‘2 projecten horen hier mogelijk thuis’: **Toevoegen** of **Weglaten**. Vink er een paar aan of kies **Alles selecteren** om dit voor meerdere projecten tegelijk te doen. Als je van gedachten verandert, kun je het meteen ongedaan maken met **Ongedaan maken**. Als een project meerdere contactpersonen bundelt, wordt het bij het toevoegen opgesplitst in één project per contactpersoon.

Een nieuw bord, of een voorgesteld bord dat je opslaat, doorzoekt je volledige geschiedenis één keer. Hij maakt één project per passende organisatie en plaatst elk project in een fase. Tijdens het zoeken staat er bovenaan ‘Je geschiedenis doorzoeken…’. Daarna staat er hoeveel projecten zijn toegevoegd en hoeveel er op jou wachten. Op een bord dat alleen voor jou is, blijven de gevonden projecten alleen voor jou zichtbaar.

Met **Opvolging…** in het **⋯**-menu van een bord volgt het bord automatisch op als iemand niet antwoordt. Zie [Opvolgingen](follow-ups.md).

## Klaar als

Met **Klaar als** bij **Bewerken** op een project, op een bord of niet, geef je in gewone woorden aan wanneer het project is afgerond en welk bewijs daarvoor nodig is: **Een live pagina** (The Machine opent de link uit hun bericht en controleert of die naar jou verwijst) of **Hun bericht**. Controles stellen er een voor bij partnervermeldingen.

Een controle verplaatst een project alleen naar de laatste fase als het bewijs aanwezig is en aan de projectpagina is gekoppeld. Een project dat niet op een bord staat, wordt in plaats daarvan gemarkeerd als voltooid. Je kunt dit ongedaan maken met **Ongedaan maken** in het **⋯**-menu onder Recente wijzigingen.

Als je **Klaar als** later wijzigt en het bewijs van een voltooid project niet meer klopt, wordt het project heropend. De to-do wordt bijgewerkt op basis van de nieuwe voorwaarde. Je kunt het nog steeds handmatig **Gedaan** of **Gewonnen** markeren. Op de pagina staat ook wat het project tegenhoudt (geen antwoord in meer dan 10 dagen, een verlopen belofte). Als het project nog geen to-do heeft, wordt er een toegevoegd. Je Machine controleert dit elke werkdag, ook als er geen nieuwe berichten zijn binnengekomen. Er wordt niets verstuurd zonder jouw toestemming.

## Pipeline

Met **Pipeline** bovenaan een bord zie je per fase de totale waarde van de open projecten en hoeveel er naar verwachting per maand wordt afgerond, op basis van de sluitingsdatums. Gewonnen, verloren en vastgelopen projecten zijn niet open. Wat je deze maand hebt gewonnen, wordt apart getoond.

Waarden zijn in euro's, tenzij je Machine op een andere valuta is ingesteld. Met **Eigenaar** in Filter worden alleen jouw projecten meegeteld.

## Het bord van een teamgenoot

Bij **Team** staan de borden die je teamgenoten met je delen naast je eigen borden. De borden met de meeste projecten van jou staan bovenaan. Bovenaan staat van wie het bord is en met wie diegene het deelt: het hele team (‘Bord van Ada, gedeeld met het team’) of alleen de teamgenoten die diegene heeft gekozen (‘Ada heeft dit bord met je gedeeld’).

Bij elk project staat wat er het laatst is gebeurd, met de datum: de nieuwste regel die met het team is gedeeld, of de laatste verplaatsing als die later was. Op een bord met projecten van meerdere teamgenoten staat achter die regel van wie het project is (‘door Ada’).

Het bord van een teamgenoot kan minder projecten bevatten dan diegene zelf ziet: een project dat privé is gehouden of een persoonlijk gesprek bevat, verlaat diens Machine nooit. Iemand die voor diegene als Persoonlijk is ingesteld, staat niet op de projecten die worden gedeeld. Op je eigen bord staat bovenaan ‘Gedeeld met het team’ en hoeveel projecten alleen voor jou zichtbaar zijn. Die projecten hebben een slotje.

Met **Van mij**, **Wacht op mij** en **Alle** bepaal je wat er op een gedeeld bord wordt getoond en welke projecten erbij staan in de Team-lijst. Van mij toont projecten waarbij je betrokken bent: een thread ervan, een project waarvan jij eigenaar bent of een to-do van jou erover. Wacht op mij toont projecten die op jou wachten: een open to-do erover of een thread waarin het nieuwste bericht aan jou is gericht.

Elk project wordt weergegeven zoals op het bord van de eigenaar, in dezelfde volgorde: de organisatie, hoelang geleden de nieuwste gedeelde regel is geplaatst, de volgende stap en ‘Geen antwoord in N dagen’. Een volgende stap of reden uit een bericht dat privé is gebleven, wordt niet getoond. De rest van een fase wordt ingeklapt onder **N meer tonen**. Niets hiervan verandert wat er wordt gedeeld.

Op elk bord wordt bij een project met dezelfde naam als het bord de naam van het bord weggelaten (‘Vermeldingen: Acme’ wordt op Vermeldingen getoond als ‘Acme’).
