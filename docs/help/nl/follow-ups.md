---
title: Opvolging
area: graph
summary: Laat automatisch opvolgen als iemand niet reageert, voor een heel bord of één project. Er wordt eerst om je toestemming gevraagd, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Als iemand op een bord niet meer reageert, maakt je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. Deze functie staat uit tot je die aanzet. Als een van je skills bij het bord past, volgt het concept die skill, ook wat er eerst in de e-mail komt.

## Aanzetten

Kies **⋯** op een bord en daarna **Opvolging…**. Vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook **Opvolging uit** onder de naam van het bord kiezen, of **Volg ze op** in een fase met projecten waarop al 10 dagen of langer niet is gereageerd.

Voor één project kies je **Opvolging…** in het menu **⋯** op het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project gaat voor op die van het bord.

## Instellingen

- Standaard wacht de Machine 3 tot 7 dagen op een reactie. Na de kortste wachttijd wordt een opvolging klaargezet. Uiterlijk na de langste wachttijd wordt die verstuurd, ook als je gebruiksruimte krap is.
- **Alleen op werkdagen**: op je vrije dagen wordt niets klaargezet of verstuurd (ingesteld via **Instellingen** > **Meldingen** > **Werkuren**). Wat dan aan de beurt is, wacht tot de eerstvolgende werkdag. Standaard aan voor Werk en uit voor Persoonlijk.
- Standaard wordt er 1 tot 3 keer opgevolgd. De Machine verstuurt altijd het minimum en zet de rest als concept klaar. Als de Machine denkt dat je beter kunt stoppen, staat in het concept waarom ("The Machine zou hier stoppen: sinds augustus zijn er 9 e-mails onbeantwoord gebleven"). Het concept is dan niet aangevinkt: verstuur het, sla het over of kies **Opvolgingen hier stoppen**. Er wordt nooit vaker opgevolgd dan het maximum.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord of Vastgelopen of afgewezen. Met **Aanpassen** kun je fases aan- of uitzetten en voor een fase een eigen wachttijd instellen.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt verstuurd via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** probeert de Machine het volgende toegestane kanaal.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die fase heeft.

## Eerst vragen of automatisch versturen

**Vraag het me voor het versturen** is de standaardinstelling: concepten blijven bij je to-do's staan. **Versturen zonder te vragen** geldt voortaan voor dat bord of project en voor e-mails aan mensen die al in het gesprek zitten. Bij iets ongewoons of als er iets misgaat, en bij berichten aan iemand nieuws, wacht de Machine nog steeds op je. Bij het niveau Zorgvuldig wordt het altijd eerst gevraagd. Een opvolging wordt nooit twee keer verstuurd.

Je krijgt nooit een melding over opvolgingen, niet via push en niet via e-mail. De concepten staan in je lijst en in het ochtendoverzicht.

Staat er in dat gesprek al een to-do onder **Wacht op anderen**, dan wordt die to-do opgevolgd. Hij komt op het ingestelde opvolgmoment terug, met **Schrijf een korte herinnering**, in plaats van dat er een tweede to-do bijkomt.

Vlak voordat een bericht wordt verstuurd, controleert de Machine het gesprek opnieuw. Heeft iemand sinds het concept iets geschreven, dan wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". De to-do toont dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Daarmee vraag je om een nieuw concept waarin het bericht wordt meegenomen.

## Opvolgingen nakijken

Opvolgingen voor een bord komen samen in één to-do, nooit in een aparte to-do per e-mail. Terwijl de concepten worden gemaakt, staat er "3 opvolgingen schrijven…". Daarna staat er bijvoorbeeld "8 opvolgingen klaar voor Alpha-testers".

Met **Nakijken** zie je de opvolgingen onder elkaar, allemaal volledig uitgeschreven, zodat je ze achter elkaar kunt lezen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Gebruik op een toetsenbord j en k (of de pijltjestoetsen) om te navigeren, Enter om te versturen, e om te bewerken, s om over te slaan (en nogmaals om ongedaan te maken), x om aan of uit te vinken en c om wijzigingen te vragen. Met **Alle aangevinkte versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Bij elke opvolging staat het concept. Als er nog iets nodig is om het te schrijven, staat dat erbij ("Geen concept. Eerst nodig: naar wie het gaat."). Het concept is dan niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Als een concept meerdere mogelijke ontvangers heeft, staat er "Ontvanger kiezen bij Versturen". Met **Versturen** kies je dan de ontvanger.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan de lijst. Het krijgt de status Overgeslagen en de optie **Ongedaan maken**. Het is definitief overgeslagen zodra je de controle sluit. Je kunt een overgeslagen opvolging terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do onder Gedaan, zolang er geen nieuwere opvolging is gekomen. De opvolging van één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijf je alle aangevinkte concepten, of alleen het huidige, zoals jij aangeeft. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de oude tekst. Zolang het invoerveld open is of de tekst wordt herschreven, kan er niets worden verstuurd. Een aangepast concept wordt opnieuw getoond voordat het kan worden verstuurd.

Als er meerdere berichten achter elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. De to-do laat zien hoe ver het proces is: "3 van de 8 versturen…". Met **Stop met versturen** stop je de rest. Een bericht dat al onderweg is, wordt nog wel verstuurd. De andere blijven als concepten klaarstaan om later te versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails die je vóór je Machine hebt verstuurd

Ook e-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox heeft gelezen, tellen mee. De Machine leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste bericht zijn geciteerd). Drie e-mails zonder antwoord tellen dus als drie, en "Geen antwoord sinds" wordt gerekend vanaf de eerste e-mail. Als je het maximum al hebt bereikt, wordt er geen nieuw concept gemaakt.

## Wanneer de opvolging stopt

Opvolgingen stoppen als iemand reageert, als het project is gewonnen, verloren of gearchiveerd, als het naar een gesloten fase is verplaatst, en als je een opvolging snoozet of overslaat. Voordat de Machine een concept maakt, controleert hij het gesprek op nieuwe berichten. Zo blijft hij niemand herinneren die ergens anders al heeft geantwoord.

Een opvolging wordt ook afgesloten als iemand in datzelfde gesprek alweer heeft geschreven. Een opvolging voor een ander project telt niet mee. Als de Machine om een andere reden denkt dat een opvolging niet nodig is, blijft de to-do open en staat erbij waarom. Jij beslist wat je doet.

Met **Pauzeren** in **Opvolging…** pauzeer je een bord of project zonder de opvolgingen uit te zetten. Er worden geen concepten klaargezet of verstuurd, er komt geen ronde ten einde en open to-do's voor opvolging blijven open. Kies een dag om weer verder te gaan, of tik op **Hervatten** als je klaar bent. De wachttijd loopt verder vanaf waar die was gebleven en wat al aan de beurt was, komt één voor één terug. In de tussentijd staat er **Gepauzeerd**.

Na de laatste opvolging zonder antwoord staat er bij het project "Geen antwoord na 3 opvolgingen". Als die instelling aanstaat, wordt het project naar Vastgelopen of afgewezen verplaatst. Als de opvolgingen zijn gestopt voordat er een bericht is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als de e-mail van iemand is teruggekomen en die persoon een ander adres heeft, wordt de opvolging daarheen gestuurd ("Teruggekomen, nu naar <address>"). Als een adres van een concept terugkomt voordat het bericht is verstuurd, wordt het vastgehouden: "Niet verstuurd: <address> is teruggekomen". De opvolging wordt verplaatst naar het andere adres en wacht daar tot je op Versturen tikt.

Als er geen ander adres is, worden opvolgingen verplaatst naar LinkedIn of WhatsApp als dat is toegestaan en je daar met die persoon praat. Anders stoppen ze met "E-mail teruggekomen". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je de opvolgingen ziet

In de kop van het bord staat "Opvolging aan, volgende: do". Bij een project op het bord zie je de volgende opvolging, of dat er een klaarstaat. Op de projectpagina staat wat er is verstuurd, ook wat automatisch is verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Met Included AI delen ze de maandelijkse ruimte voor concepten met to-do's die vooraf zijn klaargezet, zodat ze die ruimte nooit helemaal opgebruiken. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
