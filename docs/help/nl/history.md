---
title: Geschiedenis
area: connections
summary: Standaard ongeveer een jaar aan oudere e-mail, meetings en berichten uit WhatsApp, Slack en Teams, of alles als je dat kiest. Doorzoek en lees ze, en kom meer te weten over je contacten. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## Wat er wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings en berichten uit WhatsApp, Slack en Teams op, of meer als je dat kiest (zie Hoe ver terug, hieronder). Je vindt ze met Zoeken, ook op betekenis. Threads tonen de berichten en de [Agenda](calendar.md) toont meetings uit het verleden.

Bij elke koppeling in **Koppelingen** staat hoe ver terug de geschiedenis gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat het toevoegt aan je Graph

Je [Graph](graph.md) houdt bij hoe close je met mensen bent, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zijn. Je ziet de geschiedenis ook in de tijdlijn van een persoon of organisatie, zodat het laatste contact er altijd bij staat. Antwoorden in je Fleet op de vraag wie iemand kent, gebruiken geschiedenis van werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

De geschiedenis telt ongeveer de afgelopen 13 maanden mee. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat het nooit doet

Er wordt nooit een to-do of belofte van gemaakt. De geschiedenis telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

Afgezien van Zoeken op betekenis leest je AI-model de geschiedenis maar op vier plekken:

- in zoekresultaten, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- in e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- één keer per mailbox, de e-mail die je zelf hebt geschreven, om te leren hoe je werkt (zie Notities uit je oudere e-mail, hieronder)

## Wanneer het gebeurt

Het begint nadat je berichten voor het eerst zijn bekeken. Voor elke koppeling begint het pas als de eerste week ervan voorbij is, ook als je de koppeling later toevoegt. Het draait langzaam op de achtergrond en pauzeert wanneer er een controle of synchronisatie bezig is, wanneer een dienst vraagt om het rustiger aan te doen of wanneer je Machine weinig ruimte heeft. Nieuwe berichten krijgen altijd voorrang.

Zodra de geschiedenis van een mailbox is opgehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je oudere e-mail

Zodra de geschiedenis en nieuwe e-mail van een mailbox zijn opgehaald, leest je Machine één keer de e-mail die je zelf hebt geschreven. Het onthoudt hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag doet en wat je afhandelt. Je vindt deze inzichten onder **Leren**, bij **Wat ik heb geleerd**, met de datum waarop je ze schreef en je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Wat je verwijdert, komt niet terug.

- Alleen je eigen woorden tellen. Wat iemand anders vroeg, zegt niet hoe jij werkt.
- Wat je één klant vertelde, blijft bij die klant op zijn Graph-pagina, tenzij uit je tekst blijkt dat dit is hoe je voor iedereen werkt, of tenzij je het alleen aan je eigen collega's vertelde. Meerdere mensen bij één klant gelden nog steeds als één klant. Een deal met één klant blijft ook van die klant als je er met een collega over sprak.
- Als een nieuwere e-mail van jou iets verandert, geldt de nieuwere versie.
- Elke mailbox wordt apart verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer schreef, in andere woorden of vanuit twee kanten, of in delen (een doel en de streefwaarde), wordt maar één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt op basis van je bericht duidelijk gemaakt om wie het gaat, of wordt die persoon weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond vrijhouden voor je koor is Persoonlijk, ook als je dat aan een klant vertelde. Een persoonlijke notitie blijft buiten werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond nadat je berichten voor het eerst zijn bekeken. Het houdt rekening met de limieten van je abonnement, net als ander achtergrondwerk, en gebruikt maximaal 8 kleine beurten per mailbox. Met `history_notes: false` in het instellingenbestand schakel je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling wijzigen door de kaart ervan te openen in **Koppelingen**, daarna **Details** te kiezen en vervolgens bij **Geschiedenis** een optie te selecteren: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het ophalen verder vanaf waar het was gestopt. Als je minder ver teruggaat, blijft behouden wat al is opgehaald. Op je eigen computer stel je dit met `history_days` in het instellingenbestand in voor alle koppelingen (0 schakelt het uit, of gebruik `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

**Alle** haalt op wat de bron beschikbaar heeft, in hetzelfde trage tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn opgehaald. Voor een mailbox met 100.000 e-mails duurt dit ongeveer anderhalve dag en neemt het 0,3 tot 1,5 GB schijfruimte in beslag.

Berichten van LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag, en een dag lang geen leesbeurten als de site tegenwerkt. Zo blijft je account veilig (`social_history_days`, 0 schakelt dit uit).
