---
title: Geschiedenis
area: connections
summary: Ongeveer een jaar aan oudere e-mail, meetings en WhatsApp-, Slack- en Teams-berichten om te doorzoeken, lezen en meer over je contacten te weten te komen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings en WhatsApp-, Slack- en Teams-berichten binnen. Je vindt ze met Zoeken, ook op betekenis. Gesprekken tonen ze en de [Agenda](calendar.md) toont meetings uit het verleden.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat het toevoegt aan je Graph

Je [Graph](graph.md) houdt dit bij: hoe goed je mensen kent, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zelf zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van je Fleet op ‘wie kent iemand’ gebruiken dit uit werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

## Wat het nooit doet

Het maakt nooit een to-do of belofte, telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

Buiten Zoeken op betekenis leest je AI-model dit op slechts vier momenten:

- wat een zoekopdracht vindt, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- één keer per mailbox de e-mail die je zelf hebt geschreven, om te leren hoe je werkt (zie Notities uit je oudere e-mail hieronder)

## Wanneer het wordt uitgevoerd

Het begint nadat je berichten voor het eerst zijn bekeken. Voor elke koppeling begint het pas nadat de eerste week is verstreken, ook als je die later toevoegt. Het wordt langzaam op de achtergrond uitgevoerd en pauzeert tijdens een controle of synchronisatie, wanneer een dienst vraagt om het rustiger aan te doen of wanneer je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is binnengehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je oudere e-mail

Zodra de geschiedenis en nieuwe e-mail van een mailbox zijn binnengehaald, leest je Machine één keer de e-mail die je zelf hebt geschreven. Het onthoudt hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag geregeld ziet en waar je je mee bezighoudt. Je vindt deze notities onder **Leren**, **Wat ik heb geleerd**, elk met de dag waarop je het schreef en je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niet hoe jij werkt.
- Iets wat je één klant hebt verteld, blijft van die klant op diens Graph-pagina, tenzij uit je woorden blijkt dat dit is hoe je voor iedereen werkt of tenzij je het alleen aan je eigen collega's hebt verteld. Meerdere mensen bij één klant tellen nog steeds als één klant. Een afspraak voor één klant blijft van die klant, ook als je die aan een collega hebt verteld.
- Als een nieuwere e-mail van jou iets verandert, geldt de nieuwere versie.
- Elke mailbox wordt afzonderlijk verwerkt, in elke taal waarin je schrijft.
- Eén regel die je twee keer hebt geschreven, in andere woorden of vanuit twee kanten, of in delen (een doel en de bijbehorende streefwaarde), wordt maar één keer bewaard.
- Als een notitie alleen ‘hem’ of ‘haar’ zou zeggen, wordt op basis van je bericht duidelijk gemaakt om wie het gaat, of wordt die informatie weggelaten.
- Werk of Persoonlijk hangt af van de reden: een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Een persoonlijke notitie blijft buiten werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Het wordt op de achtergrond uitgevoerd nadat je berichten voor het eerst zijn bekeken. Net als ander werk op de achtergrond houdt het rekening met de limieten van je abonnement en gebruikt het maximaal 8 kleine verwerkingsrondes per mailbox. Met `history_notes: false` in het instellingenbestand schakel je dit uit.

## Hoe ver terug

Ongeveer een jaar. Op je eigen computer kun je dit aanpassen met `history_days` in het instellingenbestand (0 schakelt het uit, maximaal 730). Telegram en andere bronnen halen geen oudere geschiedenis binnen.

Berichten van LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesacties per uur, alleen overdag en een dag lang helemaal niet als de site tegenwerkt. Zo blijft je account veilig (`social_history_days`, 0 schakelt dit uit).
