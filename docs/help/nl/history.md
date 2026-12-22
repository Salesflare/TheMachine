---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mail, meetings, chats en Notion-pagina's, of alles ervan. Zo kun je zoeken, lezen en meer over mensen te weten komen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en WhatsApp-, Slack- en Teams-berichten op, of meer als je daarvoor kiest (zie Hoe ver terug hieronder). Je kunt erin zoeken, ook op betekenis. Je threads tonen ze en de [Agenda](calendar.md) laat eerdere meetings zien.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat het aan je Graph toevoegt

Je [Graph](graph.md) houdt dit bij: hoe goed je mensen kent, wanneer je voor het laatst contact had, wie wie kent en de mensen en organisaties zelf. Je ziet het ook in de tijdlijn van een persoon of organisatie, zodat het laatste contact altijd zichtbaar is. De antwoorden van je Fleet op de vraag wie iemand kent, gebruiken gegevens van werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

Het houdt ongeveer de laatste 13 maanden bij. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat het nooit doet

Geschiedenis op zichzelf maakt nooit een to-do of belofte aan, telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

Een bericht van meer dan een maand oud dat pas nu opduikt, telt ook als geschiedenis. Bijvoorbeeld oude e-mail die je archiveert of naar een andere map verplaatst. To-do's die eerder op basis van zulke e-mail zijn gemaakt en waar je niets mee hebt gedaan, worden eenmalig afgesloten als Niet nodig. Je kunt dit één dag ongedaan maken.

Behalve bij Zoeken op betekenis leest je AI-model de geschiedenis op deze plekken:

- in zoekresultaten, bijvoorbeeld voor een vraag die je stelt of een to-do waaraan wordt gewerkt
- in e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en enkele oudere berichten van de mensen die je ontmoet
- in berichten die je zelf hebt geschreven, om te leren hoe je werkt, inclusief blijvende beslissingen, de redenen ervoor, alternatieven en aannames die je hebt genoemd
- als je **Wat is er veranderd?** toevoegt in [Routines](routines.md), in oudere e-mail- en chatberichten die overeenkomen met nieuwe berichten aan dezelfde kant, Werk of Persoonlijk

## Wanneer het wordt uitgevoerd

Het begint nadat de eerste controle van je berichten klaar is. Voor elke koppeling begint het pas als de eerste week is ingelezen, ook als je de koppeling later toevoegt. Het draait langzaam op de achtergrond en pauzeert tijdens een controle of synchronisatie, wanneer een dienst vraagt om het rustiger aan te doen, of wanneer je Machine weinig ruimte heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox is ingelezen, leest je Machine de bewaarde e-mail nog een keer om boekings- en ticketgegevens te vinden. Zo verschijnen ook oudere boekingen bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt even langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Na een periode offline

Als een koppeling langer dan een week niet kon worden gelezen, bijvoorbeeld omdat een computer tijdens de feestdagen uit stond, wordt eerst de laatste week ingelezen. Daarna leest je Machine verder terug tot het punt waar het was gebleven, tot maximaal 90 dagen, beetje bij beetje. Berichten van minder dan een maand oud kunnen nog een to-do worden. Oudere berichten worden als geschiedenis bewaard.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox zijn ingelezen, leest je Machine één keer de e-mail die je zelf hebt geschreven. Zo onthoudt hij hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan hebt en wat je zelf afhandelt.

Het lezen van Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere berichten, plus wat je zelf schrijft terwijl het binnenkomt, ongeveer één keer per dag, wordt uitgeprobeerd: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**. Bij elke notitie staat waar en wanneer je die schreef, met je eigen woorden. Je kunt notities **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug, ook niet als je het opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders vroeg, zegt niet hoe jij werkt. Dat geldt ook voor een reactie, citaat of doorgestuurd bericht.
- Alleen wat blijvend is: "Ik neem nooit telefoontjes aan vóór 10 uur" wordt bewaard, "stuur het morgen" niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je aan je eigen collega's hebt verteld en aan niemand anders, geldt voor iedereen.
- Wat je over jezelf, je product of je huis zegt, wordt als jouw informatie bewaard onder Wat ik heb geleerd, nooit bij de persoon tegen wie je het zei. Op de pagina van die persoon staat alleen informatie over die persoon, zoals diens prijs of bestelling, die je met naam over die persoon hebt genoemd.
- Het leest wat je Machine al heeft. Er wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Wat je aan één klant hebt verteld, blijft van die klant en staat op diens Graph-pagina. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, per e-mail of in een direct bericht. Groepschats en Slack-kanalen leveren nooit een regel voor iedereen op. Meerdere mensen bij één klant zijn nog steeds één klant. Een deal voor één klant blijft van die klant, ook als je er met een collega over hebt gesproken. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwste bericht. Wat daardoor wordt vervangen, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** kun je dit **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuwers.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Eén regel die je twee keer in andere woorden of vanuit twee kanten hebt geschreven, of in delen (een doel en de bijbehorende streefwaarde), wordt maar één keer bewaard.
- Als een notitie alleen "hem" of "haar" zou zeggen, wordt op basis van je bericht duidelijk gemaakt over wie het gaat, of wordt de notitie weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden: een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dat aan een klant hebt verteld. Een persoonlijke notitie blijft buiten Werk.
- Het wordt nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond na de eerste controle. Het wacht tot een controle klaar is of een to-do wordt voorbereid, houdt zich net als ander achtergrondwerk aan de limieten van je abonnement en gebruikt maximaal 8 korte beurten per ronde. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Wil je dit voor één koppeling aanpassen, open dan de kaart ervan in **Koppelingen**, kies **Details** en daarna **Geschiedenis**: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder terug wilt, gaat het verder vanaf het punt waar het was gestopt. Als je minder ver terug wilt, blijven de al ingelezen gegevens bewaard. Op je eigen computer stel je dit met `history_days` in het instellingenbestand in voor alle koppelingen (0 zet het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

**Alle** gaat zo ver terug als de bron toelaat, in hetzelfde langzame tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn ingelezen. Een mailbox met 100,000 e-mails neemt ongeveer anderhalve dag in beslag en 0.3 tot 1.5 GB schijfruimte.

LinkedIn- en X-berichten gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag, en een dag lang helemaal niet als de site tegenwerkt. Zo blijft je account veilig (`social_history_days`, 0 zet het uit).
