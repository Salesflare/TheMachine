---
title: Opvolgingen
area: graph
summary: Volg iemand automatisch op als die niet reageert, voor een heel bord of één project. Je wordt eerst om toestemming gevraagd, tenzij je anders instelt.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Als iemand op een bord niet meer reageert, maakt je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. Deze functie staat uit totdat je die inschakelt. Als een van je skills bij het bord past, volgt het concept die skill, ook wat er als eerste in de e-mail komt.

## Inschakelen

Tik op **⋯** op een bord en daarna op **Opvolging…**. Vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** onder de naam van het bord tikken, of op **Volg ze op** in een fase met projecten waarop al 10+ dagen geen reactie is gekomen.

Voor één project tik je op **Opvolging…** in het menu **⋯** op het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project gaat voor op die van het bord.

## Instellingen

- Standaard wacht je Machine 3 tot 7 dagen op een reactie. Na de kortste wachttijd wordt een concept gemaakt en uiterlijk na de langste wachttijd verstuurd, ook als je gebruiksruimte beperkt is.
- **Alleen op werkdagen**: op je vrije dagen wordt er geen concept gemaakt of verstuurd (volgens **Instellingen** > **Meldingen** > **Werkuren**), op 1 januari en op feestdagen uit een feestdagenkalender die je volgt in Google Calendar. Wat dan aan de beurt is, wacht tot de volgende werkdag in de ochtend. Aan voor **Werk**, uit voor **Privé**.
- Standaard wordt iemand 1 tot 3 keer opgevolgd. Je Machine verstuurt altijd het minimum en maakt voor de rest concepten. Als je Machine denkt dat je beter kunt stoppen, staat in het concept waarom ("The Machine zou hier stoppen: sinds augustus zijn 9 e-mails onbeantwoord gebleven"). Het concept is dan niet aangevinkt: verstuur het, sla het over of kies **Opvolgingen hier stoppen**. Het maximum wordt nooit overschreden.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord en ook niet Vastgelopen of afgewezen. Met **Aanpassen** zet je fases aan of uit en stel je per fase een eigen wachttijd in.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt verstuurd via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** wordt het volgende toegestane kanaal geprobeerd.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die rij heeft.

## Eerst vragen of automatisch versturen

Standaard staat **Vraag het me voor het versturen** aan: concepten wachten in je to-do's. **Versturen zonder te vragen** geldt als vaste toestemming voor dat bord of project, voor e-mails aan mensen die al in het gesprek zitten. Alles wat ongebruikelijk is of mislukt, of aan iemand nieuws is gericht, wacht nog steeds op jou. Op het niveau Voorzichtig wordt altijd om toestemming gevraagd. Een opvolging wordt nooit twee keer verstuurd.

Opvolgingen geven nooit een melding via push of e-mail. De concepten wachten in je lijst en in het ochtendoverzicht.

Als er in dat gesprek al een to-do is die op iemand wacht, onder **Wacht op anderen**, wordt die to-do opgevolgd. Die komt terug zoals op het geplande opvolgmoment, met **Schrijf een korte herinnering**, in plaats van dat er een tweede to-do bijkomt.

Vlak voordat een opvolging wordt verstuurd, wordt de conversatie opnieuw gecontroleerd. Als iemand sinds het concept iets heeft geschreven, wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". In de to-do zie je dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Daarmee vraag je om een nieuw concept waarin rekening wordt gehouden met het bericht.

## Opvolgingen nakijken

De opvolgingen van een bord verschijnen samen in één to-do, nooit één to-do per e-mail. Terwijl de concepten worden geschreven, staat er "3 opvolgingen schrijven…". Daarna staat er "8 opvolgingen klaar voor Alpha testers".

Met **Nakijken** zie je ze onder elkaar, elk volledig uitgeschreven, zodat je ze allemaal kunt lezen door te scrollen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Met een toetsenbord ga je met j en k (of de pijltjestoetsen) tussen opvolgingen. Enter verstuurt, e bewerkt, s slaat over (nogmaals om ongedaan te maken), x vinkt aan of uit en c vraagt om wijzigingen. Met **Alle aangevinkte versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Terwijl een opvolging wordt verstuurd, staat er op de knop "Versturen…". Als je het nakijken sluit, stopt het versturen niet. Je ziet nog steeds "1 opvolging wordt verstuurd" of waarom die niet is verstuurd.

Bij elke opvolging hoort een concept. Als er geen concept kan worden geschreven, staat er eerst wat daarvoor nodig is ("Geen concept. Eerst nodig: de ontvanger.") en is het niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Als een concept meer dan één mogelijke ontvanger heeft, staat er "Ontvanger: kiezen bij Versturen". Met **Versturen** wordt je gevraagd iemand te kiezen.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan. Het krijgt het label Overgeslagen en een optie **Ongedaan maken**. Het wordt definitief overgeslagen als je het nakijken sluit. Je kunt een overgeslagen opvolging terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do onder Gedaan, zolang er geen nieuwere opvolging is gekomen. De opvolging van één project is een gewone to-do.

Met **Wijzigingen vragen…** laat je alle aangevinkte concepten herschrijven, of alleen het huidige, op de manier die je aangeeft. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de vorige tekst. Zolang het invoerveld open is of een tekst wordt herschreven, kan er niets worden verstuurd. Een aangepast concept wordt opnieuw getoond voordat het verstuurd kan worden.

Als er meerdere opvolgingen na elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één om de 30 tot 45 seconden. In de to-do zie je hoe ver het versturen is: "3 van 8 versturen…". Met **Stop met versturen** stop je de rest. Eén opvolging die al onderweg is, wordt nog verstuurd. De andere komen als concepten terug in het overzicht om later te versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails verstuurd voordat je Machine ze las

Ook e-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox las, tellen mee. Je Machine leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste e-mail zijn geciteerd). Drie e-mails zonder reactie tellen dus als drie, en de periode zonder reactie wordt vanaf de eerste e-mail gerekend. Als je het maximum al hebt bereikt, wordt er geen nieuw concept gemaakt.

## Wanneer opvolgingen stoppen

Opvolgingen stoppen als iemand reageert, als het project is gewonnen of verloren, wordt gearchiveerd of naar een gesloten fase wordt verplaatst, en als je een opvolging snoozet of overslaat. Voordat je Machine een concept maakt, controleert hij het gesprek op nieuwere berichten. Zo blijft hij niemand lastigvallen die ergens anders al heeft gereageerd.

Een opvolging wordt ook afgesloten als iemand al opnieuw in hetzelfde gesprek heeft geschreven. Een opvolging van een ander project telt niet mee. Als je Machine om een andere reden denkt dat een opvolging niet nodig is, blijft de to-do open en staat erbij waarom. Jij beslist.

Met **Pauzeren** in **Opvolging…** pauzeer je een bord of project zonder opvolgingen uit te zetten. Er worden geen concepten gemaakt of berichten verstuurd, er wordt geen ronde afgesloten en open opvolgingen blijven open. Kies een dag waarop de opvolgingen worden hervat of tik op **Hervatten** als je er klaar voor bent. De wachttijd gaat verder waar die gebleven was en wat al aan de beurt was, komt één voor één terug. In de tussentijd staat er **Gepauzeerd**. Je andere berichten worden nog steeds verstuurd.

Na de laatste opvolging zonder reactie staat er bij het project "Geen reactie na 3 opvolgingen". Als die instelling aanstaat, wordt het project verplaatst naar Vastgelopen of afgewezen. Als de opvolgingen zijn gestopt voordat er iets is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als de e-mail van iemand is teruggestuurd en diegene een ander adres heeft, wordt de opvolging daarheen verstuurd ("Teruggestuurd, nu naar <address>"). Als een e-mailadres van een concept wordt teruggestuurd voordat het bericht is verstuurd, wordt het tegengehouden: "Niet verstuurd: <address> is teruggestuurd". De opvolging wordt verplaatst naar het andere adres en wacht daar op jouw opdracht om te versturen.

Bij opnieuw versturen kan ook worden aangegeven welk adres je moet gebruiken. Als je vanaf dezelfde mailbox binnen zeven dagen dezelfde onderwerpregel en tekst naar precies één ander adres hebt verstuurd, en beide e-mails bij de opvolging horen, gebruikt je Machine de conversatie van het opnieuw verstuurde bericht. Als je bij een opvolging nog een adres moest kiezen, wordt het concept opnieuw klaargezet zodra het adres duidelijk is.

Als er geen ander adres is, worden opvolgingen verplaatst naar LinkedIn of WhatsApp als dat is toegestaan en je daar met die persoon praat. Anders stoppen ze met "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je opvolgingen ziet

In de kop van het bord staat "Opvolgingen aan, volgende do". Bij een project op het bord staat wanneer de volgende opvolging is, of dat die klaarstaat. Op de projectpagina zie je welke berichten zijn verstuurd, ook berichten die automatisch zijn verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Met Included AI delen ze de beschikbare ruimte voor concepten van die maand met to-do's die vooraf zijn klaargezet, zodat die nooit opraakt. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
