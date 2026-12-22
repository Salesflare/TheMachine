---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, zoals in een CRM. Lees wat er wordt gedeeld, wat privé blijft en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, zoals in een gedeeld CRM. Dit is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze e-mail mag delen en dit aan de medewerkers heeft verteld. Iedereen kan zien of delen aanstaat.

Als je voor iedereen Werkmail of Werkagenda verplicht stelt, wordt delen ook ingeschakeld. Iedereen kiest vervolgens bij **Je koppelingen** wat er nog meer wordt gedeeld. Het eerste deelmoment van een nieuwe teamgenoot wordt een uur uitgesteld, zodat diegene eerst dingen privé kan houden.

## Je koppelingen

Bij **Wat gedeeld wordt** zie je onder **Je koppelingen** elke koppeling met een schakelaar. Werkaccounts op het domein van je Fleet staan standaard aan. Accounts op het domein van een ander bedrijf staan standaard uit en hebben de melding ‘Ander bedrijf, niet gedeeld’. Dat geldt ook voor accounts van je eigen bedrijf als de Fleet van een klant is. Persoonlijke accounts worden nooit gedeeld. Als je een koppeling uitzet, wordt alles wat ermee is gedeeld weer ingetrokken.

Een agenda van iemand anders die je via je eigen login kunt lezen, staat onder de eigen naam als persoonlijk.

Binnen een ingeschakelde koppeling wordt elke thread nog steeds apart beoordeeld. De Slack van je bedrijf wordt alleen als communicatie met collega's beschouwd. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke, alleen voor collega's bedoelde, gevoelige en geautomatiseerde threads blijven buiten de gedeelde gegevens, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** Werkmail en Werkagenda op het domein van de Fleet voor iedereen verplicht stellen, nadat die heeft bevestigd dat het bedrijf dit aan de medewerkers heeft verteld. Werkmail is eigendom van het bedrijf, zoals bij elk CRM. Verplichte koppelingen hebben de melding ‘Vereist door je Fleet’ en kunnen niet worden uitgezet. Threads die je privé houdt, blijven privé.

## Wat met het team wordt gedeeld

- Klantthreads: zakelijke e-mail met mensen buiten je bedrijf, inclusief bijlagen.
- Meetings met klanten: een korte regel op de Tijdlijn, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** jouw exemplaren. **Team** voegt toe wat teamgenoten met je hebben gedeeld. Meerdere exemplaren van hetzelfde bericht tellen als één, en je eigen exemplaar behoudt de bijbehorende acties. Wijs **via … +3** aan of tik erop om alle teamgenoten te zien die dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de werkfoto van een persoon: afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een foto uit Google Contacten, WhatsApp, Telegram of Facebook, of een foto die je hebt gewijzigd of verwijderd.
- Op een Team-bord: de meetings van een project, Zoom-notities, Intercom-gesprekken en chats. Gevoelige zaken, zoals deals, en chats die alleen voor collega's zijn, blijven buiten de gedeelde gegevens.
- Aantallen en datums van de [teambriefing](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden als een teamgenoot vraagt wie iemand kent of context bij een meeting wil. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Inzichten voor het team](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Niet automatisch gedeeld

- Gevoelige threads: over het kopen of verkopen van een bedrijf, investeringen, dealbesprekingen, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs niet dat ze bestaan.
- Geautomatiseerde e-mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en facturen van leveranciers.
- Threads die alleen voor collega's zijn, persoonlijke e-mail en alles van een persoonlijk account. Persoonlijke gegevens worden nooit gedeeld, ook niet als je op Team tikt.
- Alles wat je op **Privé houden** hebt gezet, en borden en projecten die op Alleen jij staan.
- Iemand die voor jou persoonlijk is, zoals je Familie of Vrienden, en diens e-mail. Een project waaraan diegene werkt, wordt nog wel gedeeld via het bord, maar zonder die persoon.

Elke thread wordt beoordeeld op het onderwerp, en dat kan misgaan. Controleer wat er wordt gedeeld en gebruik **Privé houden** om dit aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, wordt een gevoeligheidslabel genegeerd. Controleer dus met wie je de thread deelt.

## Een bord met specifieke mensen delen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten op het bord, met de volledige tijdlijn: e-mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do's en verplaatsingen. Ook gevoelige zaken, zoals deals, worden gedeeld.

Persoonlijke threads en threads die alleen voor collega's zijn, blijven buiten de gedeelde gegevens. Dat geldt ook voor je Familie en Vrienden, geautomatiseerde e-mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Als een project van het bord wordt gehaald, wordt de toegang ingetrokken.
- Haal iemand uit de lijst of selecteer niemand. Het project wordt dan van hun Machine verwijderd.
- Tik op het label van een thread en vervolgens op **Delen met…** om die met specifieke mensen te delen. Dit kan ook gevoelige of geautomatiseerde zakelijke e-mail zijn, maar nooit persoonlijke threads of threads die alleen voor collega's zijn.

## Twijfel? Dan wacht het

Als je Machine twijfelt, deelt hij niets. Die threads komen bij **Deze delen?** te staan, gegroepeerd per soort, zoals ‘Uitwisselingen met partners en over aanbiedingen’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft alleen voor jou.

Met één tik kies je voor de hele groep. Open een groep om het vinkje weg te halen bij threads die je één voor één wilt beoordelen.

Gesprekken over het kopen of verkopen van een bedrijf, investeringen en bestuurszaken zijn gevoelig. Die verschijnen hier dus niet. Gewoon werk met een partnerbedrijf geldt als klantwerk.

## Voor de eerste keer delen

Je eerste deelmoment vindt automatisch plaats, een uur nadat je Machine je dit heeft verteld. Open in dat uur **Fleet** en vervolgens **Wat gedeeld wordt** om per organisatie te zien welke klantthreads zouden worden gedeeld. Tik op **Privé houden** bij threads die je privé wilt houden, of op **Nu delen** om ze meteen te delen. Beheerders zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Bij **Fleet** › **Wat gedeeld wordt** zie je alles: aantallen per soort, elke gedeelde thread en waarom die is gedeeld, de threads onder **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het te lezen. Ook **Instellingen** en het label van elke thread linken hiernaartoe.

Een nieuwe klantthread wordt een uur uitgesteld voordat die wordt gedeeld, zodat je nog van gedachten kunt veranderen. Daarna wordt die binnen een halfuur gedeeld. Het delen intrekken en **Privé houden** worden binnen 5 minuten doorgegeven aan je team.

## Delen intrekken

Tik op het label **Team** van een thread en vervolgens op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de tijdlijnregels. Is een Machine offline, dan gebeurt dat zodra hij weer online is. Iemand kan de thread al hebben gelezen.

Als je **Privé houden** kiest voor een persoon, organisatie of project, wordt alles daarvan niet meer gedeeld.

Als je twee threads met hetzelfde bedrijf privé houdt, vraagt je Machine één keer of je dat bedrijf altijd privé wilt houden.

## Wie kan dit zien?

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. Het Machine Network geeft ze door, maar kan ze niet lezen.

## Toegang geven en nieuwe apparaten

Een beheerder geeft elke persoon één keer toegang. Het verzoek staat bij **To-do's** voor elke beheerder, en het eerste antwoord telt. Daarna zijn er geen nieuwe goedkeuringen nodig om te delen.

Tot die tijd laten de Graph en Fleet van de nieuwe persoon zien op welke beheerders die wacht. **Van mij** en **Team** verschijnen een paar seconden na de goedkeuring, zonder dat je de pagina opnieuw hoeft te laden.

De nieuwe Machine van iemand die al toegang heeft, krijgt de Graph van het team na 24 uur. Intussen kunnen beheerders op **Niet van hen** tikken om die Machine buiten de gedeelde gegevens te houden.

## Als iemand vertrekt

Vanaf dat moment krijgt diegene niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later weer **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder zet **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws meer gedeeld.

Met **Uitzetten** behouden teamgenoten wat ze al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine die gegevens. Als delen weer wordt ingeschakeld, bekijkt iedereen de gegevens eerst opnieuw.

## Je eigen werk niet meer delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Alles wat ermee is gedeeld, wordt ingetrokken.

Zie ook [Fleets](fleet.md) en [Beveiliging en privacy](security-and-privacy.md).
