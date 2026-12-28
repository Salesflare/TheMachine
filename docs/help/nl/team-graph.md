---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, zoals in een CRM. Wat wordt gedeeld, wat nooit en hoe je iets privé houdt.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 578b076d925bf7b5
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, net als in een gedeeld CRM. Dit is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze mail mag delen en medewerkers hierover heeft geïnformeerd. Iedereen ziet of delen is ingeschakeld.

Als iedereen een werkmail of werkagenda moet gebruiken, wordt delen ook ingeschakeld. Iedereen kiest daarna bij **Je koppelingen** wat er nog meer wordt gedeeld. De eerste keer dat een nieuwe teamgenoot iets deelt, gebeurt dat pas na een uur. Zo heeft diegene eerst de tijd om iets privé te houden.

## Je koppelingen

Bij **Wat gedeeld wordt** zie je onder **Je koppelingen** elke koppeling met een schakelaar. Werkaccounts op het domein van je Fleet staan standaard aan. Koppelingen op het domein van een ander bedrijf staan standaard uit en hebben het label ‘Ander bedrijf, niet gedeeld’. Dat geldt ook voor koppelingen van je eigen bedrijf als de Fleet van een klant is. Persoonlijke koppelingen worden nooit gedeeld. Als je een koppeling uitzet, wordt wat ermee gedeeld is teruggenomen.

Een agenda van iemand anders die je via je eigen login leest, staat onder de eigen naam als persoonlijk.

Binnen een ingeschakelde koppeling wordt elke thread nog steeds apart beoordeeld. De Slack van je eigen bedrijf telt alleen als communicatie met collega's. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke, alleen voor collega's bedoelde, gevoelige en geautomatiseerde threads worden niet gedeeld, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan voor iedereen **Werkmail** en **Werkagenda** op het domein van de Fleet verplicht stellen bij **Vereist door de Fleet**, nadat die heeft bevestigd dat het bedrijf de medewerkers hierover heeft geïnformeerd. Werkmail is eigendom van het bedrijf, net als in elk CRM. Bij verplichte koppelingen staat ‘Vereist door’ je Fleet. Je kunt ze niet uitzetten. Threads die je privé houdt, blijven privé.

## Wat met het team wordt gedeeld

- Threads met klanten: werkmail met mensen buiten je bedrijf, inclusief bijlagen. Als je mailbox een bijlage niet kan leveren, wordt de thread zonder bijlage gedeeld en staat erbij ‘niet beschikbaar’.
- Meetings met klanten: een korte regel in de Tijdlijn, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** jouw exemplaren. **Team** voegt toe wat teamgenoten met je hebben gedeeld. Exemplaren van hetzelfde bericht tellen maar één keer mee en jouw exemplaar behoudt de bijbehorende acties. Wijs naar **via … +3** of tik erop om alle teamgenoten te zien die dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de werkfoto van iemand: afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een foto uit Google-contacten, WhatsApp, Telegram of Facebook, en ook geen foto die je hebt gewijzigd of verwijderd.
- Op een Team-bord: de meetings, Zoom-notities, Intercom-gesprekken en chats van een project. Gevoelige items, zoals deals, en chats die alleen voor collega's zijn, blijven privé.
- Aantallen en datums voor de [teambriefing](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden wanneer een teamgenoot vraagt wie iemand kent of context bij een meeting wil. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Teaminzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Voordat je iemand schrijft

Als je een klant schrijft met wie een teamgenoot net contact had, staat er een korte melding boven het berichtveld, bijvoorbeeld ‘Ada heeft ze gisteren gemaild’. Je ziet die bij een antwoord in je [Inbox](inbox.md), een concept van een to-do en een [nieuwe e-mail](email-composer.md). Tik erop om te lezen wat je teamgenoot heeft gedeeld. De melding houdt je nooit tegen om je bericht te versturen.

De melding verschijnt als een teamgenoot als laatste van jullie de klant heeft gemaild of ontmoet, in de afgelopen 7 dagen en in een gesprek waaraan jij niet deelneemt. Zodra je de klant daarna zelf hebt gemaild of ontmoet, verdwijnt de melding.

Een meeting telt alleen mee als het hele team de meeting zelf kan lezen, bijvoorbeeld op een gedeeld bord, en je teamgenoot was uitgenodigd.

De melding gebruikt alleen gegevens die het hele team al ontvangt, van werkaccounts van het bedrijf achter de Fleet. Een gesprek dat je naar Persoonlijk hebt verplaatst, geeft geen melding. Als twee Fleets hetzelfde e-maildomein gebruiken, verschijnt de melding alleen voor accounts die je bij het bedrijf van die Fleet hebt geplaatst. Een privé, persoonlijk of gevoelig gesprek, of een gesprek dat met specifieke mensen is gedeeld, geeft geen melding. Dat geldt ook voor een teamgenoot die is vertrokken of niet meer deelt, en voor een Fleet waarin delen uitstaat.

## Niet automatisch gedeeld

- Gevoelige threads: over het kopen of verkopen van een bedrijf, investeringen, dealbesprekingen, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs het bestaan ervan wordt niet gedeeld.
- Geautomatiseerde mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en facturen van leveranciers.
- Threads die alleen voor collega's zijn, persoonlijke mail en alles van een persoonlijk account. Persoonlijke items worden nooit gedeeld, ook niet als je op Team tikt.
- Alles wat je op **Privé houden** hebt gezet, en borden en projecten die zijn ingesteld op Alleen jij.
- Iemand die voor jou Persoonlijk is, zoals je familie of vrienden, en hun mail. Een project waar die persoon aan werkt, wordt wel gedeeld via het bord, maar zonder die persoon.

Elke thread wordt beoordeeld op waar die over gaat. Dat kan misgaan. Controleer wat er gedeeld zou worden en gebruik **Privé houden** om dit aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, gaat dat boven een gevoelig label. Controleer dus wie de thread ontvangt.

## Een bord delen met bepaalde mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten op het bord, met de volledige tijdlijn: mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Ook gevoelige items, zoals deals, worden gedeeld.

Persoonlijke threads en threads die alleen voor collega's zijn, blijven privé. Hetzelfde geldt voor je familie en vrienden, geautomatiseerde mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Wordt het van het bord verwijderd, dan wordt de toegang ingetrokken.
- Haal iemand van het bord of selecteer niemand, en het project wordt teruggenomen uit diens Machine.
- Tik op het label van een thread en daarna op **Delen met…** om één thread met bepaalde mensen te delen. Dit kan ook gevoelige of geautomatiseerde werkmail omvatten, maar nooit persoonlijke threads of threads die alleen voor collega's zijn.

## Twijfel? Dan wacht het

Als je Machine twijfelt, deelt hij niets. Die threads staan onder **Deze delen?**, gegroepeerd per soort, bijvoorbeeld ‘Contact met partners en advertenties’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft alleen voor jou zichtbaar.

Met één tik kies je voor een hele groep. Open een groep om threads uit te vinken waarover je apart wilt beslissen.

Gesprekken over het kopen, verkopen of financieren van een bedrijf en bestuurszaken zijn gevoelig. Die wachten hier dus niet. Gewoon werk met een partnerbedrijf geldt als klantwerk.

## Voor de eerste keer delen

Je eerste keer delen gebeurt automatisch, een uur nadat je Machine je dat heeft laten weten. In dat uur kun je **Fleet** openen en daarna **Wat gedeeld wordt** om per organisatie te zien welke klantthreads worden gedeeld. Tik bij een thread op **Privé houden** of tik op **Nu delen** om die meteen te delen. Beheerders zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Zolang delen is ingeschakeld, zie je bij **Fleet** › **Wat gedeeld wordt** alles: aantallen per soort, elke gedeelde thread met de reden waarom die is gedeeld, de threads onder **Deze delen?** en wat je privé houdt. Tik op een onderwerp om de thread te lezen. Ook **Instellingen** en het label van elke thread linken hiernaartoe.

Een nieuwe klantthread wacht een uur voordat hij wordt gedeeld, zodat je van gedachten kunt veranderen. Daarna wordt hij binnen een halfuur gedeeld. Het delen ongedaan maken en **Privé houden** instellen, is binnen 5 minuten bij je team verwerkt.

## Delen ongedaan maken

Tik op het label **Team** van een thread en daarna op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de regels in de tijdlijn. Is een Machine offline, dan gebeurt dat zodra hij weer online is. Iemand heeft de thread misschien al gelezen.

Als je bij een persoon, organisatie of project **Privé houden** instelt, wordt alles daarvan niet meer gedeeld.

Houd je twee threads met hetzelfde bedrijf privé, dan vraagt je Machine één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan het zien

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. Het Machine Network geeft ze door, maar kan ze niet lezen.

## Deelnemen en nieuwe apparaten

Een beheerder geeft iedereen één keer toegang. Het verzoek staat onder **To-do's** bij elke beheerder. Het eerste antwoord telt. Daarna zijn er geen extra goedkeuringen nodig om te delen.

Tot die tijd laten de Graph en Fleet van de nieuwe persoon zien op welke beheerders die wacht. **Van mij** en **Team** verschijnen een paar seconden na de goedkeuring, zonder dat je de pagina opnieuw hoeft te laden.

Een nieuwe Machine van iemand die al toegang heeft, krijgt na 24 uur de Graph van het team. In de tussentijd kunnen beheerders op **Niet van hen** tikken om die Machine buiten de Graph te houden.

## Als iemand vertrekt

Vanaf dat moment ontvangt diegene niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder schakelt **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws gedeeld en op de pagina staat dat delen is uitgeschakeld.

**Uitzetten** laat staan wat teamgenoten al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine de gedeelde gegevens. Als delen weer wordt ingeschakeld, controleert iedereen eerst opnieuw wat er wordt gedeeld.

## Je eigen werk niet meer delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Wat ermee is gedeeld, wordt teruggenomen.

Zie ook [Fleets](fleet.md) en [Beveiliging en privacy](security-and-privacy.md).
