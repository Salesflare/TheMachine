---
title: Stel The Machine vragen in Slack en Telegram
area: connections
summary: Stel vanuit Slack of Telegram vragen over je berichten, meetings en mensen, of draag werk over aan The Machine.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## Wat je kunt vragen

Schrijf zoals je zou schrijven tegen een assistent die je berichten, meetings, notities en mensen kent:

- “Wat staat er op mijn lijst?” laat zien hoeveel to-do's er onder **Voor jou** staan en welke vijf het belangrijkst zijn.
- “Wat vroeg mijn zus me laatst?” of “Wie is Kim?” wordt beantwoord op basis van je eigen berichten.
- “Maak hier een to-do van”, “snooze dit tot vrijdag” of “markeer de tweede als gedaan” wordt meteen uitgevoerd.
- “Schrijf Sam dat vrijdag goed uitkomt” wordt een to-do en The Machine gaat ermee aan de slag. Het concept verschijnt in de chat.

The Machine onthoudt de laatste paar berichten, zodat je gewoon verder kunt gaan: “en wanneer is dat?” Vraag “hoe weet je dat?” en hij vertelt waarop zijn antwoord is gebaseerd, bijvoorbeeld een e-mail uit december of iets wat je ooit aan ChatGPT hebt verteld.

## Waar je kunt schrijven

In Slack kun je The Machine rechtstreeks schrijven of hem in een kanaal noemen. Zolang alleen jij en The Machine in een thread schrijven, hoef je hem niet opnieuw te noemen. De functie wordt getest en is beschikbaar voor een aantal teams: [Slack](slack.md#the-machine-in-slack) legt uit hoe je hem toevoegt.

Stuur in Telegram een bericht naar [de bot van The Machine of je eigen bot](telegram.md#ask-it-anything). Hij antwoordt alleen op basis van je Machine, en alleen aan jou.

## Wie het antwoord kan lezen

In een Slack-kanaal verschijnt het antwoord op de plek waar je je vraag stelde. Het is gebaseerd op alles waar je toegang toe hebt en iedereen in het kanaal kan het lezen. Voeg “zeg het privé” toe om het antwoord in een direct bericht te krijgen.

Iedereen krijgt alleen antwoorden van zijn eigen Machine. De Slack-beheerders van je bedrijf kunnen privéberichten mogelijk exporteren.

## Wat hij doet zonder het eerst te vragen

The Machine beantwoordt vragen en past je to-do's aan als je dat vraagt. Er wordt niets naar iemand verstuurd zonder jouw toestemming: eerst laat The Machine je het volledige concept zien, en jij geeft goedkeuring voor dat bericht.

## Stoppen

Klik in Slack op **Stoppen** onder **Ik ga ermee aan de slag**, of open de to-do in de app en stop hem daar. Stuur in Telegram /new om opnieuw te beginnen.

De eigenaar of een beheerder van de Fleet kan de bot uit een Slack-werkruimte verwijderen via de Fleet-instellingen op de accountpagina. Lees voor Telegram [De bot verwijderen](telegram.md#remove-it).

## Goed om te weten

- Als een antwoord op zich laat wachten, laat The Machine weten dat hij nog zoekt. Als je Machine opnieuw opstart, krijg je het antwoord daarna.
- Voeg een afbeelding, pdf, scan, Office-bestand of tekstbestand toe aan je bericht. The Machine leest die ook. In een lange tabel doorzoekt hij elke rij en telt hij alles voor je op. In Slack werkt dit alleen als je werkruimte de bot toegang geeft tot bestanden. Zo niet, dan stelt hij een to-do voor met een link naar je bericht, als je eigen Slack is gekoppeld.
- Bij een lang resultaat zie je het eerste deel, met een link naar de to-do voor de rest.
