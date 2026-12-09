---
title: Geschiedenis
area: connections
summary: Standaard ongeveer een jaar aan oudere e-mail, meetings, chats en Notion-pagina's, of alles. Doorzoek en lees ze om je mensen beter te leren kennen. Het wordt nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams binnen, of meer als je daarvoor kiest (zie Hoe ver terug hieronder). Je kunt ze doorzoeken, ook op betekenis. Threads tonen ze ook en in de [Agenda](calendar.md) vind je eerdere meetings.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, zoals **Geschiedenis: terug tot** november 2025.

## Wat er aan je Graph wordt toegevoegd

Je [Graph](graph.md) houdt bij hoe goed je mensen kent, wanneer je ze voor het laatst sprak, wie wie kent en wie de mensen en organisaties zelf zijn. Je ziet die informatie ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van je Fleet op vragen over wie iemand kent, zijn gebaseerd op werkaccounts en volgen dezelfde [deelregels](sharing-rules.md) als nieuwe e-mail.

De gegevens tellen mee voor ongeveer de afgelopen 13 maanden. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat er nooit mee gebeurt

Er wordt nooit een to-do of belofte van gemaakt, het wordt nooit als nieuw geteld, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

Afgezien van zoeken op betekenis leest je AI-model de geschiedenis maar op vier momenten:

- als zoekresultaat, bijvoorbeeld bij een vraag die je stelt of een to-do waar aan wordt gewerkt
- bij e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- voor een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- één keer per mailbox: de e-mail die je zelf hebt geschreven, om te leren hoe je werkt (zie Notities uit je oudere e-mail hieronder)

## Wanneer dit gebeurt

Het begint nadat je berichten voor het eerst zijn bekeken. Voor elke koppeling begint het pas nadat de eerste week is verstreken, ook als je de koppeling later toevoegt. Het gebeurt langzaam op de achtergrond en wordt gepauzeerd als er een controle of synchronisatie loopt, als een dienst vraagt om het rustiger aan te doen of als je Machine weinig ruimte heeft. Nieuwe berichten krijgen altijd voorrang.

Zodra de geschiedenis van een mailbox is binnengehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt even langzaam en wordt om dezelfde redenen gepauzeerd.

Er wordt gebruikgemaakt van de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je oudere e-mail

Zodra de geschiedenis en nieuwe e-mail van een mailbox zijn binnengehaald, leest je Machine één keer de e-mail die je zelf hebt geschreven. Hij bewaart hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag aanpakt en waar je je mee bezighoudt. Je vindt ze onder **Leren**, bij **Wat ik heb geleerd**, elk met de datum waarop je het schreef en je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderde notitie komt niet terug.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niets over hoe jij werkt.
- Iets wat je één klant hebt verteld, blijft bij die klant op diens Graph-pagina, tenzij uit je tekst blijkt dat het voor iedereen geldt of je het alleen aan je eigen collega's hebt verteld. Meerdere mensen bij één klant gelden nog steeds als één klant. Een deal voor één klant blijft ook bij die klant als je er een collega over hebt verteld.
- Als een nieuwere e-mail van jou iets verandert, geldt de nieuwere versie.
- Elke mailbox wordt afzonderlijk verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer hebt geschreven, in andere woorden of vanuit twee kanten, of in delen (een doel en de streefwaarde), wordt één keer bewaard.
- Als een notitie alleen maar "hem" of "haar" zou zeggen, wordt op basis van je bericht duidelijk gemaakt om wie het gaat, of wordt die persoon weggelaten.
- Of iets Werk of Persoonlijk is, hangt af van waarom het zo is. Een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Een persoonlijke notitie blijft buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond nadat je berichten voor het eerst zijn bekeken. Net als ander achtergrondwerk houdt het rekening met de limieten van je abonnement en gebruikt het per mailbox maximaal 8 korte beurten. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling wijzigen door de kaart ervan te openen in **Koppelingen**, daarna **Details**, en bij **Geschiedenis** te kiezen uit **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, wordt het ophalen hervat vanaf waar het was gebleven. Als je minder ver teruggaat, blijft bewaard wat al is binnengehaald. Op je eigen computer bepaalt `history_days` in het instellingenbestand dit voor alle koppelingen (0 schakelt het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis binnen.

**Alle** gaat zo ver terug als de bron gegevens heeft, in hetzelfde trage tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn verwerkt. Een mailbox met 100,000 e-mails duurt ongeveer anderhalve dag en neemt 0.3 tot 1.5 GB schijfruimte in.

Berichten op LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesacties per uur, alleen overdag. Als de site tegenwerkt, worden er een dag lang geen berichten gelezen, zodat je account veilig blijft (`social_history_days`, met 0 schakel je dit uit).
