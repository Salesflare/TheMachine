---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere mail, meetings, chats en Notion-pagina's, of alles, om te zoeken, lezen en je contacten beter te leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams binnen, of meer als je dat kiest (zie Hoe ver terug, hieronder). Je kunt erin zoeken, ook op betekenis. Threads tonen ze ook, en de [Agenda](calendar.md) toont eerdere meetings.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat er aan je Graph wordt toegevoegd

Je [Graph](graph.md) houdt bij hoe goed je mensen kent, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zelf zijn. De tijdlijn van een persoon of organisatie toont deze informatie ook, zodat het laatste contact er altijd bij staat. Antwoorden van je Fleet op de vraag wie iemand kent, gebruiken dit uit zakelijke accounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe mail.

De informatie van ongeveer de laatste 13 maanden wordt meegeteld. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat er nooit mee gebeurt

Geschiedenis alleen maakt nooit een to-do of belofte aan, telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke mail.

Mail van meer dan een maand oud die pas nu tevoorschijn komt, telt ook als geschiedenis. Bijvoorbeeld oude berichten die je archiveert of naar een andere map verplaatst. To-do's die eerder op basis van zulke mail zijn gemaakt en waar je niets mee hebt gedaan, worden één keer gesloten als Niet nodig, met **Ongedaan maken** gedurende een dag.

Behalve bij zoeken op betekenis leest je AI-model deze informatie op de volgende plekken:

- in zoekresultaten, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- in mail met boekingsgegevens, voor [trips en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- in berichten die je zelf hebt geschreven, om te leren hoe je werkt, met onder meer blijvende beslissingen, de redenen daarvoor, alternatieven en aannames die je hebt genoemd
- als je **Wat is er veranderd?** toevoegt aan [Routines](routines.md), in oudere e-mail die overeenkomt met nieuwe mail in dezelfde mailbox

## Wanneer het gebeurt

Het begint nadat je berichten voor het eerst zijn bekeken. Per koppeling gebeurt dat pas nadat de eerste week is binnengehaald, ook voor koppelingen die je later toevoegt. Het draait langzaam op de achtergrond en pauzeert zolang er een controle of synchronisatie loopt, een dienst vraagt om het rustiger aan te doen of je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox binnen is, leest je Machine de mail die hij bewaart nog een keer, om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook onder [trips en evenementen](calendar.md#trips-and-events). Dit gaat net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox binnen zijn, leest je Machine één keer de mail die je zelf hebt geschreven. Hij bewaart hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag doet en wat je afhandelt.

Het lezen van Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere mail, plus wat je zelf schrijft zodra het binnenkomt, ongeveer één keer per dag, wordt uitgeprobeerd: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**. Bij elk inzicht staat waar en wanneer je het hebt geschreven, in je eigen woorden. Je kunt elk inzicht **Bewerken** of **Verwijderen**. Een verwijderd inzicht komt nooit terug, ook niet als je het opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niet hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen wat blijvend is: "Ik neem nooit telefoontjes aan vóór 10 uur" wordt bewaard, "stuur het morgen" niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je aan je eigen collega's hebt verteld, en aan niemand anders, geldt voor iedereen.
- Wat je over jezelf, je product of je thuis zegt, wordt bewaard als informatie over jou, onder wat ik heb geleerd, nooit bij de persoon aan wie je het vertelde. Op de pagina van die persoon staat alleen informatie over die persoon, zoals diens prijs of bestelling, die je bij naam over die persoon hebt genoemd.
- Je Machine leest wat hij al heeft. Hiervoor wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Iets wat je aan één klant hebt verteld, blijft van die klant op diens Graph-pagina. Het geldt voor iedereen alleen als je het uitsluitend aan je eigen collega's hebt verteld, per e-mail of in een direct bericht. Groepschats en Slack-kanalen maken nooit een regel voor iedereen. Meerdere mensen bij één klant tellen nog steeds als één klant. Een afspraak voor één klant blijft van die klant, ook als je die aan een collega hebt verteld. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, gaat het nieuwere bericht voor. Wat daardoor wordt vervangen, verdwijnt uit wat ik heb geleerd. Je kunt dit met **Ongedaan maken** terugdraaien onder **Wijzigingen**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuwers.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer zegt, in andere woorden of vanuit twee kanten, of in delen (een doel en de bijbehorende waarde), wordt één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt uit je bericht afgeleid om wie het gaat, of wordt die informatie weggelaten.
- Werk of Privé wordt bepaald door de reden. Een avond die je vrijhoudt voor je koor is Privé, ook als je dat aan een klant hebt verteld. Privé-informatie blijft buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond na de eerste controle. Het wacht zolang er een controle loopt of een to-do wordt klaargezet, houdt rekening met de limieten van je abonnement, net als ander achtergrondwerk, en gebruikt maximaal 8 korte beurten per verwerkingsronde. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit per koppeling aanpassen door de kaart ervan te openen in **Koppelingen**, dan **Details** te kiezen en vervolgens bij **Geschiedenis** te kiezen uit **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het verder vanaf waar het was gebleven. Als je minder ver teruggaat, blijft staan wat al is binnengehaald. Op je eigen computer bepaalt `history_days` in het instellingenbestand dit voor elke koppeling (0 zet het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis binnen.

Met **Alle** gaat het zo ver terug als de bron informatie heeft, in hetzelfde trage tempo, na nieuwe berichten en nadat de eerste één of twee jaar van alle andere koppelingen zijn binnengehaald. Voor een mailbox met 100,000 e-mails duurt dit ongeveer anderhalve dag en neemt het 0.3 tot 1.5 GB schijfruimte in.

Berichten uit LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesacties per uur, alleen overdag. Als de site tegenwerkt, gebeurt er een dag lang niets, zodat je account veilig blijft (`social_history_days`, 0 zet dit uit).
