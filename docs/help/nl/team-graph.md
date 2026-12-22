---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, zoals in een CRM. Wat wordt gedeeld, wat nooit en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, zoals in een gedeeld CRM. Deze functie is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze e-mail mag delen en dit aan de medewerkers heeft laten weten. Iedereen kan zien of de functie aanstaat.

Als je verplicht stelt dat iedereen zijn **Werkmail** of **Werkagenda** deelt, wordt de functie ook ingeschakeld. Iedereen kiest daarna bij **Je koppelingen** wat er nog meer wordt gedeeld. De eerste keer dat een nieuwe teamgenoot iets deelt, wordt dat een uur uitgesteld, zodat diegene het eerst privé kan houden.

## Je koppelingen

Bij **Wat gedeeld wordt** toont **Je koppelingen** elke koppeling met een schakelaar. Werkaccounts op het domein van je Fleet staan standaard aan. Accounts op het domein van een ander bedrijf staan standaard uit en hebben de melding ‘Ander bedrijf, niet gedeeld’. Dat geldt ook voor je eigen bedrijf als de Fleet van een klant is. Persoonlijke accounts worden nooit gedeeld. Als je een koppeling uitzet, wordt alles wat ermee is gedeeld weer ingetrokken.

De agenda van iemand anders die je via je eigen login leest, staat onder de eigen naam als persoonlijk.

Binnen een ingeschakelde koppeling wordt elke thread nog steeds apart beoordeeld. De Slack van je eigen bedrijf telt alleen als communicatie met collega's. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke threads, threads met alleen collega's, gevoelige threads en geautomatiseerde threads worden niet gedeeld, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** verplicht stellen dat iedereen zijn **Werkmail** en **Werkagenda** op het domein van de Fleet deelt, nadat is bevestigd dat het bedrijf dit aan de medewerkers heeft laten weten. Werkmail is eigendom van het bedrijf, net als bij elk CRM. Bij verplichte koppelingen staat ‘Vereist door’ je Fleet. Je kunt ze niet uitzetten. Threads die je privé houdt, blijven privé.

## Wat met het team wordt gedeeld

- Klantthreads: werkmail met mensen buiten je bedrijf, inclusief bijlagen. Als je mailbox een bijlage niet kan delen, wordt de thread zonder bijlage gedeeld en staat erbij ‘niet beschikbaar’.
- Meetings met klanten: een korte regel op de Tijdlijn, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** jouw kopieën. **Team** voegt toe wat teamgenoten met je hebben gedeeld. Kopieën van hetzelfde bericht tellen één keer mee en jouw kopie behoudt de bijbehorende acties. Wijs **via … +3** aan of tik erop om te zien welke teamgenoten dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de profielfoto die iemand voor werk gebruikt: opgehaald via een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een afbeelding uit Google Contacten, WhatsApp, Telegram of Facebook, en ook geen afbeelding die je hebt gewijzigd of verwijderd.
- Op een teambord: de meetings van een project, Zoom-notities, Intercom-gesprekken en chats. Gevoelige zaken, zoals deals, en chats met alleen collega's worden niet gedeeld.
- Aantallen en datums uit de [teambrief](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden op vragen van een teamgenoot over wie iemand kent of voor context bij een meeting. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Team-inzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Voordat je iemand mailt

Als je een klant mailt met wie een teamgenoot onlangs contact had, staat er een korte melding boven het berichtvak, bijvoorbeeld ‘Ada heeft ze gisteren gemaild’. Je ziet die bij een antwoord in je [Inbox](inbox.md), in een concept van een to-do en bij een [nieuwe e-mail](email-composer.md). Tik erop om te lezen wat je teamgenoot heeft gedeeld. Je bericht wordt nooit tegengehouden.

De melding verschijnt als een teamgenoot in de afgelopen 7 dagen als laatste van jullie met die persoon heeft gemaild of gemeeët, in een gesprek waar jij niet aan deelneemt. Zodra jij daarna met die persoon hebt gemaild of gemeeët, verdwijnt de melding.

Een meeting telt alleen mee als het hele team de meeting zelf kan lezen, bijvoorbeeld een meeting op een gedeeld bord, en je teamgenoot ervoor was uitgenodigd.

De melding is gebaseerd op gegevens waar het hele team al toegang toe heeft, via werkaccounts van het bedrijf van de Fleet. Een gesprek dat je naar Persoonlijk hebt verplaatst, geeft geen melding. Als twee Fleets hetzelfde e-maildomein gebruiken, verschijnt de melding alleen bij accounts die je bij het bedrijf van die Fleet hebt geplaatst. Een privé, persoonlijk of gevoelig gesprek, of een gesprek dat op naam wordt gedeeld, geeft geen melding. Dat geldt ook voor een teamgenoot die is vertrokken of niet meer deelt, en voor een Fleet waarvoor delen is uitgeschakeld.

## Niet automatisch delen

- Gevoelige threads: over het kopen of verkopen van een bedrijf, investeringen, dealbesprekingen, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs niet dat ze bestaan.
- Geautomatiseerde e-mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en facturen van leveranciers.
- Threads met alleen collega's, persoonlijke e-mail en alles van een persoonlijk account. Persoonlijke gegevens worden nooit gedeeld, ook niet als je op Team tikt.
- Alles wat je op **Privé houden** hebt gezet, en borden en projecten die op Alleen jij staan.
- Iemand die voor jou Persoonlijk is, zoals familie of vrienden, en hun e-mail. Een project waaraan die persoon werkt, wordt wel met het bord gedeeld, maar zonder die persoon.

Elke thread wordt beoordeeld op de inhoud, maar dat kan misgaan. Controleer wat er gedeeld zou worden en gebruik ‘Privé houden’ om dit aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, gaat dat vóór een label voor gevoelige informatie. Controleer dus wie toegang krijgt.

## Een bord delen met specifieke mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten op het bord, inclusief de volledige tijdlijn: e-mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Gevoelige zaken, zoals deals, worden ook gedeeld.

Persoonlijke threads en threads met alleen collega's blijven privé. Dat geldt ook voor je familie en vrienden, geautomatiseerde e-mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Als een project van het bord wordt gehaald, wordt het delen ervan ingetrokken.
- Als je iemand verwijdert of niemand kiest, wordt de inhoud weer van diens Machine verwijderd.
- Wil je één thread met specifieke mensen delen? Tik op het label en daarna op **Delen met…**. Dit kan gevoelige of geautomatiseerde werkmail bevatten, maar nooit persoonlijke threads of threads met alleen collega's.

## Twijfel? Dan wacht het

Als je Machine twijfelt, deelt hij niets. Die threads wachten bij **Deze delen?**, gegroepeerd op soort, bijvoorbeeld ‘Uitwisselingen met partners en vermeldingen’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft alleen voor jou zichtbaar.

Met één tik kies je voor de hele groep. Open een groep om het vinkje weg te halen bij threads die je afzonderlijk wilt beoordelen.

Gesprekken over het kopen, verkopen of financieren van een bedrijf en bestuurszaken zijn gevoelig. Ze wachten daarom niet hier. Dagelijks werk met een partnerbedrijf telt als klantwerk.

## Voordat je voor het eerst deelt

Een uur nadat je Machine je heeft laten weten dat je iets gaat delen, gebeurt dat automatisch. Open in dat uur **Fleet** en daarna **Wat gedeeld wordt** om per organisatie te zien welke klantthreads zouden worden gedeeld. Tik bij een thread op **Privé houden**, of op **Nu delen** om meteen te delen. Beheerders kunnen zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Zolang delen aanstaat, vind je bij **Fleet** › **Wat gedeeld wordt** een overzicht: aantallen per soort, elke gedeelde thread en waarom die is gedeeld, de threads bij **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het te lezen. Ook **Instellingen** en het label van elke thread linken naar dit overzicht.

Een nieuwe klantthread wordt een uur uitgesteld voordat die wordt gedeeld, zodat je nog van gedachten kunt veranderen. Daarna wordt hij binnen een halfuur gedeeld. Als je delen intrekt of iets op **Privé houden** zet, is dat binnen 5 minuten bij je team bijgewerkt.

## Delen intrekken

Tik op het label **Team** van een thread en daarna op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de regels op de tijdlijn. Als een Machine offline is, gebeurt dat zodra hij weer online is. Iemand kan de thread dan al hebben gelezen.

Als je een persoon, organisatie of project op **Privé houden** zet, wordt alles daarvan niet meer gedeeld.

Als je twee threads met hetzelfde bedrijf privé houdt, vraagt je Machine één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan dit zien?

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. The Machine Network geeft ze door, maar kan ze niet lezen.

## Deelnemen en nieuwe apparaten

Een beheerder geeft elke persoon één keer toegang. Het verzoek verschijnt bij **To-do's** voor alle beheerders. Het eerste antwoord geldt. Daarna is voor delen geen toestemming meer nodig.

Tot die tijd geeft de Graph en Fleet van de nieuwe persoon aan van welke beheerders diegene toestemming nodig heeft. **Van mij** en **Team** verschijnen enkele seconden na de toestemming, zonder dat je de pagina opnieuw hoeft te laden.

De Graph van het team verschijnt na 24 uur op een nieuwe Machine van iemand die al toegang heeft. Tot die tijd kunnen beheerders op **Niet van hen** tikken om te voorkomen dat de Graph wordt gedeeld.

## Als iemand vertrekt

Vanaf dat moment krijgt diegene niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder schakelt **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws gedeeld en dat staat op de pagina.

Met **Uitzetten** behoudt het team wat al is gedeeld. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine die gegevens. Als delen weer wordt ingeschakeld, controleert iedereen eerst opnieuw wat er wordt gedeeld.

## Je eigen werk niet meer delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Alles wat ermee is gedeeld, wordt weer ingetrokken.

Zie ook [Fleets](fleet.md) en [Veiligheid en privacy](security-and-privacy.md).
