---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere mail, meetings, chats en Notion-pagina's, of alles, om te zoeken, lezen en je mensen te leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams op, of meer als je daarvoor kiest (zie Hoe ver terug, hieronder). Je kunt ze vinden met Zoeken, ook op betekenis. Threads tonen ze ook, en in de [Agenda](calendar.md) zie je meetings uit het verleden.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat dit toevoegt aan je Graph

Je [Graph](graph.md) houdt bij hoe dicht je bij mensen staat, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van Fleet op de vraag wie iemand kent, gebruiken dit uit werkaccounts, met dezelfde [deelregels](sharing-rules.md) als voor nieuwe mail.

Dit telt mee voor ongeveer de afgelopen 13 maanden. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat dit nooit doet

Er wordt nooit een to-do of belofte van gemaakt. Het telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke mail.

Behalve bij Zoeken op betekenis leest je AI-model dit alleen op vier plekken:

- in zoekresultaten, bijvoorbeeld bij een vraag die je stelt of een to-do waaraan wordt gewerkt
- in mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- in berichten die je zelf per e-mail of in chats hebt geschreven, om te leren hoe je werkt (zie Notities uit je eigen berichten hieronder)

## Wanneer het wordt verwerkt

Dit begint nadat je berichten voor het eerst zijn bekeken. Per koppeling begint het pas zodra de eerste week is verwerkt, ook als je de koppeling later toevoegt. Het draait langzaam op de achtergrond en wordt gepauzeerd terwijl er een controle of synchronisatie loopt, als een dienst vraagt om het rustiger aan te doen of als je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is verwerkt, leest je Machine de bewaarde mail nog een keer voor boekings- en ticketgegevens. Zo verschijnen oudere boekingen ook bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en wordt om dezelfde redenen gepauzeerd.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn verwerkt, leest je Machine één keer de mail die je zelf hebt geschreven. Het bewaart hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan wilt hebben en wat je afhandelt.

Het lezen van Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere berichten, en wat je zelf schrijft zodra het binnenkomt, ongeveer één keer per dag, wordt momenteel getest: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je het aan.

De notities staan onder **Leren**, **Wat ik heb geleerd**. Bij elke notitie staat waar en wanneer je die hebt geschreven, met je eigen woorden. Je kunt notities **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug, ook niet als je hetzelfde opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niet hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen dingen die blijvend zijn: „Ik neem nooit voor 10 uur telefoontjes aan” wordt bewaard, „stuur het morgen” niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je aan je eigen collega's hebt verteld, en aan niemand anders, geldt voor iedereen.
- Er wordt alleen gelezen wat je Machine al heeft. Slack, WhatsApp of een andere dienst wordt hiervoor niets gevraagd.
- Wat je aan één klant hebt verteld, blijft van die klant, op de Graph-pagina van die klant. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, per e-mail of in een privébericht. Groepschats en Slack-kanalen maken nooit een regel voor iedereen. Meerdere mensen bij één klant tellen nog steeds als één klant. Een deal voor één klant blijft van die klant, ook als je er een collega over hebt verteld. Uit andere groepschats wordt alleen informatie over één persoon bewaard, bijvoorbeeld wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwste bericht. Wat daardoor wordt vervangen, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** kun je dit **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuwers.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Eén regel die je twee keer hebt geschreven, in andere woorden of vanuit twee kanten, of in delen (een doel en de bijbehorende uitkomst), wordt maar één keer bewaard.
- Bij een notitie die anders alleen „hem” of „haar” zou zeggen, wordt op basis van je bericht duidelijk gemaakt om wie het gaat, of de notitie wordt weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond vrijhouden voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Een Persoonlijke notitie blijft buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit draait op de achtergrond nadat alles voor het eerst is bekeken. Het wacht zolang er een controle loopt of een to-do wordt klaargezet, houdt zich aan de limieten van je abonnement zoals ander achtergrondwerk en gebruikt per verwerkingsronde hooguit 8 kleine beurten. Met `history_notes: false` in het instellingenbestand zet je het uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling aanpassen door de kaart ervan te openen in **Koppelingen**, dan **Details** en vervolgens **Geschiedenis** te kiezen: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, wordt de verwerking hervat waar die was gebleven. Als je minder ver teruggaat, blijft staan wat al is binnengehaald. Op je eigen computer stel je dit met `history_days` in het instellingenbestand in voor elke koppeling (0 schakelt het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis binnen.

Met **Alle** wordt zo ver teruggegaan als de bron gegevens heeft, in hetzelfde rustige tempo, nadat nieuwe berichten zijn verwerkt en nadat de eerste één of twee jaar van elke andere koppeling zijn verwerkt. Een mailbox met 100.000 e-mails neemt ongeveer anderhalve dag in beslag en 0,3 tot 1,5 GB schijfruimte.

Berichten op LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag. Als de site tegenwerkt, wordt er een dag niets gelezen, zodat je account veilig blijft (`social_history_days`, 0 schakelt het uit).
