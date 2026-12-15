---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mail, meetings, chats en Notion-pagina's, of alles wat er is. Zo kun je zoeken, lezen en je mensen leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## Wat erin wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams op. Je kunt ook verder teruggaan (zie Hoe ver terug, hieronder). Je kunt erin zoeken, ook op betekenis. Je ziet de berichten in threads en eerdere meetings in de [Agenda](calendar.md).

Bij elke koppeling in **Koppelingen** staat hoe ver die teruggaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat het toevoegt aan je Graph

Je [Graph](graph.md) telt deze geschiedenis mee: hoe close je bent met mensen, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zijn. Je ziet de geschiedenis ook in de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van je Fleet op de vraag wie iemand kent, gebruiken deze geschiedenis uit werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

De geschiedenis telt ongeveer de laatste 13 maanden mee. Oudere berichten kun je wel zoeken en lezen.

## Wat het nooit doet

Het maakt nooit een to-do of belofte, telt nooit als nieuw, start nooit een controle en voegt nooit iets toe aan een project. Persoonlijke geschiedenis blijft privé, net als persoonlijke e-mail.

Behalve bij zoeken op betekenis leest je AI-model de geschiedenis alleen op deze vier momenten:

- als zoekresultaat, bijvoorbeeld voor een vraag die je stelt of een to-do waar aan gewerkt wordt
- bij e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- voor een [meetingbriefing](calendar.md#ready-for-your-meetings): aantekeningen van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- om te leren hoe je werkt, uit de e-mail die je zelf hebt geschreven (zie Notities uit je eigen berichten, hieronder)

## Wanneer het gebeurt

Het begint nadat je berichten voor het eerst zijn bekeken. Voor elke koppeling start het pas als de eerste week voorbij is, ook als je de koppeling later toevoegt. Het gebeurt langzaam op de achtergrond en pauzeert terwijl er een controle of synchronisatie loopt, als een service vraagt om het rustiger aan te doen of als je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is opgehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen ook oudere boekingen bij [reizen en evenementen](calendar.md#trips-and-events). Dit gaat net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn opgehaald, leest je Machine eenmalig de e-mail die je zelf hebt geschreven. Het onthoudt hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan wilt hebben en wat je afhandelt.

Het uitlezen van Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere berichten, en ongeveer één keer per dag wat je schrijft zodra het binnenkomt, wordt getest. Met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt de notities onder **Leren**, **Wat ik heb geleerd**. Bij elke notitie staat waar en wanneer je die hebt geschreven, met je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug, ook niet als je hetzelfde opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders vraagt, zegt niets over hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen dingen die blijvend zijn: "Ik neem nooit telefoontjes aan voor 10 uur" wordt bewaard, "stuur het morgen" niet.
- Wat je een klant vertelt, blijft bij die klant. Alleen wat je uitsluitend aan je eigen collega's vertelt, geldt voor iedereen.
- Wat je over jezelf, je product of je huis zegt, wordt als informatie over jou bewaard onder Wat ik heb geleerd, nooit onder de persoon tegen wie je het zei. Op de pagina van die persoon staat alleen wat over die persoon gaat, zoals diens prijs of bestelling, als je die persoon bij naam noemt.
- Het leest wat je Machine al heeft. Er wordt niets opgevraagd bij Slack, WhatsApp of een andere service.
- Wat je een klant vertelt, blijft van die klant op diens Graph-pagina. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, per e-mail of in een direct bericht. Groepschats en Slack-kanalen leveren nooit een regel op die voor iedereen geldt. Meerdere mensen bij één klant tellen nog steeds als één klant. Een deal voor één klant blijft van die klant, ook als je er met een collega over hebt gesproken. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwere bericht. Wat daardoor wordt vervangen, verdwijnt uit Wat ik heb geleerd. Je vindt **Ongedaan maken** onder **Wijzigingen**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuwers.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer hebt geschreven, in andere woorden of vanuit twee kanten, of in delen (een doel en de bijbehorende streefwaarde), wordt één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt op basis van je bericht vermeld om wie het gaat, of wordt de notitie weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden: een avond vrijhouden voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Persoonlijke notities blijven buiten werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Het gebeurt op de achtergrond nadat je berichten voor het eerst zijn bekeken. Het wacht terwijl een controle loopt of een to-do wordt klaargezet, houdt rekening met de limieten van je abonnement, net als ander achtergrondwerk, en gebruikt maximaal 8 korte beurten per keer. Met `history_notes: false` in het instellingenbestand zet je het uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling aanpassen: open de kaart ervan in **Koppelingen**, tik op **Details** en kies **Geschiedenis**: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het ophalen verder waar het was gebleven. Als je minder ver teruggaat, blijven de al opgehaalde berichten bewaard. Op je eigen computer stel je dit voor alle koppelingen in met `history_days` in het instellingenbestand (0 zet het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

**Alle** haalt alles op wat de bron heeft, in hetzelfde trage tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn opgehaald. Een mailbox met 100.000 e-mails neemt ongeveer anderhalve dag in beslag en gebruikt 0,3 tot 1,5 GB schijfruimte.

Berichten uit LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag. Als de site tegenwerkt, worden ze een dag niet gelezen, zodat je account veilig blijft (`social_history_days`, 0 zet het uit).
