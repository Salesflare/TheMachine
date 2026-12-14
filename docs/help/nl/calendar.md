---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met een deadline op die dag en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda's staat, wordt maar één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd, met de voornaam erbij. Die leiden nooit tot een to-do. Afspraken van een hele dag en afspraken van meerdere dagen worden op elke dag waarop ze vallen als afspraken van een hele dag getoond. Een reis staat in Agenda op elke reisdag bovenaan. In Week en Maand staat hij als één balk over die dagen, bijvoorbeeld 'Reis naar Lissabon'.

Een gezamenlijk plan is één belofte, aangeduid met 'Met' en de naam van de ander. Een belofte over een meeting op die dag met dezelfde persoon staat op de regel van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die afgehandeld lijkt (je hebt al geantwoord of de run heeft vastgesteld dat hij is afgehandeld), wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week vóór je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag. Zodra de [geschiedenis](history.md) is ingelezen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen; tik op een dag om de items te bekijken.

Met **Vandaag**, ‹ en › bovenaan ga je door de weken of maanden. De weergave die je kiest, wordt op dat apparaat onthouden.

In het weekraster staan afspraken die op hetzelfde moment plaatsvinden naast elkaar, zodat ze leesbaar blijven. De overige afspraken worden weergegeven als **+N**. Tik daarop om die dag in Agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt aanpassen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die in je Graph staat en de organisaties en projecten waar de meeting bij hoort, linken naar hun pagina. Als de uitnodiging geen naam vermeldt, wordt de naam getoond die je Graph voor die persoon heeft, of anders diens adres.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets in verandering.

Een vergaderruimte die voor een meeting is geboekt, staat onder de locatie. De ruimte wordt nooit als persoon of in je Graph weergegeven.

Een meetinglink wordt getoond als de bijbehorende dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden bij een uitnodiging van Google Calendar staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Als een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, ferry, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen elkaar overlappen of als de ene eindigt wanneer de andere begint.

De reis wordt als één balk over de reisdagen getoond. Open de reis om elke boeking in chronologische volgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per gebeurtenis aan, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, komen bij de reis te staan.

Voor een reis die nog moet plaatsvinden, geeft je Machine aan wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt om van de luchthaven naar je hotel te komen. Die regels zijn gedimd en voorzien van het label **Geen boeking**. Bij een reis zonder verblijf wordt niets vermeld over overnachtingen.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Open de regel om de mail te bekijken.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, toont **De to-do openen** die to-do.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, bijvoorbeeld de vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten hun gegevens in een formaat dat je Machine zonder AI kan lezen. Bij bevestigingen die dat niet doen, zoals doorgestuurde mails of mails van een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model even. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond ingelezen zodra die geschiedenis beschikbaar is.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting, met besluiten en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het transcript is eerst ingeklapt en toont de duur. Met **Tonen** open je het.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor beide kun je **Notities toevoegen** of **Transcript toevoegen**, een Markdown- of tekstbestand **Bestand uploaden**, en de inhoud **Bewerken** of **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt aanpassen, open je ze via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) of [Notion](notion.md) is gekoppeld, staan de notities daarvan bij Notities en het transcript bij Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook in de agenda-afspraak van de meeting zelf staan, nadat de meeting is begonnen zijn toegevoegd, of via mail van Zoom of Gemini binnenkomen. Na afloop van de meeting maakt The Machine er alleen to-do's van als er duidelijke vervolgstappen zijn. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do van gemaakt, met de meeting als bron: 'Bron: notities van' de meeting.

Beloftes die tijdens een meeting voor jou zijn gemaakt, tellen ook mee als ze in notities staan die een teamgenoot heeft doorgestuurd. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder te maken had die zegt dat je gratis werk, korting of een betaling hebt toegezegd, en een verzoek om iets naar een adres te sturen dat je nog nooit hebt gebruikt.

Bij een meeting met een transcript maar zonder notities staat **Notities maken**. The Machine maakt notities op basis van het transcript: een korte samenvatting, besluiten en actiepunten met de naam van degene die ze uitvoert, in de taal van de meeting.

The Machine toont **Notities schrijven…** en gaat door als je de meeting sluit. Bij een lange meeting duurt het een paar minuten. Daarvoor wordt je eigen model gebruikt. De notities krijgen het label **Geschreven door The Machine** en vervangen nooit notities die je zelf hebt toegevoegd.

The Machine kan de notities ook toevoegen. Vraag ernaar in een to-do, bijvoorbeeld: 'voeg dit transcript toe aan de meeting van vandaag met het bestuur'. Een transcript komt bij Transcript te staan, een samenvatting bij Notities. Bij een meeting met notities of een transcript staat **Notities** of **Transcript** in Agenda.

The Machine leest beide om de opvolging van de meeting te bepalen. Die is Werk of Persoonlijk, net als de meeting, en wordt alleen met je team gedeeld als de meeting dat ook is.

Je kunt een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de Terug-knop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier aanpassen. Outlook en andere agenda's zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** (tik twee keer).

**Waar** stelt locaties voor terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen uit [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een locatie of gebruik je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph of eender welk e-mailadres toe. Deze optie staat alleen in je eigen agenda. Boven de knop staan de genodigden. Op de knop staat hoeveel mensen je uitnodigt, bijvoorbeeld **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen wanneer je erop tikt, niet eerder. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook een wijziging voorstellen, bijvoorbeeld een ophaalafspraak om toe te voegen. Je ziet precies wat er verandert. Alleen met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging door.

Nog geen meetings? Als je geen agenda hebt, open je met **Koppel je agenda** Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting samenvalt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee afspraken. The Machine kan een kort bericht opstellen om de afspraak te verplaatsen of voorstellen om die af te wijzen. Er wordt niets verstuurd totdat je het goedkeurt.

Als een afspraak met meerdere andere afspraken samenvalt, komt er één to-do voor die afspraak. Een nieuwe overlap wordt aan die to-do toegevoegd zolang die openstaat. Zodra de to-do is afgehandeld of afgewezen, komt die alleen terug als er later een meeting wordt aangemaakt of gewijzigd.

Afspraken van een hele dag, vrije afspraken en afspraken met de status voorlopig tellen nooit mee. Elk conflict wordt één keer gemeld. De werkplek, focustijd en afwezigheidsstatus van Google tellen ook niet mee. Dat geldt ook voor een eigen blok met andere meetings, zoals een kantoordag. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder anderen en zonder meetings, zoals een vlucht, conflicteert wel met een afspraak waarbij anderen betrokken zijn.

Bij een Werk-to-do staat alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict bij een andere to-do hoort of toch geen conflict blijkt te zijn.

## Voorbereid op je meetings

Vóór een meeting met mensen van buiten je bedrijf maakt The Machine één to-do aan: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie de mensen zijn, op basis van je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is voortgekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog niet is beantwoord.
- **Beslissen of meenemen:** wat je moet beslissen of meenemen, en wat voor de anderen waarschijnlijk belangrijk is.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting zelf als die 's middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Zodra je die hebt gelezen, markeer je die als **Gedaan**. Een belofte of vraag waar iets mee moet gebeuren, krijgt een eigen to-do.

Stel vragen over de meeting in de chat ervan of voeg zelf informatie toe. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er bij beide iemand van buiten je bedrijf aanwezig is, ongeacht de naam van de meeting en het gebruikte adres. The Machine leest de notities die je Machine heeft: je eigen notities, die van je meeting-app of notities die je per mail hebt ontvangen. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee, zodat een briefing informatie bevat over meetings van vóór je begon.

In een briefing voor werk staan geen persoonlijke notities en geen informatie van de Machine van iemand anders. De tekst blijft van jou: bij een overdracht gaat die niet mee en je kunt die niet ter beoordeling versturen. Zonder notities worden die regels niet getoond.

De briefing gebruikt wat al op je Machine staat. Bij een eerste meeting met iemand van een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de ander. Hij gebruikt de zoekprovider die je in OpenClaw hebt ingesteld. Als je die niet hebt ingesteld, gebruikt hij je eigen ChatGPT- of Claude-login, wat een beetje van je abonnement verbruikt. Als je een OpenAI API-sleutel of een ander model hebt en geen provider hebt ingesteld, wordt er niets opgezocht. Als je alleen zoeken via je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van de ander worden naar de zoekfunctie gestuurd, nooit je berichten. De gevonden informatie staat met een link in de briefing en wordt 30 dagen hergebruikt. Bij ChatGPT kiest het model de link en wordt die niet gecontroleerd. Open de link voordat je vertrouwt op wat er staat. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarvoor je hebt toegezegd al een briefing krijgen voordat jullie contact hebben gehad: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als alleen de voornaam bekend is, gebruikt The Machine zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** uitstaat (Instellingen, Beveiliging), worden er geen gegevens opgezocht of zoekopdrachten uitgevoerd.

Bij een terugkerende meeting wordt alleen een briefing gemaakt als er iets is veranderd sinds de vorige keer: een bericht, notities of een belofte. De briefing vertelt wat nieuw is, niet wat in de vorige briefing stond. Hij verschijnt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Voor een meeting met alleen je eigen team wordt alleen een briefing gemaakt als eerdere notities van dezelfde reeks (of met dezelfde titel, als een teamgenoot aan een van de meetings deelnam) een open punt voor jou bevatten: een eigen open actiepunt, een vraag aan jou, een besluit dat nog moet worden genomen of een belofte die je hebt gedaan. Actiepunten die alleen collega’s nog moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt niets over je collega’s op. Als het kan, verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Voor persoonlijke en afgewezen meetings wordt er geen gemaakt. Als een meeting wordt verplaatst, blijft dezelfde to-do behouden, maar op het nieuwe tijdstip. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven, met de nieuwe informatie. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing over een meeting die binnen enkele minuten begint.

De details van de meeting tonen de to-do onder **To-do**. Tik erop om de chat te openen.
