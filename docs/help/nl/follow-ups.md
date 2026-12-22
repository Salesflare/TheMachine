---
title: Opvolgingen
area: graph
summary: Laat automatisch opvolgen als iemand niet reageert, voor een heel bord of één project. Er wordt eerst om je toestemming gevraagd, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Als iemand op een bord niet meer reageert, maakt je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. De functie staat uit tot je die aanzet. Past een van je skills bij het bord, dan volgen de concepten die skill, ook wat er als eerste in de e-mail komt.

## Inschakelen

Tik op **⋯** op een bord en daarna op **Opvolging…**. Vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** onder de naam van het bord tikken, of op **Volg ze op** in een fase met projecten waarop al 10 dagen of langer geen reactie is gekomen.

Voor één project tik je op **Opvolging…** in het menu **⋯** van het bord of op de projectpagina. Met **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project gaat voor die van het bord.

## Instellingen

- Standaard wordt er 3 tot 7 dagen gewacht op een reactie. Na de kortste wachttijd wordt een concept gemaakt en uiterlijk na de langste wachttijd verstuurd, ook als je gebruikslimiet bijna bereikt is.
- **Alleen op werkdagen**: op je vrije dagen wordt er niets opgesteld of verstuurd (ingesteld via **Instellingen** > **Meldingen** > **Werkuren**). Wat dan aan de beurt is, wacht tot de volgende werkdag. Deze optie staat aan voor Werk en uit voor Persoonlijk.
- Standaard wordt er 1 tot 3 keer opgevolgd. Het minimum wordt altijd verstuurd en voor de rest worden concepten gemaakt. Denkt je Machine dat je beter kunt stoppen, dan staat in het concept waarom ("Je Machine zou hier stoppen: sinds augustus zijn 9 e-mails onbeantwoord gebleven") en is het niet aangevinkt. Je kunt het versturen, overslaan of **Opvolgingen hier stoppen** kiezen. Er wordt nooit vaker opgevolgd dan het maximum.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord of Vastgelopen of afgewezen. Met **Aanpassen** kun je fases aan- of uitzetten en voor een fase een eigen wachttijd instellen.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt verstuurd via hetzelfde kanaal als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** wordt het volgende toegestane kanaal geprobeerd.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die fase heeft.

## Eerst vragen of automatisch versturen

Standaard staat **Vraag het me voor het versturen** aan: concepten blijven in je to-do's staan. **Versturen zonder te vragen** is een doorlopende toestemming voor dat bord of project, voor e-mails aan mensen die al in het gesprek zitten. Bij iets ongewoons of als het versturen mislukt, en bij berichten aan iemand nieuw, wordt het nog steeds aan je voorgelegd. Met het niveau Zorgvuldig wordt altijd eerst toestemming gevraagd. Een opvolging wordt nooit twee keer verstuurd.

Je krijgt nooit meldingen over opvolgingen, niet via push en niet via e-mail. De concepten blijven in je lijst en in het ochtendoverzicht staan.

Staat er al een to-do voor die persoon in dat gesprek, onder **Wacht op anderen**, dan wordt die to-do opgevolgd. Hij komt terug zoals op het geplande opvolgmoment, met **Schrijf een korte herinnering**, in plaats van dat er een tweede to-do wordt gemaakt.

Vlak voor het versturen wordt het gesprek opnieuw gecontroleerd. Heeft iemand sinds het maken van het concept iets geschreven, dan wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". De to-do toont dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Met die laatste optie vraag je om een nieuw concept waarin het bericht is meegenomen.

## Opvolgingen nakijken

Opvolgingen voor een bord verschijnen samen in één to-do, nooit in een aparte to-do per e-mail. Terwijl de concepten worden gemaakt, staat er "3 opvolgingen schrijven…". Daarna staat er bijvoorbeeld "8 opvolgingen klaar voor Alpha testers".

Met **Nakijken** zie je alle opvolgingen onder elkaar, volledig uitgeschreven, zodat je ze met één keer scrollen kunt lezen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Gebruik je het toetsenbord, dan blader je met j en k (of de pijltjestoetsen), verstuur je met Enter, bewerk je met e, sla je over met s (en maak je dat opnieuw ongedaan), vink je aan of uit met x en vraag je om wijzigingen met c. Met **Alle aangevinkte versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Tijdens het versturen staat er op de knop "Bezig met versturen…". Als je het nakijken sluit, stopt het versturen niet. Je ziet nog steeds "1 opvolging wordt verstuurd" of waarom die niet is verstuurd.

Bij elke opvolging hoort een concept. Kan er geen worden geschreven, dan staat er wat eerst nodig is ("Geen concept. Eerst nodig: naar wie het moet.") en is de opvolging niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Zijn er meerdere mogelijke ontvangers voor een concept, dan staat er "Ontvanger: kies bij Versturen" en vraagt **Versturen** je om er een te kiezen.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan. Het krijgt de markering Overgeslagen en de optie **Ongedaan maken**. Pas als je het nakijken sluit, is het definitief overgeslagen. Je kunt een overgeslagen opvolging terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do onder Gedaan, zolang er geen nieuwere opvolging is gekomen. De opvolging van één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijf je alle aangevinkte concepten, of alleen het huidige, op de manier die je aangeeft. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de oude tekst. Zolang het veld openstaat of de tekst wordt herschreven, kan er niets worden verstuurd. Een aangepast concept wordt opnieuw getoond voordat het kan worden verstuurd.

Als er meerdere opvolgingen achter elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. In de to-do zie je de voortgang: "3 van de 8 versturen…". Met **Stop met versturen** stop je de rest. Een opvolging die al onderweg is, wordt nog verstuurd. De andere komen als concept terug in het nakijken, zodat je ze later kunt versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails verstuurd voordat je Machine ze las

Ook e-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox las, tellen mee. Je Machine leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste bericht zijn geciteerd). Drie e-mails zonder antwoord tellen dus als drie, en 'Geen antwoord sinds' wordt berekend vanaf de eerste. Heb je het maximum al bereikt, dan wordt er geen nieuw concept gemaakt.

## Wanneer de opvolging stopt

De opvolging stopt als de ontvanger reageert, als het project gewonnen, verloren of gearchiveerd is of naar een gesloten fase is verplaatst, en als je een opvolging snoozet of overslaat. Voordat er een concept wordt gemaakt, controleert je Machine het gesprek op nieuwe berichten. Zo blijft hij iemand niet lastigvallen die al ergens anders heeft geantwoord.

Een opvolging wordt ook gesloten als iemand opnieuw iets heeft geschreven in hetzelfde gesprek. Een opvolging van een ander project telt niet mee. Denkt je Machine om een andere reden dat opvolging niet nodig is, dan blijft de to-do open en staat erbij waarom. Jij beslist.

Met **Pauzeren** in **Opvolging…** pauzeer je een bord of project zonder de opvolging uit te zetten. Er worden geen concepten gemaakt of verstuurd, er wordt geen opvolgronde afgesloten en openstaande opvolgingen blijven open. Kies een dag waarop de opvolging wordt hervat, of tik op **Hervatten** als je er klaar voor bent. De wachttijd gaat verder waar die gebleven was en wat al aan de beurt was, komt één voor één terug. In de tussentijd staat er **Gepauzeerd**. Je andere berichten worden nog steeds verstuurd.

Na de laatste opvolging zonder antwoord staat er bij het project "Geen antwoord na 3 opvolgingen". Als die optie aanstaat, wordt het verplaatst naar Vastgelopen of afgewezen. Is de opvolging gestopt voordat er iets is verstuurd, dan staat er "Opvolging gestopt" en blijft het project in dezelfde fase.

Als de e-mail van de ontvanger is teruggestuurd en er een ander adres is, wordt de opvolging daarheen gestuurd ("Teruggestuurd, nu naar <address>"). Wordt een adres van een concept teruggestuurd voordat het verstuurd is, dan wordt het vastgehouden: "Niet verstuurd: <address> is teruggestuurd". Het wordt verplaatst naar het andere adres van de ontvanger en wacht tot je op Versturen tikt.

Bij een opnieuw verstuurde e-mail kan ook staan welk adres je moet gebruiken. Als je binnen zeven dagen vanuit dezelfde mailbox dezelfde onderwerpregel en tekst naar precies één ander adres hebt gestuurd, en beide e-mails onderdeel zijn van de opvolging, gebruikt de opvolging de thread van de opnieuw verstuurde e-mail. Wachtte een opvolging op jou om een adres te kiezen, dan wordt het concept opnieuw klaargezet zodra het adres duidelijk is.

Is er geen ander adres, dan gaat de opvolging verder via LinkedIn of WhatsApp als dat mag en je daar met die persoon praat. Anders stopt de opvolging met "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je de opvolging ziet

In de kop van het bord staat "Opvolging aan, volgende do". Bij een project op het bord staat wanneer de volgende opvolging plaatsvindt, of dat die klaarstaat. Op de projectpagina zie je wat er is verstuurd, ook wat automatisch is verstuurd.

Opvolgingen wachten als je Machine het druk heeft of bijna aan de gebruikslimiet zit, en worden later ingehaald. Bij Included AI delen ze de maandelijkse ruimte voor concepten met to-do's die vooraf zijn klaargezet, zodat ze die ruimte nooit opgebruiken. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
