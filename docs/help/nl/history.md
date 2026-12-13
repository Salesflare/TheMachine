---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mails, meetings, chats en Notion-pagina's, of alles, om te zoeken, te lezen en je mensen te leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mails, meetings, [Notion](notion.md)-pagina's en berichten van WhatsApp, Slack en Teams op, of meer als je daarvoor kiest (zie Hoe ver terug, hieronder). Zoeken vindt ze ook op betekenis, gesprekken tonen ze en de [Agenda](calendar.md) laat eerdere meetings zien.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat er aan je Graph wordt toegevoegd

Je [Graph](graph.md) houdt bij hoe dicht je bij mensen staat, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zijn. Je ziet het ook op de Tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van je Fleet op vragen als "wie kent wie" gebruiken deze gegevens uit werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mails.

De gegevens van ongeveer de laatste 13 maanden tellen mee. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat er nooit mee gebeurt

Er wordt nooit een to-do of belofte van gemaakt, het telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft privé, net als persoonlijke e-mails.

Behalve bij Zoeken op betekenis leest je AI-model deze gegevens maar op vier plekken:

- in zoekresultaten, bijvoorbeeld bij een vraag die je stelt of een to-do waaraan wordt gewerkt
- in e-mails met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [briefing voor een meeting](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- in e-mails die je zelf hebt geschreven, om te leren hoe je werkt (zie Notities uit je eigen berichten, hieronder)

## Wanneer dit gebeurt

Dit begint na de eerste scan van je berichten. Voor elke koppeling begint het pas als de eerste week is opgehaald, ook als je die koppeling later toevoegt. Het gebeurt langzaam op de achtergrond en pauzeert terwijl er een controle of synchronisatie loopt, wanneer een dienst vraagt om langzamer te gaan of wanneer je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is opgehaald, leest je Machine de e-mails die hij bewaart nog één keer voor boekings- en ticketgegevens. Zo verschijnen ook oudere boekingen bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en pauzeert om dezelfde redenen.

De koppeling gebruikt de toegang die hij al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn opgehaald, leest je Machine één keer de e-mails die je zelf hebt geschreven. Hij onthoudt hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan ziet en wat je afhandelt.

Het lezen van berichten in Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X en andere e-mails, en ongeveer één keer per dag wat je schrijft zodra het binnenkomt, wordt getest: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**. Bij elke notitie staat waar en wanneer je die hebt geschreven, met je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug, ook niet als je hetzelfde opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders vroeg, zegt niets over hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen blijvende informatie: "Ik neem nooit telefoontjes aan vóór 10 uur" wordt bewaard, "stuur het morgen" niet.
- Wat je tegen één klant zegt, blijft bij die klant. Alleen wat je tegen je eigen collega's zegt, en tegen niemand anders, geldt voor iedereen.
- Je Machine leest wat hij al heeft. Hiervoor wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Iets wat je tegen één klant zegt, blijft van die klant, op diens Graph-pagina. Het geldt alleen voor iedereen als je het uitsluitend tegen je eigen collega's hebt gezegd, via e-mail of een direct bericht. Groepschats en Slack-kanalen leveren nooit een regel voor iedereen op. Meerdere mensen bij één klant zijn nog steeds één klant. Een deal voor één klant blijft van die klant, ook als je er met een collega over praat. Uit andere groepschats wordt alleen informatie over één persoon bewaard, bijvoorbeeld wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwste bericht. Wat het vervangt, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** staat dan **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuws.
- Elke koppeling wordt apart verwerkt, in alle talen waarin je schrijft.
- Eén regel die je twee keer hebt geschreven, met andere woorden of vanuit twee invalshoeken, of in delen (een doel en de bijbehorende streefwaarde), wordt maar één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt op basis van je bericht duidelijk gemaakt over wie het gaat, of wordt de notitie weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dat tegen een klant hebt gezegd. Een persoonlijke notitie blijft buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond na de eerste scan. Het wacht terwijl er een controle loopt of een to-do wordt klaargezet, houdt rekening met de limieten van je abonnement zoals ander achtergrondwerk en gebruikt per keer hoogstens 8 kleine beurten. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Als je dit voor één koppeling wilt aanpassen, open je de kaart ervan in **Koppelingen**, daarna **Details**, en kies je **Geschiedenis**: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Bij een ruimere instelling gaat het verder vanaf waar het was gebleven; bij een beperktere instelling blijft staan wat al is binnengehaald. Op je eigen computer stel je dit met `history_days` in het instellingenbestand in voor alle koppelingen (0 schakelt het uit, of gebruik `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

Met **Alle** wordt alles opgehaald wat de bron beschikbaar heeft, in hetzelfde langzame tempo en pas na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn opgehaald. Een mailbox met 100,000 e-mails kost ongeveer anderhalve dag en 0.3 tot 1.5 GB schijfruimte.

Berichten van LinkedIn en X gaan 90 dagen terug en worden heel langzaam ingelezen: een paar kleine leesacties per uur, alleen overdag. Als de site tegenwerkt, gebeurt er een dag lang niets, zodat je account veilig blijft (`social_history_days`; met 0 schakel je dit uit).
