---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mail, meetings, chats en Notion-pagina's, of alles, om te doorzoeken, lezen en meer over je contacten te weten te komen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mails, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams op, of meer als je dat kiest (zie Hoe ver terug, hieronder). Je kunt ze doorzoeken, ook op betekenis, terugvinden in threads en eerdere meetings bekijken in de [Agenda](calendar.md).

Bij elke koppeling in **Koppelingen** staat hoe ver die teruggaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat het toevoegt aan je Graph

Je [Graph](graph.md) houdt bij hoe goed je mensen kent, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zelf zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd te zien is. Antwoorden van je Fleet op de vraag wie iemand kent, gebruiken dit uit werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

Het telt ongeveer de laatste 13 maanden mee. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat het nooit doet

Geschiedenis alleen maakt nooit een to-do of belofte aan, telt nooit als nieuw, start nooit een controle en voegt nooit iets toe aan een project. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

E-mail van langer dan een maand geleden die pas nu binnenkomt, telt ook als geschiedenis. Dat geldt bijvoorbeeld voor oude berichten die je archiveert of naar een andere map verplaatst. To-do's die eerder uit zulke e-mail zijn gemaakt en waaraan je niets hebt gedaan, worden één keer gesloten als Niet nodig. Je kunt ze een dag lang ongedaan maken.

Buiten Zoeken op betekenis leest je AI-model deze berichten op de volgende plekken:

- in zoekresultaten, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- in e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- in berichten die je zelf hebt geschreven, om te leren hoe je werkt, waaronder blijvende beslissingen, de redenen daarvoor, alternatieven en aannames die je hebt genoemd
- als je **Wat is er veranderd?** toevoegt in [Routines](routines.md), in oudere e-mails en chatberichten die overeenkomen met nieuwe berichten aan dezelfde kant, Werk of Persoonlijk

## Wanneer het wordt uitgevoerd

Het begint na de eerste scan van je berichten. Per koppeling begint het pas als de eerste week is opgehaald, ook als je de koppeling later toevoegt. Het wordt langzaam op de achtergrond uitgevoerd en pauzeert tijdens een controle of synchronisatie, wanneer een dienst vraagt om het rustiger aan te doen of wanneer je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is opgehaald, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen oudere boekingen ook bij [reizen en evenementen](calendar.md#trips-and-events). Dit gaat net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn opgehaald, leest je Machine één keer de e-mail die je zelf hebt geschreven en onthoudt het hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan ziet en wat je zelf afhandelt.

Het is mogelijk om ook Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere e-mailberichten te lezen, en ongeveer één keer per dag te verwerken wat je schrijft zodra het binnenkomt. Dit wordt momenteel getest: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je het aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**, met bij elk inzicht waar en wanneer je het hebt geschreven en je eigen woorden. Je kunt elk inzicht **Bewerken** of **Verwijderen**. Een verwijderd inzicht komt nooit terug, ook niet als je het opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niets over hoe jij werkt. Dat geldt ook voor een reactie, citaat of doorgestuurd bericht.
- Alleen blijvende informatie: "Ik neem nooit voor 10 uur telefoontjes aan" wordt bewaard, "stuur het morgen" niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je aan je eigen collega's hebt verteld, en aan niemand anders, geldt voor iedereen.
- Wat je over jezelf, je product of je thuis vertelt, wordt bewaard als informatie over jou, onder Wat ik heb geleerd, nooit onder de persoon aan wie je het vertelde. Op diens pagina staat alleen informatie over die persoon, zoals diens prijs of bestelling, die met naam over die persoon is genoemd.
- Het leest wat je Machine al heeft. Hiervoor wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Iets wat je aan één klant hebt verteld, blijft van die klant, op de Graph-pagina van die klant. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, via e-mail of een direct bericht. Groepschats en Slack-kanalen leveren nooit regels voor iedereen op. Meerdere mensen bij één klant gelden nog steeds als één klant. Een deal voor één klant blijft van die klant, ook als je er een collega over hebt verteld. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwere bericht. Wat het vervangt, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** kun je het **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuwers.
- Elke koppeling wordt afzonderlijk verwerkt, in elke taal waarin je schrijft.
- Een regel die je twee keer in andere woorden of vanuit twee kanten hebt geschreven, of in delen (een doel en de bijbehorende streefwaarde), wordt één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt op basis van je bericht duidelijk gemaakt over wie het gaat, of wordt de notitie weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond vrijhouden voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Een persoonlijke notitie wordt niet bij werk getoond.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Het wordt op de achtergrond uitgevoerd na de eerste scan, wacht wanneer er een controle loopt of een to-do wordt voorbereid, houdt zich aan de limieten van je abonnement zoals ander achtergrondwerk en gebruikt per verwerking maximaal 8 korte beurten. Met `history_notes: false` in het instellingenbestand zet je het uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit voor één koppeling wijzigen door de bijbehorende kaart te openen in **Koppelingen** en daarna **Details** en **Geschiedenis** te kiezen: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Een grotere periode wordt opgehaald vanaf het punt waar het was gestopt. Bij een kleinere periode blijft staan wat al is opgehaald. Op je eigen computer stel je dit met `history_days` in het instellingenbestand in voor alle koppelingen (0 schakelt het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

**Alle** gaat zo ver terug als de bron toestaat, in hetzelfde langzame tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn opgehaald. Een mailbox met 100,000 e-mails duurt ongeveer anderhalve dag en neemt 0.3 tot 1.5 GB schijfruimte in beslag.

Berichten op LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine uitleesacties per uur, alleen overdag, en een dag lang geen uitleesacties als de site zich verzet, zodat je account veilig blijft (`social_history_days`, 0 schakelt dit uit).
