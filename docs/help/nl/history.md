---
title: Geschiedenis
area: connections
summary: Standaard een jaar aan oudere e-mail, meetings, chats en Notion-pagina's, of alles, zodat je kunt zoeken, lezen en je mensen beter leert kennen. Nooit een to-do.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## Wat wordt bewaard

Je Machine haalt ongeveer een jaar aan oudere e-mail, meetings, [Notion](notion.md)-pagina's en berichten uit WhatsApp, Slack en Teams op, of meer als je daarvoor kiest (zie Hoe ver terug, hieronder). Je kunt erin zoeken, ook op betekenis. Threads laten ze zien en de [Agenda](calendar.md) toont eerdere meetings.

Bij elke koppeling in **Koppelingen** staat hoe ver terug die gaat, bijvoorbeeld **Geschiedenis: vanaf** november 2025.

## Wat dit aan je Graph toevoegt

Je [Graph](graph.md) houdt dit bij: hoe goed je mensen kent, wanneer je voor het laatst met ze hebt gesproken, wie wie kent en wie de mensen en organisaties zelf zijn. Je ziet dit ook op de tijdlijn van een persoon of organisatie, zodat het laatste contact er altijd bij staat. Antwoorden van je Fleet op de vraag wie iemand kent, gebruiken deze gegevens van werkaccounts. Hiervoor gelden dezelfde [deelregels](sharing-rules.md) als voor nieuwe e-mail.

Het telt ongeveer de laatste 13 maanden mee. Oudere geschiedenis kun je doorzoeken en lezen.

## Wat dit nooit doet

Er wordt nooit een to-do of belofte van gemaakt. Het telt nooit als nieuw, start nooit een controle en wordt nooit aan een project toegevoegd. Persoonlijke geschiedenis blijft persoonlijk, net als persoonlijke e-mail.

E-mail van meer dan een maand oud die nu pas binnenkomt, telt ook als geschiedenis. Bijvoorbeeld oude berichten die je archiveert of naar een andere map verplaatst.

Behalve bij Zoeken op betekenis leest je AI-model dit alleen op vier plekken:

- wat een zoekopdracht vindt, bijvoorbeeld voor een vraag die je stelt of een to-do waar aan gewerkt wordt
- e-mail met boekingsgegevens, voor [reizen en evenementen](calendar.md#trips-and-events)
- een [meetingbriefing](calendar.md#ready-for-your-meetings): aantekeningen van eerdere meetings en een paar oudere berichten van de mensen die je ontmoet
- de e-mail die je zelf hebt geschreven, om te leren hoe je werkt (zie Inzichten uit je eigen berichten hieronder)

## Wanneer dit gebeurt

Het begint nadat je berichten voor het eerst zijn bekeken. Per koppeling begint het pas als de eerste week aan berichten is binnengekomen. Dit geldt ook voor koppelingen die je later toevoegt. Het gebeurt langzaam op de achtergrond en pauzeert tijdens een controle of synchronisatie, als een dienst vraagt om het rustiger aan te doen of als je Machine bijna geen ruimte meer heeft. Nieuwe berichten gaan altijd voor.

Zodra de geschiedenis van een mailbox binnen is, leest je Machine de bewaarde e-mail nog een keer voor boekings- en ticketgegevens. Zo verschijnen ook oudere boekingen bij [reizen en evenementen](calendar.md#trips-and-events). Dit gebeurt net zo langzaam en pauzeert om dezelfde redenen.

Het gebruikt de toegang die elke koppeling al heeft. Je hoeft niets nieuws goed te keuren.

## Inzichten uit je eigen berichten

Zodra de geschiedenis en nieuwe berichten van een Gmail-mailbox binnen zijn, leest je Machine één keer de e-mail die je zelf hebt geschreven en onthoudt het hoe je werkt: je tarieven en voorwaarden, hoe je dingen graag gedaan hebt en wat je afhandelt.

Het lezen van Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- en andere berichten, en van wat je schrijft zodra het binnenkomt, ongeveer één keer per dag, wordt uitgeprobeerd: met `history_notes_channels` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je dit aan.

Je vindt ze onder **Leren**, bij **Wat ik heb geleerd**. Bij elk inzicht staat waar en wanneer je het schreef, samen met je eigen woorden. Je kunt elk inzicht **Bewerken** of **Verwijderen**. Een verwijderd inzicht komt nooit terug, ook niet als je het opnieuw zegt.

- Alleen je eigen woorden tellen mee. Wat iemand anders vroeg, zegt niet hoe jij werkt. Een reactie, citaat of doorgestuurd bericht telt ook niet mee.
- Alleen wat blijft gelden: 'Ik neem nooit vóór 10 uur telefoontjes aan' wordt bewaard, 'stuur het morgen' niet.
- Wat je aan één klant hebt verteld, blijft bij die klant. Alleen wat je uitsluitend aan je eigen collega's hebt verteld, geldt voor iedereen.
- Wat je over jezelf, je product of je huis zegt, wordt van jou bewaard, onder Wat ik heb geleerd, nooit onder de persoon tegen wie je het zei. Op hun pagina staat alleen wat over hen gaat, zoals hun prijs of bestelling, en wat met naam over hen is gezegd.
- Het leest wat je Machine al heeft. Er wordt niets opgevraagd bij Slack, WhatsApp of een andere dienst.
- Wat je aan één klant hebt verteld, blijft bij die klant, op diens Graph-pagina. Het geldt alleen voor iedereen als je het uitsluitend aan je eigen collega's hebt verteld, via e-mail of een direct bericht. Groepschats en Slack-kanalen leveren nooit een regel voor iedereen op. Meerdere mensen bij één klant zijn nog steeds één klant. Een deal voor één klant blijft ook van die klant als je er een collega over hebt verteld. Uit andere groepschats wordt alleen bewaard wat over één persoon gaat, zoals wie een taak uitvoert.
- Als een nieuwer bericht van jou iets verandert, geldt het nieuwere bericht. Wat het vervangt, verdwijnt uit Wat ik heb geleerd. Onder **Wijzigingen** kun je dit **Ongedaan maken**. Een ouder bericht dat later binnenkomt, vervangt nooit iets nieuws.
- Elke koppeling wordt apart verwerkt, in elke taal waarin je schrijft.
- Eén regel die je twee keer zegt, met andere woorden of vanuit twee kanten, of in delen (een doel en de streefwaarde), wordt maar één keer bewaard.
- Een notitie die alleen 'hem' of 'haar' zou zeggen, noemt de persoon op basis van je bericht of wordt weggelaten.
- Werk of Persoonlijk wordt bepaald door de reden. Een avond die je vrijhoudt voor je koor is Persoonlijk, ook als je dit aan een klant hebt verteld. Een persoonlijke notitie blijft buiten je werk.
- Nooit een to-do, belofte of antwoord. Wat voorbij is, blijft voorbij.

Dit gebeurt op de achtergrond na de eerste keer dat je berichten zijn bekeken. Het wacht als er een controle loopt of een to-do wordt klaargezet, houdt zich aan de limieten van je abonnement zoals ander achtergrondwerk en gebruikt per keer maximaal 8 korte beurten. Met `history_notes: false` in het instellingenbestand zet je dit uit.

## Hoe ver terug

Ongeveer een jaar. Je kunt dit per koppeling wijzigen: open de kaart ervan in **Koppelingen**, tik op **Details** en kies **Geschiedenis**: **Uit**, **1 jaar**, **2 jaar** of **Alle**. Als je verder teruggaat, gaat het verder vanaf waar het gebleven was. Als je minder ver teruggaat, blijft alles bewaard wat al is binnengekomen. Op je eigen computer stel je met `history_days` in het instellingenbestand de periode voor alle koppelingen in (0 schakelt dit uit, of `"all"`). Telegram en andere bronnen halen geen oudere geschiedenis op.

Met **Alle** wordt zo ver teruggegaan als de bron toelaat, in hetzelfde trage tempo, na nieuwe berichten en nadat de eerste één of twee jaar van elke andere koppeling zijn binnengekomen. Het duurt ongeveer anderhalve dag om een mailbox met 100.000 e-mails te verwerken. Dit neemt 0,3 tot 1,5 GB schijfruimte in beslag.

Berichten van LinkedIn en X gaan 90 dagen terug en worden heel langzaam gelezen: een paar kleine leesbeurten per uur, alleen overdag. Als de site tegenwerkt, wordt er een dag lang niets gelezen, zodat je account veilig blijft (`social_history_days`, 0 schakelt dit uit).
