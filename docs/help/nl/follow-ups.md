---
title: Opvolgingen
area: graph
summary: Volg automatisch op als iemand niet antwoordt, voor een heel bord of één project. Je Machine vraagt het eerst, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Als iemand op een bord niet meer antwoordt, schrijft je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. Opvolgingen staan uit totdat je ze aanzet. Als een van je skills bij het bord past, volgt het concept die skill, ook wat er eerst in de e-mail komt.

## Opvolgingen aanzetten

Tik op **⋯** op een bord en daarna op **Opvolging…**. Vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** onder de naam van het bord tikken, of op **Volg ze op** in een fase met projecten waarop al meer dan 10 dagen niet is gereageerd.

Voor één project tik je op **Opvolging…** in **⋯** op het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De instelling van een project gaat altijd voor op die van het bord.

## Instellingen

- Standaard wacht je Machine 3 tot 7 dagen op een antwoord. Na de kortste wachttijd schrijft hij een concept. Uiterlijk na de langste wachttijd verstuurt hij het, ook als je bijna aan je gebruikslimiet zit.
- **Alleen op werkdagen**: op je vrije dagen worden er geen concepten geschreven of verstuurd (volgens **Instellingen** > **Meldingen** > **Werkuren**). Wat dan moet worden verstuurd, wacht tot de volgende werkdag. Aan voor Werk, uit voor Persoonlijk.
- Je Machine volgt standaard 1 tot 3 keer op. Hij verstuurt altijd het minimum en schrijft voor de rest concepten. Als hij denkt dat je beter kunt stoppen, legt het concept uit waarom ("The Machine zou hier stoppen: sinds augustus zijn 9 e-mails onbeantwoord gebleven") en is het niet aangevinkt. Je kunt het versturen, overslaan of **Opvolgingen hier stoppen** kiezen. Het maximum wordt nooit overschreden.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord of Vastgelopen of afgewezen. Met **Aanpassen** zet je fases aan of uit en stel je per fase een eigen wachttijd in.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt verstuurd via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** probeert je Machine het volgende toegestane kanaal.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die rij heeft.

## Eerst vragen of automatisch versturen

**Vraag het me voor het versturen** is de standaardinstelling: concepten blijven in je to-do's staan. **Versturen zonder te vragen** betekent dat je voor dat bord of project toestemming geeft om e-mails te versturen naar mensen die al in het gesprek zitten. Bij iets ongewoons of als het versturen mislukt, of als het bericht aan iemand nieuw is gericht, wacht je Machine nog steeds op jou. Op het niveau Zorgvuldig vraagt hij altijd eerst toestemming. Een opvolging wordt nooit twee keer verstuurd.

Opvolgingen geven nooit meldingen, niet via push en niet via e-mail. De concepten staan in je lijst en in het ochtendoverzicht.

Staat er in dat gesprek al een to-do met de status **Wacht op anderen**, dan wordt die to-do opgevolgd. Hij komt terug op het moment waarop je hem zou najagen, met **Schrijf een korte herinnering**, in plaats van dat er een tweede to-do bijkomt.

Vlak voordat een opvolging wordt verstuurd, controleert je Machine het gesprek opnieuw. Heeft iemand sinds het concept iets geschreven, dan wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". De to-do toont het bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Daarmee vraag je een nieuw concept aan dat rekening houdt met het bericht.

## Opvolgingen nakijken

De opvolgingen van een bord komen samen in één to-do, nooit in een aparte to-do per e-mail. Tijdens het schrijven staat er "3 opvolgingen schrijven…", daarna "8 opvolgingen klaar voor Alpha testers".

Met **Nakijken** zie je ze onder elkaar, allemaal volledig uitgeschreven, zodat je ze achter elkaar kunt lezen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Met een toetsenbord ga je met j en k (of de pijltjestoetsen) naar de volgende of vorige, met Enter verstuur je, met e bewerk je, met s sla je over (nogmaals indrukken maakt dat ongedaan), met x vink je aan of uit en met c wijzig je de tekst. Met **Alle aangevinkte versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Tijdens het versturen staat er op de knop "Versturen…". Als je de controle sluit, gaat het versturen gewoon door. Je ziet dan nog steeds "1 opvolging wordt verstuurd" of waarom die niet is verstuurd.

Bij elke opvolging staat het bijbehorende concept. Als er geen concept kan worden geschreven, staat er wat eerst nodig is ("Geen concept. Eerst nodig: de ontvanger.") en is de opvolging niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Als er meer dan één mogelijke ontvanger is, staat er "Ontvanger: kies bij Versturen". Als je op **Versturen** tikt, kun je de ontvanger kiezen.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan de lijst. Het krijgt de markering Overgeslagen en een knop **Ongedaan maken**. Het is definitief overgeslagen zodra je de controle sluit. Je kunt het alsnog terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do onder Gedaan, zolang er geen nieuwere opvolging is verstuurd. De opvolging voor één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijft je Machine alle aangevinkte concepten, of alleen het huidige, op de manier die je aangeeft. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de oude tekst. Zolang het invoerveld openstaat of een tekst wordt herschreven, kan er niets worden verstuurd. Een gewijzigd concept wordt opnieuw getoond voordat het verstuurd kan worden.

Als er meerdere opvolgingen achter elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. De to-do laat zien hoever het versturen is: "3 van 8 versturen…". Met **Stop met versturen** stop je de rest. Wat al onderweg is, wordt nog verstuurd. De andere opvolgingen komen als concept terug in de controle, zodat je ze later kunt versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails verstuurd voordat je Machine de mailbox las

Ook e-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox las, tellen mee. Hij leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste bericht zijn geciteerd). Drie e-mails zonder antwoord tellen dus als drie, en "Geen antwoord sinds" wordt gerekend vanaf de eerste e-mail. Als je het maximum al hebt bereikt, schrijft hij geen nieuw concept.

## Wanneer opvolgingen stoppen

Opvolgingen stoppen zodra iemand antwoordt, zodra een project gewonnen, verloren of gearchiveerd is of naar een gesloten fase is verplaatst, en zodra je een opvolging snoozet of overslaat. Voordat hij een concept schrijft, controleert je Machine het gesprek op nieuwe berichten, zodat hij niemand lastigvalt die ergens anders al heeft geantwoord.

Een opvolging wordt ook afgesloten als iemand in hetzelfde gesprek opnieuw heeft geschreven. Een opvolging van een ander project telt niet mee. Denkt je Machine om een andere reden dat opvolgen niet nodig is, dan blijft de to-do open en legt hij uit waarom. Jij beslist wat je ermee doet.

Met **Pauzeren** in **Opvolging…** pauzeer je de opvolgingen voor een bord of project zonder ze uit te zetten. Er worden geen concepten geschreven of verstuurd, er wordt geen ronde afgerond en open to-do's voor opvolgingen blijven open. Kies een dag om weer te beginnen of tik op **Hervatten** als je er klaar voor bent. De wachttijd gaat verder waar die gebleven was en wat al had moeten gebeuren, wordt één voor één opgepakt. In de tussentijd staat er **Gepauzeerd**.

Na de laatste opvolging zonder antwoord staat er bij het project "Geen antwoord na 3 opvolgingen". Als die instelling aanstaat, wordt het project verplaatst naar Vastgelopen of afgewezen. Als de opvolgingen stoppen voordat er iets is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als een e-mail is teruggestuurd en de ontvanger een ander adres heeft, wordt de opvolging daarnaartoe gestuurd ("Teruggestuurd, nu naar <address>"). Wordt een adres afgewezen voordat een concept is verstuurd, dan wordt het vastgehouden: "Niet verstuurd: <address> is afgewezen". Het wordt verplaatst naar het andere adres en wacht daar tot je op Versturen tikt.

Bij het opnieuw versturen kan ook staan welk adres je moet gebruiken. Als je vanuit dezelfde mailbox binnen zeven dagen dezelfde onderwerpregel en tekst naar precies één ander adres hebt verstuurd en beide e-mails bij de opvolging horen, gebruikt je Machine het gesprek van de opnieuw verstuurde e-mail. Wachtte een opvolging op jou om een adres te kiezen, dan maakt hij het concept opnieuw klaar zodra het adres bekend is.

Als er geen ander adres is, gaat de opvolging verder via LinkedIn of WhatsApp als dat is toegestaan en je daar met die persoon praat. Anders stopt de opvolging met "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je de opvolgingen ziet

Bovenaan het bord staat "Opvolgingen aan, volgende do". Bij een project op het bord staat wanneer de volgende opvolging plaatsvindt, of dat er een klaarstaat. Op de projectpagina staat wat er is verstuurd, ook wat automatisch is verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Met Inbegrepen AI delen ze de maandelijkse ruimte voor concepten met to-do's die van tevoren zijn klaargezet. Zo raakt die ruimte nooit op. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
