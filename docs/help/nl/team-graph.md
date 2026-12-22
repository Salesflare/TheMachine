---
title: Team-Graph
area: fleet
summary: Experimenteel. Deel klantwerk met je Werk-Fleet, bijvoorbeeld als CRM. Wat wel en niet wordt gedeeld en hoe je iets privé houdt.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
In een Werk-Fleet kan je Machine klantwerk delen met de Machines van je teamgenoten, bijvoorbeeld als gedeeld CRM. Dit is **Experimenteel** en staat standaard uit.

## Inschakelen

Een beheerder schakelt **De Graph delen in deze Fleet** in bij **Wat gedeeld wordt** en bevestigt dat het bedrijf deze mail mag delen en de medewerkers hierover heeft geïnformeerd. Iedereen kan zien of delen aanstaat.

Als voor iedereen Werkmail of Werkagenda verplicht wordt, wordt delen ook ingeschakeld. Iedereen kiest daarna bij **Je koppelingen** wat er nog meer wordt gedeeld. De eerste keer dat een nieuwe teamgenoot iets deelt, gebeurt dat pas na een uur. Zo kan diegene het eerst privé houden.

## Je koppelingen

Bij **Wat gedeeld wordt** toont **Je koppelingen** elke koppeling met een schakelaar. Werkaccounts op het domein van je Fleet staan standaard aan. Accounts op het domein van een ander bedrijf staan standaard uit en hebben de melding ‘Ander bedrijf, niet gedeeld’. Dat geldt ook voor accounts van je eigen bedrijf als de Fleet van een klant is. Persoonlijke accounts worden nooit gedeeld. Als je een koppeling uitzet, wordt ingetrokken wat die heeft gedeeld.

Een agenda van iemand anders die je via je eigen login leest, wordt onder de eigen naam als persoonlijk weergegeven.

Binnen een ingeschakelde koppeling worden threads nog steeds afzonderlijk beoordeeld. De Slack van je eigen bedrijf telt alleen als collega’s. Alleen een Slack Connect-chat met een ander bedrijf kan klantwerk zijn. Persoonlijke, alleen voor collega’s bedoelde, gevoelige en geautomatiseerde threads worden niet gedeeld, tenzij je er zelf een deelt.

## Vereist door de Fleet

Een beheerder kan bij **Vereist door de Fleet** voor iedereen **Werkmail** en **Werkagenda** op het domein van de Fleet verplicht stellen, nadat die heeft bevestigd dat het bedrijf de medewerkers hierover heeft geïnformeerd. Werkmail is eigendom van het bedrijf, zoals bij elk CRM. Bij verplichte koppelingen staat ‘Vereist door’ je Fleet en kun je ze niet uitzetten. Threads die je privé houdt, blijven privé.

## Wat met het team wordt gedeeld

- Klantthreads: werkmail met mensen buiten je bedrijf, inclusief bijlagen. Als je mailbox een bijlage niet kan leveren, wordt de thread zonder bijlage gedeeld en staat erbij: ‘niet beschikbaar’.
- Meetings met klanten: een korte regel in de Tijdlijn, niet de meeting zelf.
- Werkcontacten, organisaties en projecten, met een korte tijdlijn. Bij **Tijdlijn** toont **Van mij** je eigen kopieën. **Team** toont ook wat teamgenoten met je hebben gedeeld. Kopieën van hetzelfde bericht tellen één keer mee en je eigen kopie behoudt de acties. Wijs de aanwijzer erop of tik op **via … +3** om alle teamgenoten te zien die dat bericht hebben gedeeld.
- Een kleine kopie van het logo van een organisatie en de werkfoto van iemand: afkomstig uit een zoekopdracht, Slack, LinkedIn, X, Salesflare of Microsoft. Nooit een foto uit Google-contacten, WhatsApp, Telegram of Facebook, en ook geen foto die je hebt gewijzigd of verwijderd.
- Op een Team-bord: de meetings en Zoom-notities van een project, Intercom-gesprekken en chats. Gevoelige items, zoals deals, en chats die alleen voor collega’s zijn, worden niet gedeeld.
- Aantallen en datums voor de [teambrief](fleet.md#brief-requests) van een teamgenoot.
- Antwoorden als een teamgenoot vraagt wie iemand kent of om context bij een meeting. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Teaminzichten](fleet.md#team-learnings): hoe het team werkt, zonder namen of klantgegevens.

## Wordt niet automatisch gedeeld

- Gevoelige threads over het kopen of verkopen van een bedrijf, investeringen, dealbesprekingen, HR en werving, juridische zaken, gezondheid, geld en beveiliging. Zelfs het bestaan ervan wordt niet gedeeld.
- Geautomatiseerde mail: ontvangstbewijzen, facturen, meldingen, nieuwsbrieven en leveranciersfacturen.
- Threads die alleen voor collega’s zijn, persoonlijke mail en alles van een persoonlijk account. Persoonlijke gegevens worden nooit gedeeld, ook niet als je op Team tikt.
- Alles wat je hebt gemarkeerd als **Privé houden**, en borden en projecten die zijn ingesteld op Alleen jij.
- Iemand die voor jou persoonlijk is, zoals je familie of vrienden, en diens mail. Een project waar diegene aan werkt, wordt wel met het bord gedeeld, maar zonder die persoon.

Elke thread wordt beoordeeld op de inhoud. Dat kan verkeerd gaan. Controleer wat er gedeeld zou worden en gebruik Privé houden om dat aan te passen. Als je zelf een thread deelt met het team of met specifieke mensen, gaat dat boven een gevoeligheidslabel. Controleer dus met wie je de thread deelt.

## Een bord delen met specifieke mensen

Tik in het menu **⋯** van een bord op **Bord delen…** en kies teamgenoten. Alleen zij krijgen de projecten op het bord, met de volledige tijdlijn: mail, meetings en Zoom-notities, Intercom-gesprekken, chats, to-do’s en updates. Ook gevoelige items, zoals deals, worden gedeeld.

Persoonlijke threads en threads die alleen voor collega’s zijn, blijven buiten de deelactie. Dat geldt ook voor je familie en vrienden, geautomatiseerde mail en koppelingen die je niet hebt geselecteerd.

- Een project dat later aan het bord wordt toegevoegd, wordt ook gedeeld. Als een project van het bord wordt verwijderd, wordt de toegang ingetrokken.
- Verwijder iemand uit de lijst of selecteer niemand. De thread wordt dan van diens Machine verwijderd.
- Wil je één thread met specifieke mensen delen? Tik op het label en vervolgens op **Delen met…**. Dit kan ook gevoelige of geautomatiseerde werkmail zijn, maar nooit persoonlijke threads of threads die alleen voor collega’s zijn.

## Twijfel? Dan wacht het

Als je Machine het niet zeker weet, deelt hij de thread niet. Die blijft staan bij **Deze delen?**, gegroepeerd op soort, bijvoorbeeld ‘Partner- en advertentie-uitwisselingen’. Bij elke groep staat een suggestie:

- **Delen met team**: iedereen in de Fleet.
- **Delen met…**: alleen de teamgenoten die je kiest, bijvoorbeeld een bestuurslid voor gesprekken met investeerders.
- **Privé houden**: de thread blijft van jou.

Met één tik kies je voor een hele groep. Open een groep om de vinkjes weg te halen bij threads waarover je apart wilt beslissen.

Gesprekken over het kopen, verkopen of investeren in een bedrijf en bestuurszaken zijn gevoelig. Ze verschijnen daarom niet hier. Gewoon werk met een partnerbedrijf geldt als klantwerk.

## Voor de eerste keer delen

Je eerste share wordt een uur nadat je Machine het heeft verteld automatisch gedeeld. Open in dat uur **Fleet** en vervolgens **Wat gedeeld wordt** om per organisatie te bekijken welke klantthreads zouden worden gedeeld. Tik op **Privé houden** bij een thread om die privé te houden, of op **Nu delen** om alles meteen te delen. Beheerders zien wie nog niets heeft gedeeld.

## Wat gedeeld wordt

Zolang delen aanstaat, zie je in **Fleet** › **Wat gedeeld wordt** alles terug: aantallen per soort, elke gedeelde thread met de reden waarom die is gedeeld, de threads bij **Deze delen?** en wat je privé houdt. Tik op een onderwerp om het te lezen. Je vindt hier ook links vanuit **Instellingen** en het label van elke thread.

Een nieuwe klantthread wordt pas na een uur gedeeld, zodat je tijd hebt om van gedachten te veranderen. Daarna wordt de thread binnen een halfuur gedeeld. Het delen intrekken en **Privé houden** instellen, is binnen 5 minuten zichtbaar voor je team.

## Delen intrekken

Tik op het label **Team** van een thread en vervolgens op **Niet meer delen**. De Machine van elke teamgenoot verwijdert de thread, de bijlagen en de regels in de tijdlijn. Als een Machine offline is, gebeurt dat zodra hij weer online is. Iemand kan de thread al gelezen hebben.

Als je **Privé houden** instelt voor een persoon, organisatie of project, wordt alles daarvan niet meer gedeeld.

Houd twee threads met hetzelfde bedrijf privé. Je Machine vraagt dan één keer of je dat bedrijf voortaan altijd privé wilt houden.

## Wie kan het zien?

Alleen de Machines van je teamgenoten. De gegevens zijn end-to-end versleuteld. The Machine Network geeft ze door, maar kan ze niet lezen.

## Nieuwe teamleden en apparaten

Een beheerder geeft elke persoon één keer toegang. Het verzoek staat bij **To-do's** voor elke beheerder. Het eerste antwoord telt. Daarna is er voor delen geen verdere toestemming nodig.

Tot die tijd tonen de Graph en Fleet van de nieuwe persoon op welke beheerders die wacht. **Van mij** en **Team** worden enkele seconden na de toestemming zichtbaar, zonder de pagina opnieuw te laden.

De nieuwe Machine van iemand die al toegang heeft, krijgt de Graph van het team na 24 uur. In de tussentijd kunnen beheerders op **Niet van hen** tikken om te voorkomen dat die wordt gedeeld.

## Als iemand vertrekt

Vanaf dat moment ontvangt diegene niets nieuws meer. Wat diegene heeft gedeeld, blijft bij het team. Een beheerder kan iemand ook **Eruit halen** en later weer **Opnieuw delen**.

## Delen voor iedereen uitzetten

Een beheerder zet **De Graph delen in deze Fleet** uit bij **Wat gedeeld wordt**. Er wordt niets nieuws gedeeld en dat staat ook op de pagina.

Met **Uitzetten** blijven de gegevens staan die teamgenoten al hebben. Met **Uitzetten en gedeelde gegevens verwijderen** verwijdert elke Machine die gegevens. Als delen weer wordt ingeschakeld, bekijkt iedereen de gegevens eerst opnieuw.

## Stoppen met je eigen werk delen

Zet je koppelingen uit bij **Je koppelingen**, tenzij de Fleet ze verplicht stelt. Wat ze hebben gedeeld, wordt ingetrokken.

Zie ook [Fleets](fleet.md) en [Veiligheid en privacy](security-and-privacy.md).
