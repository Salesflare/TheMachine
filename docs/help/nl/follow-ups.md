---
title: Opvolgingen
area: graph
summary: Laat je Machine automatisch opvolgen als iemand niet reageert, voor een heel bord of één project. Je Machine vraagt het eerst, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Als iemand op een bord niet meer reageert, schrijft je Machine een concept voor de opvolging, in jouw toon en in hetzelfde gesprek. De functie staat uit totdat je die inschakelt. Als een van je skills bij het bord past, volgt het concept die skill, ook voor wat er eerst in de e-mail staat.

## Inschakelen

Tik op **⋯** op een bord en daarna op **Opvolging…**. Vink vervolgens **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** onder de naam van het bord tikken, of op **Volg ze op** in een fase met projecten waarop al 10+ dagen niet is gereageerd.

Voor één project tik je op **Opvolging…** in **⋯** op het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project gaat voor op die van het bord.

## Instellingen

- Standaard wacht je Machine 3 tot 7 dagen op een antwoord. Na de kortste wachttijd maakt hij een concept. Uiterlijk na de langste wachttijd verstuurt hij de opvolging, ook als je gebruik bijna op is.
- **Alleen op werkdagen**: op je vrije dagen wordt er niets geschreven of verstuurd (volgens **Instellingen** > **Meldingen** > **Werkuren**). Wat dan aan de beurt is, wacht tot de volgende werkdag. Aan voor Werk, uit voor Privé.
- Standaard volgt je Machine 1 tot 3 keer op. Hij verstuurt altijd het minimum en maakt voor de rest concepten. Als hij denkt dat je beter kunt stoppen, staat in het concept waarom ("Je Machine zou hier stoppen: sinds augustus zijn 9 e-mails onbeantwoord gebleven"). Het concept is dan niet aangevinkt: verstuur het, sla het over of kies **Opvolgingen hier stoppen**. Het maximum wordt nooit overschreden.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord of Vastgelopen of afgewezen. Met **Aanpassen** zet je fases aan of uit en stel je voor een fase een eigen wachttijd in.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt verstuurd via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** probeert je Machine het volgende toegestane kanaal.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die rij heeft.

## Eerst vragen of automatisch versturen

Standaard staat **Vraag het me voor het versturen** aan: concepten blijven in je to-do's staan. **Versturen zonder te vragen** geldt als een vaste toestemming voor dat bord of project, voor e-mails aan mensen die al in het gesprek zitten. Bij iets ongewoons of als versturen mislukt, en voor berichten aan iemand die nieuw is, wacht je Machine nog steeds op jou. Het niveau Zorgvuldig vraagt het altijd eerst. Een opvolging wordt nooit twee keer verstuurd.

Opvolgingen geven je nooit een melding, niet via push en niet via e-mail. De concepten staan in je lijst en in het ochtendoverzicht.

Als er in dat gesprek al een to-do staat onder **Wacht op anderen**, wordt de opvolging onderdeel van die to-do. Die komt terug op het moment waarop je erachteraan zou gaan, met **Schrijf een korte herinnering**, in plaats van als een tweede to-do.

Vlak voordat een opvolging wordt verstuurd, controleert je Machine het gesprek opnieuw. Als iemand sinds het concept iets heeft geschreven, wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". De to-do toont dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Daarmee vraag je een nieuw concept aan dat rekening houdt met het bericht.

## Opvolgingen controleren

Opvolgingen voor een bord verschijnen samen in één to-do, nooit één per e-mail. Terwijl de concepten worden geschreven, staat er "3 opvolgingen schrijven…". Daarna staat er bijvoorbeeld "8 opvolgingen klaar voor Alpha testers".

Met **Nakijken** zie je de opvolgingen onder elkaar, elk volledig uitgeschreven, zodat je ze allemaal achter elkaar kunt lezen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Gebruik j en k (of de pijltjestoetsen) om te navigeren. Druk op Enter om te versturen, op e om te bewerken, op s om over te slaan (en opnieuw om dat ongedaan te maken), op x om aan of uit te vinken en op c om wijzigingen te vragen. Met **Alles aangevinkt versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Bij elke opvolging staat een concept. Als je Machine er geen kan schrijven, staat erbij wat er eerst nodig is ("Geen concept. Eerst nodig: voor wie het is."). Het concept is dan niet aangevinkt. Met **Schrijven** vraag je het concept alsnog aan. Als er meer dan één mogelijke ontvanger is, staat er "Ontvanger: kies bij Versturen". Met **Versturen** kies je dan een ontvanger.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan de lijst. Het krijgt het label Overgeslagen en een knop **Ongedaan maken**. Als je de controle sluit, wordt het definitief overgeslagen. Je kunt een overgeslagen opvolging terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do in Gedaan, zolang er geen nieuwere opvolging is geweest. De opvolging van één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijft je Machine alle aangevinkte concepten, of alleen het huidige, zoals je aangeeft. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de oude tekst. Zolang het invoerveld open is of een herschrijving bezig is, kan er niets worden verstuurd. Een gewijzigd concept wordt opnieuw getoond voordat het verstuurd kan worden.

Als meerdere opvolgingen achter elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. De to-do laat zien hoever het versturen is: "3 van 8 versturen…". Met **Stop met versturen** stop je de rest. Een e-mail die al onderweg is, wordt nog verstuurd. De andere opvolgingen staan weer als concept in de controle, om later te versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails die vóór je Machine zijn verstuurd

Ook e-mails die je vanuit een andere app verstuurde voordat je Machine die mailbox las, tellen mee. Je Machine leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste e-mail zijn geciteerd). Drie e-mails zonder antwoord tellen dus als drie, en "Geen antwoord sinds" begint te tellen vanaf de eerste e-mail. Als je het maximum al hebt bereikt, maakt je Machine geen nieuw concept.

## Wanneer de opvolging stopt

Opvolgingen stoppen zodra iemand antwoordt, als het project is gewonnen, verloren, gearchiveerd of naar een gesloten fase is verplaatst, en als je een opvolging snoozet of overslaat. Voordat je Machine een concept schrijft, controleert hij het gesprek op nieuwe berichten. Zo valt hij niemand lastig die ergens anders al heeft geantwoord.

Een opvolging wordt ook afgesloten als iemand in datzelfde gesprek al opnieuw heeft geschreven. Een opvolging van een ander project telt niet mee. Als je Machine om een andere reden denkt dat een opvolging niet nodig is, blijft de to-do open en staat erbij waarom. Jij beslist wat je doet.

Met **Pauzeren** in **Opvolging…** pauzeer je een bord of project zonder opvolgingen uit te zetten. Er worden geen concepten geschreven of verstuurd, er wordt geen opvolgerronde afgerond en open opvolgingen blijven open. Kies een dag waarop de opvolgingen weer verdergaan of tik op **Hervatten** als je er klaar voor bent. Het wachten gaat verder vanaf waar het was gebleven en wat al aan de beurt was, komt één voor één terug. Intussen staat er **Gepauzeerd**.

Na de laatste opvolging zonder antwoord staat er bij het project "Geen antwoord na 3 opvolgingen". Het project wordt naar Vastgelopen of afgewezen verplaatst als die instelling aanstaat. Als de opvolging stopt voordat er iets is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als de e-mail is teruggestuurd en de ontvanger een ander adres heeft, wordt de opvolging daarheen gestuurd ("Teruggestuurd, nu naar <address>"). Als het adres van een concept wordt teruggestuurd voordat het is verstuurd, wordt de opvolging vastgehouden: "Niet verstuurd: <address> is teruggestuurd". De opvolging wordt naar het andere adres verplaatst en wacht daar totdat je op Versturen tikt.

Bij een opnieuw verstuurde e-mail kan ook worden aangegeven welk adres je moet gebruiken. Als je vanuit dezelfde mailbox binnen zeven dagen dezelfde onderwerpregel en tekst naar precies één ander adres hebt gestuurd, en beide e-mails in de opvolging staan, gebruikt je Machine de thread van de opnieuw verstuurde e-mail. Als een opvolging wachtte tot je een adres koos, maakt je Machine het concept opnieuw klaar zodra het adres duidelijk is.

Als er geen ander adres is, schakelen opvolgingen over naar LinkedIn of WhatsApp als dat is toegestaan en je daar contact hebt. Anders stoppen ze met "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je de opvolgingen ziet

In de kop van het bord staat "Opvolgingen aan, volgende do". Bij een project op het bord staat wanneer de volgende opvolging komt, of dat er een klaarstaat. Op de projectpagina staat wat er is verstuurd, ook wat automatisch is verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Met Included AI delen opvolgingen de maandelijkse ruimte voor concepten met to-do's die van tevoren zijn klaargezet. Zo raken ze die ruimte nooit op. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
