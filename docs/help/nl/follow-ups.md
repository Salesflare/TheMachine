---
title: Opvolgingen
area: graph
summary: Volg iemand automatisch op als die niet reageert, voor een heel bord of één project. Je wordt eerst om toestemming gevraagd, tenzij je iets anders instelt.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Als iemand op een bord niet meer reageert, maakt je Machine een concept voor de opvolging, in jouw stijl en in hetzelfde gesprek. Opvolging staat uit totdat je die aanzet. Past een van je skills bij het bord, dan volgen de concepten die skill, ook wat er eerst in de e-mail staat.

## Aanzetten

Tik op **⋯** op een bord, daarna op **Opvolging…** en vink **Opvolgen als er geen antwoord komt** aan. Dit geldt voor elk project op dat bord. Je kunt ook op **Opvolging uit** tikken onder de naam van het bord, of op **Volg ze op** in een fase met projecten waarop al meer dan 10 dagen geen antwoord is gekomen.

Voor één project tik je op **Opvolging…** in **⋯** op het bord of op de projectpagina. Bij **Voor dit project** kies je **Aan**, **Uit** of de instelling van het bord. De eigen instelling van een project gaat voor op die van het bord.

## Instellingen

- Wacht standaard 3 tot 7 dagen op een antwoord. Na de kortste wachttijd wordt een concept gemaakt en na de langste wachttijd verstuurd, ook als je gebruiksruimte krap is.
- **Alleen op werkdagen**: op je vrije dagen wordt niets gemaakt of verstuurd (via **Instellingen** > **Meldingen** > **Werkuren**). Wat dan aan de beurt is, wacht tot de volgende werkdag. Standaard aan voor Werk en uit voor Persoonlijk.
- Volg standaard 1 tot 3 keer op. Het minimum wordt altijd verstuurd en de rest wordt als concept klaargezet. Als je Machine denkt dat je beter kunt stoppen, staat in het concept waarom ("Je Machine zou hier stoppen: sinds augustus zijn 9 e-mails onbeantwoord gebleven"). Het concept is niet aangevinkt: je kunt het versturen, overslaan of **Opvolgingen hier stoppen** kiezen. Het maximum wordt nooit overschreden.
- **Fases**: standaard **Alle open fases**, dus niet de laatste fase van het bord en ook niet Vastgelopen of afgewezen. Met **Aanpassen** zet je fases aan of uit en stel je per fase een eigen wachttijd in.
- **Kanalen**: de gekoppelde kanalen waarmee je berichten kunt versturen. Een opvolging wordt via hetzelfde kanaal verstuurd als het laatste bericht. Met **Ander kanaal als er geen antwoord komt** wordt het volgende toegestane kanaal geprobeerd.
- **Na de laatste naar Vastgelopen of afgewezen verplaatsen**: staat aan als het bord die fase heeft.

## Eerst vragen of automatisch versturen

**Vraag het me voor het versturen** is de standaardinstelling: concepten blijven bij je to-do's staan. **Versturen zonder te vragen** geldt als een vaste toestemming voor dat bord of project, voor e-mails aan mensen die al in het gesprek zitten. Iets ongewoons of wat niet lukt, en berichten aan iemand nieuw, wacht nog steeds op jou. Bij het niveau Zorgvuldig wordt altijd eerst toestemming gevraagd. Een opvolging wordt nooit twee keer verstuurd.

Je krijgt nooit meldingen, via push of e-mail, over opvolgingen. De concepten staan in je lijst en in het ochtendoverzicht.

Vlak voordat een opvolging wordt verstuurd, wordt het gesprek opnieuw gecontroleerd. Als iemand sinds het maken van het concept iets heeft geschreven, wordt het niet verstuurd: "Niet verstuurd: nieuw bericht in het gesprek". De to-do toont dat bericht, wie het heeft geschreven en wanneer, met **Lezen** en **Opnieuw voor dit bericht**. Die laatste optie maakt een nieuw concept waarin het bericht is verwerkt.

## Opvolgingen nakijken

Opvolgingen voor een bord staan samen in één to-do, nooit in een aparte to-do per e-mail. Terwijl de concepten worden gemaakt, staat er "3 opvolgingen schrijven…", daarna "8 opvolgingen klaar voor Alpha-testers".

Met **Nakijken** zie je ze onder elkaar, elk volledig uitgeschreven, zodat je ze allemaal kunt lezen door te scrollen. Bij de huidige opvolging staan **Versturen**, **Bewerken** en **Overslaan**. Op een toetsenbord ga je met j en k (of de pijltjestoetsen) naar de volgende of vorige opvolging. Druk op Enter om te versturen, op e om te bewerken, op s om over te slaan (nogmaals indrukken maakt dat ongedaan), op x om aan of uit te vinken en op c om wijzigingen aan te vragen. Met **Alles aangevinkt versturen** verstuur je de opvolgingen die nog zijn aangevinkt.

Elke opvolging heeft een concept. Als er geen concept kan worden gemaakt, staat er wat eerst nodig is ("Geen concept. Eerst nodig: naar wie het gaat.") en is het niet aangevinkt. Met **Schrijven** vraag je toch om een concept. Als er meerdere mogelijke ontvangers zijn, staat er "Ontvanger kiezen bij Versturen" en vraagt **Versturen** je om een ontvanger te kiezen.

Met **Overslaan** vink je een concept uit en verplaats je het naar onderaan. Het krijgt het label Overgeslagen en een optie **Ongedaan maken**. Het wordt definitief overgeslagen als je de controle sluit. Een overgeslagen opvolging kun je terughalen met **Terughalen** bij de opvolgingen van het project of bij de to-do in **Gedaan**, zolang er geen nieuwere opvolging is geweest. Een opvolging voor één project is een gewone to-do.

Met **Wijzigingen vragen…** herschrijf je alle aangevinkte concepten of alleen het huidige, op basis van wat je vraagt. Er wordt niets verstuurd en met **Wijziging ongedaan maken** herstel je de vorige tekst. Zolang het invoerveld openstaat of een herschrijving bezig is, kan er niets worden verstuurd. Een gewijzigd concept wordt opnieuw getoond voordat het kan worden verstuurd.

Als er meerdere opvolgingen achter elkaar worden verstuurd, ook met Versturen zonder te vragen, verstuurt elke mailbox er één per 30 tot 45 seconden. In de to-do zie je hoe ver het is: "3 van 8 versturen…". Met **Stop met versturen** stop je de rest. Wat al onderweg is, wordt nog verstuurd. De overige opvolgingen komen als concept terug in de controle, om later te versturen ("Gestopt. 1 verstuurd, 11 als concept bewaard.").

## E-mails verstuurd voordat je Machine ze las

E-mails die je vanuit een andere app hebt verstuurd voordat je Machine die mailbox heeft gelezen, tellen ook mee. Je Machine leest het gesprek zelf (of, als dat niet lukt, de eerdere e-mails die in je laatste bericht zijn geciteerd). Drie e-mails zonder antwoord tellen dus als drie, en "Geen antwoord sinds" wordt berekend vanaf de eerste e-mail. Als je het maximum al hebt bereikt, wordt er geen nieuw concept gemaakt.

## Wanneer de opvolging stopt

Opvolgingen stoppen zodra iemand antwoordt, het project is gewonnen, verloren, gearchiveerd of naar een gesloten fase is verplaatst, en wanneer je een opvolging snoozet of overslaat. Voordat er een concept wordt gemaakt, controleert je Machine het gesprek op nieuwere berichten. Zo blijft hij iemand niet lastigvallen die ergens anders al heeft geantwoord.

Een opvolging wordt ook gesloten als iemand al opnieuw iets heeft geschreven in hetzelfde gesprek. Een opvolging voor een ander project telt niet mee. Als je Machine om een andere reden denkt dat een opvolging niet nodig is, blijft de to-do open en staat erbij waarom. Jij beslist.

Met **Pauzeren** in **Opvolging…** pauzeer je een bord of project zonder opvolgingen uit te zetten. Er worden geen concepten gemaakt of verstuurd, er wordt geen ronde afgerond en openstaande opvolgingen blijven open. Kies een dag om te hervatten of tik op **Hervatten** als je zover bent. De wachttijd gaat verder waar die gebleven was en wat al aan de beurt was, komt één voor één. Ondertussen staat er **Gepauzeerd**.

Na de laatste opvolging zonder antwoord staat er bij het project "Geen antwoord na 3 opvolgingen". Het wordt naar Vastgelopen of afgewezen verplaatst als die optie aanstaat. Als je stopt voordat er iets is verstuurd, staat er "Opvolgingen gestopt" en blijft het project in dezelfde fase.

Als de e-mail is teruggestuurd en de ontvanger een ander adres heeft, wordt de opvolging daarheen gestuurd ("Teruggestuurd, nu naar <address>"). Als een adres wordt teruggestuurd voordat het concept is verstuurd, wordt het vastgehouden: "Niet verstuurd: <address> is teruggestuurd". De opvolging wordt naar het andere adres verplaatst en wacht daar tot je op Versturen tikt.

Als er geen ander adres is, worden opvolgingen naar LinkedIn of WhatsApp verplaatst als dat is toegestaan en je daar contact hebt. Anders stoppen ze met de melding "E-mail teruggestuurd". Als het project belangrijk is, krijg je een to-do om een nieuw adres te zoeken.

## Waar je dit ziet

In de kop van het bord staat "Opvolging aan, volgende do". Bij een project op het bord zie je de volgende opvolging of dat er een klaarstaat. Op de projectpagina staat wat er is verstuurd, ook wat automatisch is verstuurd.

Opvolgingen wachten als je Machine bezig is of bijna aan de gebruikslimiet zit, en worden later ingehaald. Op een gedeeld bord volgt alleen de Machine van de projecteigenaar op.
