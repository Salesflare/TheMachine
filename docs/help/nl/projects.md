---
title: Projecten
area: graph
summary: Wat er speelt, gevonden in je berichten of handmatig toegevoegd, op borden met fases zoals deals in een CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
Je Machine geeft projecten een naam op basis van waar je berichten over gaan. Berichten die erbij lijken te horen, staan als ‘waarschijnlijk onderdeel hiervan’ vermeld. Als je een project op de projectpagina hernoemt naar de naam van een ander project, worden de twee samengevoegd. Bij **Bewerken** staat dan dat die naam al in gebruik is. Je kunt projecten ook handmatig bijhouden, zoals deals in een CRM.

## Een project toevoegen

**Nieuw project** bovenaan een bord, **+ Toevoegen** onder een fase, **Nieuw project** bovenaan de lijst, **+** in de balk bovenaan op een telefoon, of vanaf de pagina van een persoon of organisatie.

Geef het project een naam, een bord en fase (of **+ Nieuw bord**: geef het een naam, controleer de fases die The Machine voorstelt, verwijder er een of voeg er zelf een toe. Als je opslaat, komt het project in de eerste fase), een organisatie (zoek in je Graph of **Toevoegen** een nieuwe), een waarde, een verwachte sluitingsdatum, mensen en notities. Projecten in je Graph met een vergelijkbare naam worden bovenaan getoond.

## Een project bewerken, winnen of verliezen

- **Bewerken** op de projectpagina, of **Bewerken** in het **⋯**-menu op het bord (of druk op E), wijzigt alle bovenstaande gegevens. **Opslaan** wordt actief zodra er iets is gewijzigd. Bij een project dat niet op een bord staat, vind je **Zet het op een bord** op de projectpagina. Heb je nog geen borden, dan wordt er een nieuw bord gemaakt.
- **Gewonnen** of **Verloren**, met de reden, voor een deal: een project met een waarde of verwachte sluitingsdatum, of op een bord waarop zo'n project staat. Gewonnen projecten gaan naar de laatste fase van het bord, verloren projecten naar Vastgelopen of Afgewezen. Andere projecten eindigen met **Gedaan**. Met **Heropenen** maak je dat ongedaan.
- **Archiveren** haalt het project van het bord en uit de lijsten. Een nieuw bericht over het project haalt het weer terug.
- **Verwijderen** verwijdert het project voorgoed. De berichten en mensen blijven staan.

## Beschrijving

Een of twee zinnen onder de projectnaam die vertellen wat het project is en hoe het ervoor staat. Je Machine schrijft de beschrijving op basis van de berichten, to-do's, beloftes, feiten en fase van het project. Hij werkt de beschrijving bij als er iets verandert, bijvoorbeeld bij een nieuw bericht, een wijziging van fase of winst of verlies. Als er nog niets specifieks te melden is, wordt er geen beschrijving getoond.

Pas de beschrijving aan onder **Beschrijving** in **Bewerken** van het project. Daarna is de beschrijving van jou: ‘Door jou bewerkt’. Je Machine laat hem dan met rust. Met **Automatisch bijwerken**, onder de beschrijving of in **Bewerken**, geef je de beschrijving weer aan Je Machine. Als je een lege beschrijving opslaat, wordt er geen beschrijving getoond.

Bij een gedeeld Work-project ziet je team de beschrijving alleen als alles waarop die is gebaseerd ook met hen is gedeeld. Je eigen bewerking blijft alleen voor jou zichtbaar.

## Een project verplaatsen

Sleep het project naar een andere fasekolom, ook als die ver naar beneden staat. Als je een bord dat horizontaal kan scrollen bij de rand sleept, scrollt het bord mee. Op een telefoon of met het toetsenbord gebruik je **⋯**, **Verplaatsen naar**. Je verplaatsing blijft staan totdat een nieuwer bericht het project verplaatst.

Met **Fases** bovenaan een bord kies je welke fases je op dat bord ziet. Met **Wissen** worden ze allemaal weer getoond.

‘4 zonder antwoord in 10+ dagen’ onder een fase: tik erop om alleen die projecten op het bord en in de lijst te zien. Tik er nogmaals op om alles te tonen.

Op elke kaart staat de volgende stap, de reden van de verplaatsing met de datum en in de hoek hoelang geleden je voor het laatst contact had, zoals ‘3d’ of ‘vandaag’. Een naam die begint zoals veel andere namen, zoals ‘Verkoop: Acme’ met Acme als organisatie, wordt als ‘Acme’ weergegeven.

Als er een meeting voor dit project is gepland, vervangt de datum ervan de oudere volgende stap. Na de meeting controleert Je Machine de notities en nieuwere berichten op de volgende stap. De oude stap blijft uit beeld terwijl hij dat controleert. Als je zelf een project verplaatst, blijft de gekozen fase staan. Een controle kan de volgende stap nog wel bijwerken.

De telling zonder antwoord begint bij het meest recente bericht dat je over het project hebt verstuurd. Een nieuwer antwoord zet de teller terug.

## Een project opsplitsen

Als een project uit meerdere dingen bestaat, vraagt **Opsplitsen…** in het **⋯**-menu Je Machine om twee tot vier nieuwe projecten te maken. Elk project krijgt een naam, een omschrijving en een overzicht van de threads, to-do's en mensen die erbij horen. Er verandert nog niets: pas de namen aan, verplaats items naar een ander deel, laat ze bij het project staan of haal ze eruit, en bevestig daarna.

De nieuwe projecten staan op hetzelfde bord en in dezelfde fase en worden met dezelfde mensen gedeeld als het oorspronkelijke project, nooit met meer mensen. Op de projectpagina staat daarna waarin het project is opgesplitst, met **Ongedaan maken** om alles terug te zetten. Beide projecten worden meteen getoond. Terwijl Je Machine nog zoekt naar andere berichten die erbij horen, staat er bij het project ‘wordt nog in je Graph verwerkt’. Dat verdwijnt vanzelf.

## Eén project per klus

Een project is één klus met dezelfde mensen of één doel, zoals een deal met een partner en klant, of één feest. Berichten van hetzelfde type aan veel verschillende mensen, zoals uitnodigingen, voorstellen of kandidaten, vormen niet samen één project. Elke persoon die antwoordt, krijgt een eigen project. Een bericht waarop niemand antwoordt, komt niet in een project terecht.

Je Machine houdt een nieuw gesprek buiten een project als daar al meerdere van zulke losse contacten in staan met wie het geen mensen gemeen heeft. En als een controle een nieuw project voorstelt voor een e-mail- of Slack-thread die al in een project op een bord staat, blijft de thread in dat project. Eén gesprek, één kaart. Je eigen keuzes blijven altijd leidend.

Als twee projecten op een bord hetzelfde lijken, kies je **Samenvoegen** of **Allebei houden**. Door ze samen te voegen, worden hun berichten, mensen, to-do's en verplaatsingen gecombineerd. De door jou gekozen fase blijft behouden, net als de nieuwere volgende stap. Met **Ongedaan maken** zet je de projecten weer apart.

Als een project al veel verschillende contacten door elkaar bevat, staat dat op de projectpagina, bijvoorbeeld ‘Bevat 40 losse contacten, 35 hebben nooit geantwoord.’ **Opsplitsen…** stelt daar één project voor per contact dat heeft geantwoord. Dat project wordt toegevoegd aan het eigen project van dat contact, als dat er al is. Berichten waarop niemand antwoordde, worden verwijderd. Er wordt niets verwijderd en met **Ongedaan maken** zet je alles terug. **Als één geheel houden** laat het project zoals het is.

## To-do's van een project

Een to-do kan bij één project horen. Je Machine kiest het project als de thread of de mensen over wie de to-do gaat bij één open project horen. De naam van het project staat dan onder de titel van de to-do. Met **Project** onder **Details** van de to-do, of **Aan een project koppelen** in het opdrachtenmenu (Ctrl K), wijzig je het project of haal je het weg. Je keuze blijft staan.

Op de projectpagina staan de to-do's onder **To-do's**, met open to-do's bovenaan. Op het bord staat hoeveel to-do's open zijn. Bij **Documenten** vind je de bestanden en links in de berichten, en documenten en notities die naar het project zijn vernoemd of erover gaan ([Documenten](docs.md#on-people-and-projects)). Als je een to-do aan een gedeeld project koppelt, wordt er niets extra's gedeeld. Je team ziet nog steeds alleen wat uit gedeelde berichten komt.

Een keer per week zoekt Je Machine naar projecten waar al een tijd niets mee is gebeurd: 10 dagen of langer niets nieuws, geen open to-do en niets beloofd. Voor maximaal drie projecten voegt hij een to-do toe met één specifieke volgende stap, zoals ‘Stuur Sam het ondertekende bestelformulier’, met een link naar het bericht waarop de stap is gebaseerd. Als er geen duidelijke stap is, voegt hij niets toe. Wijs je een suggestie af, dan stelt hij die voor dat project vier weken lang niet opnieuw voor.

Als de stap iets is waar iemand je om heeft gevraagd, zoals een plan of antwoorden, staat die als **Klaargezet**. Er wordt niets verstuurd voordat je het goedkeurt. De rest, zoals een keuze of iets wat je persoonlijk doet, blijft aan jou.

## De organisatie van een project

Elk project kan aan één organisatie gekoppeld zijn. De organisatie wordt met een link weergegeven op de projectpagina, in de lijst en op het bord.

Als niemand er een heeft gekozen, stelt Je Machine de organisatie in op basis van de mensen in het project en de berichten. Collega's laat hij daarbij buiten beschouwing. Dat doet hij alleen als duidelijk is dat het om de andere partij gaat. Persoonlijke e-mail zoals Gmail telt nooit mee, en een project met meerdere bedrijven blijft zonder organisatie. In het projectformulier staat dan ‘Op basis van de mensen’.

Hij wacht ook totdat je iemand bij die organisatie hebt gemaild of ontmoet. Een bericht van een onbekende koppelt dus nooit zomaar diens organisatie aan een project.

Daarna controleert hij of de organisatie past bij het project: een organisatie die alleen de werkgever is van iemand in het project (de werkgever van een vriend bij een concert), wordt verwijderd.

Je keuze in **Bewerken** blijft altijd staan, ook als je de organisatie verwijdert. Met **Zelfde organisatie als…** verplaats je projecten van een organisatie mee. Met **Afsplitsen** verplaats je ze terug.

## Borden

Projecten van hetzelfde type, ingedeeld in fases, zoals een pipeline voor evaluaties. In het **⋯**-menu van een bord vind je **Bord bewerken** (naam, fases en welke projecten erbij horen), **Openen op dit bord** en **Nieuw bord**.

Controles blijven projecten die passen toevoegen en ze in een fase plaatsen. Als er twijfel is, staat er op het bord ‘2 projecten kunnen hierbij horen’: **Toevoegen** of **Weglaten**. Vink er een paar aan, of kies **Alles selecteren**, om ze tegelijk te verwerken. Als je van gedachten verandert, kun je meteen **Ongedaan maken** kiezen. Als een project meerdere tegenpartijen omvat, wordt het bij het toevoegen opgesplitst in één project per tegenpartij.

Een nieuw bord, of een voorgesteld bord dat je opslaat, doorzoekt één keer je hele geschiedenis. Het maakt één project per passende organisatie en plaatst elk project in een fase. Terwijl dat gebeurt, staat er bovenaan ‘Je geschiedenis doorzoeken…’. Daarna zie je hoeveel projecten er zijn toegevoegd en op hoeveel je actie moet ondernemen. Bij een bord dat alleen voor jou is, blijven de gevonden projecten alleen voor jou zichtbaar.

Met **Opvolging…** in het **⋯**-menu van een bord volg je automatisch op als iemand niet antwoordt. Zie [Opvolgingen](follow-ups.md).

## Klaar als

Met **Klaar als** onder **Bewerken** bij elk project, op een bord of niet, beschrijf je in gewone woorden wanneer het project is afgerond en waaraan je dat kunt zien: **Een live pagina** (The Machine opent de link uit hun bericht en controleert of daarop naar jou wordt gelinkt) of **Hun bericht**. Controles stellen er een voor bij partnervermeldingen.

Een controle verplaatst een project alleen naar de laatste fase als er bewijs is, met een link op de projectpagina. Een project dat niet op een bord staat, wordt in plaats daarvan als afgerond gemarkeerd. Met **Ongedaan maken** in het **⋯**-menu onder Recente wijzigingen maak je dat ongedaan.

Als je **Klaar als** later wijzigt en het bewijs van een afgerond project niet meer past, wordt het project heropend. De bijbehorende to-do wordt aangepast aan de nieuwe voorwaarde. **Gedaan** of **Gewonnen** kun je nog steeds handmatig instellen. Op de projectpagina staat ook wat het project tegenhoudt (geen antwoord in 10+ dagen, een verlopen belofte). Je Machine voegt er één to-do voor toe als het project er nog geen heeft. Hij controleert dit elke werkdag, ook als er geen nieuwe berichten zijn binnengekomen. Er wordt niets verstuurd zonder jouw toestemming.

## Pipeline

Met **Pipeline** bovenaan een bord tel je de waarde van de open projecten per fase bij elkaar op en zie je hoeveel er naar verwachting per maand worden afgerond, op basis van de sluitingsdatums. Gewonnen, verloren en vastgelopen projecten zijn niet open. Wat je deze maand hebt gewonnen, wordt apart weergegeven.

Waarden zijn in euro's, tenzij Je Machine op een andere valuta is ingesteld. Met **Eigenaar** in Filter telt hij alleen jouw projecten.

## Het bord van een teamgenoot

Onder **Team** staan de borden die je teamgenoten met je delen naast je eigen borden. De borden met de meeste projecten van jou staan bovenaan. In de kop staat van wie het bord is en met wie het is gedeeld: het hele team (‘Bord van Ada, gedeeld met het team’) of alleen de gekozen teamgenoten (‘Ada heeft dit bord met je gedeeld’).

Bij elk project staat wat er het laatst is gebeurd, met de datum: de nieuwste regel die met het team is gedeeld, of de laatste verplaatsing als die later was. Op een bord met projecten van meerdere teamgenoten staat aan het einde van die regel van wie het project is (‘door Ada’).

Op het bord van een teamgenoot kunnen minder projecten staan dan diegene zelf ziet: een project dat diegene privé houdt, of waar een persoonlijk gesprek bij staat, verlaat diens Machine nooit. Iemand die voor diegene als persoonlijk is ingesteld, wordt niet toegevoegd aan gedeelde projecten. Op je eigen bord staat in de kop ‘Gedeeld met het team’ en hoeveel projecten alleen voor jou blijven. Die projecten hebben een slotje.

Met **Van mij**, **Wacht op mij** en **Alle** bepaal je wat er op een gedeeld bord en in de bijbehorende lijst met teamprojecten staat. Van mij toont projecten waar jij bij betrokken bent: via een thread, als eigenaar van het project of via een to-do over het project. Wacht op mij toont projecten waar jij iets moet doen: er staat een open to-do over het project, of het nieuwste bericht in een thread is aan jou gericht.

Elk project ziet eruit zoals op het bord van de eigenaar en staat in dezelfde volgorde: de organisatie, hoelang geleden de nieuwste gedeelde regel was, de volgende stap en ‘Geen antwoord in N dagen’. Een volgende stap of reden uit een bericht dat alleen voor de eigenaar zichtbaar blijft, wordt niet getoond. De rest van een fase wordt ingeklapt onder **N meer tonen**. Dit verandert niets aan wat er wordt gedeeld.

Op elk bord wordt de naam van het bord weggelaten bij een project dat naar het bord is vernoemd. ‘Vermeldingen: Acme’ wordt bijvoorbeeld ‘Acme’ op Vermeldingen.
