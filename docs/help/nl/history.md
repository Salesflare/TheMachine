---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mail, meetings, chats en Notion-pagina’s, of alles, om te doorzoeken, lezen en je mensen te leren kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina’s en berichten uit WhatsApp, Slack en Teams op, of meer als je daarvoor kiest (zie Hoe ver terug hieronder). Je kunt ze doorzoeken, ook op betekenis, terugzien in gesprekken en eerdere meetings bekijken in de [Agenda](calendar.md).

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: terug tot** november 2025.

## Wat er aan je Graph wordt toegevoegd

Je [Graph](graph.md) houdt bij hoe dicht je bij mensen staat, wanneer je voor het laatst contact had, wie wie kent en wie de mensen en organisaties zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact er altijd bij staat. De antwoorden van je Fleet op ‘wie kent wie’ gebruiken dit uit werkaccounts, volgens dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

De gegevens tellen ongeveer 13 maanden terug. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat er nooit mee gebeurt

Geschiedenis alleen maakt nooit een to-do of belofte aan, telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

Een bericht van meer dan een maand oud dat pas nu verschijnt, telt ook als geschiedenis. Bijvoorbeeld oude e-mail die je archiveert of naar een andere map verplaatst. To-do’s die eerder op basis van zulke e-mail zijn gemaakt en waar je niets mee hebt gedaan, worden één keer gesloten als Niet nodig. Je kunt dit een dag lang ongedaan maken.

Behalve bij Zoeken op betekenis leest je AI-model de geschiedenis op deze plekken:

- in zoekresultaten, bijvoorbeeld bij een vraag die je stelt of een to-do waaraan wordt gewerkt
- in e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- in een [meetingbriefing](calendar.md#ready-for-your-meetings): notities van eerdere meetings en een paar oudere berichten met de mensen die je ontmoet
- in berichten die je zelf hebt geschreven, om te leren hoe je werkt, waaronder blijvende beslissingen, de redenen ervoor en de alternatieven en aannames die je noemde
- als je **Wat is er veranderd?** toevoegt aan [Routines](routines.md), in oudere e-mail- en chatberichten die overeenkomen met nieuwe berichten aan dezelfde kant, Werk of Persoonlijk

## Wanneer het gebeurt

Het begint nadat de eerste berichten zijn bekeken. Per koppeling start het pas als de eerste week is binnengehaald, ook als je de koppeling later toevoegt. Het gebeurt langzaam op de achtergrond en wordt gepauzeerd terwijl er een controle of synchronisatie loopt, als een dienst vraagt om het rustiger aan te doen of als je Machine weinig ruimte heeft. Nieuwe berichten krijgen altijd voorrang.

Zodra de geschiedenis van een mailbox binnen is, leest je Machine de bewaarde e-mail nog een keer voor boekings- en ticketgegevens. Zo verschijnen ook oudere boekingen bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en wordt om dezelfde redenen gepauzeerd.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Na een periode offline

Als een koppeling langer dan een week niet kon worden gelezen, bijvoorbeeld omdat een computer tijdens de feestdagen uit stond, wordt eerst de laatste week binnengehaald. Daarna leest je Machine verder vanaf het punt waar hij was gebleven, tot maximaal 90 dagen terug, beetje bij beetje. Berichten van minder dan een maand oud kunnen nog een to-do worden; oudere berichten worden als geschiedenis bewaard.

## Notities uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox binnen zijn, leest je Machine één keer de e-mail die je zelf hebt geschreven. Hij bewaart hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan ziet en wat je afhandelt.

Het lezen van berichten uit Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X en andere e-mail, en van wat je schrijft zodra het binnenkomt, ongeveer één keer per dag, wordt getest: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, **Wat ik heb geleerd**. Bij elke notitie staat waar en wanneer je die hebt geschreven en wat je zelf hebt gezegd. Je kunt ze **Bewerken** of **Verwijderen**. Een verwijderde notitie komt nooit terug, ook niet als je hetzelfde opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders heeft gevraagd, zegt niet hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen blijvende informatie wordt bewaard. ‘Ik neem nooit vóór 10 uur telefoontjes aan’ wordt bewaard, ‘stuur het morgen’ niet.
- Wat je één klant vertelt, blijft bij die klant. Alleen wat je uitsluitend aan je eigen collega’s hebt verteld, geldt voor iedereen.
- Wat je over jezelf, je product of je huis zegt, wordt als jouw informatie bewaard in Wat ik heb geleerd, nooit onder de persoon tegen wie je het zei. Op hun pagina staat alleen informatie over hen, zoals hun prijs of bestelling, die je bij naam over hen hebt gezegd.
- Je Machine leest wat hij al heeft. Hiervoor wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Wat je één klant hebt verteld, blijft op de Graph-pagina van die klant staan. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega’s hebt verteld, via e-mail of een rechtstreeks bericht. Groepschats en Slack-kanalen leveren nooit een regel voor iedereen op. Meerdere mensen bij één klant gelden nog steeds als één klant. Een deal voor één klant blijft van die klant, ook als je die aan een collega hebt verteld. Uit andere groepschats wordt alleen informatie over één persoon bewaard, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwere bericht. Wat het vervangt, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** kun je dit **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuws.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Eén regel die je twee keer zegt, in andere woorden of vanuit twee kanten, of in delen (een doel en de bijbehorende target), wordt maar één keer bewaard.
- Als een notitie anders alleen ‘hem’ of ‘haar’ zou zeggen, vermeldt je Machine op basis van je bericht om wie het gaat, of laat hij de notitie weg.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dit aan een klant hebt verteld. Persoonlijke notities blijven buiten je werk.
- Privézaken worden nooit bewaard: gezondheid, liefdesleven, geloof, politiek, salaris, spaargeld of schulden, wachtwoorden en codes, en wat in vertrouwen is verteld. Als zoiets eerder is bewaard, wordt het één keer verwijderd. **Wijzigingen** toont hoeveel notities zijn verwijderd. Met **Ongedaan maken** draai je dat terug.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond na de eerste controle. Het wacht zolang er een controle loopt of een to-do wordt klaargezet, houdt zich net als ander achtergrondwerk aan de limieten van je abonnement en gebruikt maximaal 9 korte beurten per verwerkingsronde. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je wijzigt dit voor één koppeling door de bijbehorende kaart in **Koppelingen** te openen, daarna **Details** te kiezen en bij **Geschiedenis** een optie te selecteren: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het ophalen verder vanaf waar het was gestopt. Als je minder ver teruggaat, blijven de al opgehaalde gegevens bewaard. Op je eigen computer stelt `history_days` in het instellingenbestand dit in voor alle koppelingen (0 zet het uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

Met **Alle** gaat het ophalen zo ver terug als de bron gegevens heeft, in hetzelfde trage tempo, nadat nieuwe berichten binnen zijn en nadat de eerste één of twee jaar van elke andere koppeling zijn opgehaald. Een mailbox met 100,000 e-mails duurt ongeveer anderhalve dag en neemt 0.3 tot 1.5 GB schijfruimte in.

Berichten van LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesacties per uur, alleen overdag, en een hele dag niet als de site tegenwerkt. Zo blijft je account veilig (`social_history_days`, 0 zet het uit).
