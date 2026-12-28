---
title: Stel The Machine vragen in Slack en Telegram
area: connections
summary: Stel vragen over je berichten, meetings en mensen, of draag werk over vanuit een chat in Slack of je eigen Telegram-bot.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: fa3878c5cf3077cd
---
## Wat je kunt vragen

Schrijf zoals je zou schrijven tegen een assistent die je berichten, meetings, notities en mensen kent:

- “Wat staat er op mijn lijst?” laat zien hoeveel to-do's er onder **Voor jou** staan en welke vijf het belangrijkst zijn.
- “Wat vroeg mijn zus me laatst?” of “Wie is Kim?” wordt beantwoord op basis van je eigen berichten.
- “Maak hier een to-do van”, “snooze dit tot vrijdag” of “markeer de tweede als gedaan” wordt meteen uitgevoerd.
- “Schrijf Sam dat vrijdag goed uitkomt” wordt een to-do en The Machine gaat ermee aan de slag. Het concept verschijnt in de chat.

Hij onthoudt de laatste berichten, zodat je gewoon kunt doorgaan met “en wanneer is dat?”

## Waar je kunt schrijven

In Slack kun je The Machine rechtstreeks schrijven of hem in een kanaal noemen. Zolang alleen jij en The Machine in een thread schrijven, hoef je hem niet opnieuw te noemen. De functie wordt getest en is beschikbaar voor een aantal teams: [Slack](slack.md#the-machine-in-slack) legt uit hoe je hem toevoegt.

In Telegram schrijf je naar [je eigen bot](telegram.md#ask-it-anything). Alleen jij kunt hem gebruiken.

## Wie het antwoord kan lezen

In een Slack-kanaal verschijnt het antwoord op de plek waar je je vraag stelde. Het is gebaseerd op alles waar je toegang toe hebt en iedereen in het kanaal kan het lezen. Voeg “zeg het privé” toe om het antwoord in een direct bericht te krijgen.

Iedereen krijgt alleen antwoorden van zijn eigen Machine.

## Wat er gebeurt zonder dat je erom vraagt

The Machine beantwoordt vragen en past je to-do's aan als je dat vraagt. Er wordt niets naar iemand verstuurd zonder jouw toestemming: eerst laat The Machine je het volledige concept zien, en jij geeft goedkeuring voor dat bericht.

## Stoppen

Klik in Slack op **Stoppen** onder **Ik ga ermee aan de slag**, of open de to-do in de app en stop hem daar. Stuur in Telegram /new om opnieuw te beginnen.

De eigenaar of een beheerder van de Fleet kan de bot uit een Slack-werkruimte verwijderen via de Fleet-instellingen op de accountpagina. Lees voor Telegram [De bot verwijderen](telegram.md#remove-it).

## Goed om te weten

- Als een antwoord op zich laat wachten, laat The Machine weten dat hij nog zoekt. Als je Machine opnieuw opstart, krijg je het antwoord daarna.
- In Slack kan The Machine nog geen bestanden lezen. Hij stelt voor om er een to-do van te maken, met een link naar je bericht als je eigen Slack is gekoppeld.
- Bij een lang resultaat zie je het eerste deel, met een link naar de to-do voor de rest.
