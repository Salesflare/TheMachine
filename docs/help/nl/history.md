---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mails, meetings, chats en Notion-pagina's, of alles, om te zoeken, lezen en je contacten te leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mails, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams op, of meer als je daarvoor kiest (zie Hoe ver terug, hieronder). Je kunt ze zoeken, ook op betekenis. Threads tonen ze en de [Agenda](calendar.md) toont eerdere meetings.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat wordt toegevoegd aan je Graph

Je [Graph](graph.md) houdt bij hoe goed je mensen kent, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zelf zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. Antwoorden van Fleet op de vraag 'wie kent iemand' zijn gebaseerd op werkaccounts, met dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

De informatie over ongeveer de afgelopen 13 maanden wordt meegeteld. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat er nooit mee gebeurt

Er wordt nooit een to-do of belofte van gemaakt, het telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft privé, net als persoonlijke e-mail.

E-mail van meer dan een maand oud die pas nu binnenkomt, telt ook als geschiedenis. Bijvoorbeeld oude berichten die je archiveert of naar een andere map verplaatst. To-do's die eerder op basis van zulke e-mail zijn gemaakt en waar je niets mee hebt gedaan, worden één keer afgesloten als Niet nodig. Je kunt dit een dag lang ongedaan maken met **Ongedaan maken**.

Naast Zoeken op betekenis leest je AI-model de geschiedenis op slechts vier momenten:

- wat een zoekopdracht oplevert, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- e-mail die je zelf hebt geschreven, om te leren hoe je werkt (zie Notities uit je eigen berichten, hieronder)

## Wanneer wordt de geschiedenis opgehaald

Dit begint nadat je berichten voor het eerst zijn opgehaald. Voor elke koppeling begint het pas als de eerste week is opgehaald, ook als je de koppeling later toevoegt. Het gebeurt langzaam op de achtergrond en wordt onderbroken zolang er een controle of synchronisatie loopt, wanneer een dienst vraagt om het rustiger aan te doen of wanneer je Machine bijna geen ruimte meer heeft. Nieuwe berichten krijgen altijd voorrang.

Zodra de geschiedenis van een mailbox is opgehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook onder [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en wordt om dezelfde redenen onderbroken.

De bestaande toegangsrechten van elke koppeling worden gebruikt. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn opgehaald, leest je Machine één keer de e-mail die je zelf hebt geschreven. Zo bewaart hij inzichten over hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan ziet en wat je doet.

Het wordt getest om ook Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere berichten te lezen, en ongeveer één keer per dag te verwerken wat je schrijft. Met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**. Bij elk inzicht staat waar en wanneer je het hebt geschreven, samen met je eigen woorden. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderd inzicht komt nooit terug, ook niet als je hetzelfde nog eens zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders vroeg, zegt niets over hoe jij werkt. Reacties, citaten en doorgestuurde berichten tellen ook niet mee.
- Alleen blijvende informatie wordt bewaard. 'Ik neem nooit voor 10 uur telefoontjes aan' wordt bewaard, 'stuur het morgen' niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je aan je eigen collega's hebt verteld, en aan niemand anders, geldt voor iedereen.
- Wat je over jezelf, je product of je thuis vertelt, wordt bewaard als informatie over jou, bij 'Wat ik heb geleerd', nooit onder de persoon aan wie je het vertelde. Op de pagina van die persoon staat alleen informatie over diegene, zoals diens prijs of bestelling, die je met naam over die persoon hebt genoemd.
- Je Machine leest wat hij al heeft. Hiervoor wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Wat je aan één klant hebt verteld, blijft van die klant op diens Graph-pagina. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, via e-mail of een direct bericht. Groepschats en Slack-kanalen leveren nooit een regel op die voor iedereen geldt. Meerdere mensen bij één klant gelden nog steeds als één klant. Een deal voor één klant blijft van die klant, ook als je er met een collega over hebt gesproken. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwere bericht. Wat het vervangt, verdwijnt uit 'Wat ik heb geleerd'. Onder **Wijzigingen** kun je dit met **Ongedaan maken** terugdraaien. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuws.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer in andere woorden of vanuit twee kanten hebt geschreven, of in delen (een doel en de streefwaarde), wordt maar één keer bewaard.
- Als een notitie anders alleen 'hem' of 'haar' zou zeggen, wordt duidelijk gemaakt over wie het gaat aan de hand van je bericht, of wordt de notitie weggelaten.
- Werk of privé wordt bepaald door de reden. Een avond die je vrijhoudt voor je koor is privé, ook als je dat aan een klant vertelde. Privénotities blijven buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond nadat je berichten voor het eerst zijn opgehaald. Het wacht zolang er een controle loopt of een to-do wordt klaargezet, houdt zich net als ander achtergrondwerk aan de limieten van je abonnement en gebruikt per verwerkingsronde hooguit 8 kleine beurten. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling aanpassen door de kaart ervan te openen in **Koppelingen**, daarna **Details**, en bij **Geschiedenis** te kiezen voor **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het ophalen verder vanaf waar het was gebleven. Als je minder ver teruggaat, blijft bewaard wat al is opgehaald. Op je eigen computer stelt `history_days` in het instellingenbestand dit in voor elke koppeling (0 schakelt het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

Met **Alle** wordt alles opgehaald wat de bron beschikbaar heeft, even langzaam en pas nadat nieuwe berichten zijn opgehaald en de eerste één of twee jaar van elke andere koppeling zijn verwerkt. Een mailbox met 100,000 e-mails duurt ongeveer anderhalve dag en gebruikt 0.3 tot 1.5 GB schijfruimte.

Berichten op LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag en een dag lang geen leesbeurten als de website tegenwerkt, zodat je account veilig blijft (`social_history_days`, 0 schakelt dit uit).
