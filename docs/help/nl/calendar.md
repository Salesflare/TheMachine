---
title: Agenda
area: calendar
summary: De komende week in één overzicht: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit bevestigingen en tickets in je mail.

Een meeting die in twee agenda’s staat, wordt maar één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedempt en met de voornaam erbij. Daar worden nooit to-do’s van gemaakt. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze plaatsvinden als afspraken voor de hele dag getoond. Een reis staat in Agenda bovenaan op elk van de dagen waarop die plaatsvindt. In Week en Maand loopt er één balk over die dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een plan dat jullie samen hebben gemaakt, is één belofte met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt, staat bij die meeting als het om dezelfde persoon gaat.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die voltooid lijkt, omdat je al hebt geantwoord of omdat de uitvoering aangaf dat die al was voltooid, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag. Scrol omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag de agenda loopt. Zodra de [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik erop om de items van die dag te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Daarmee open je die dag in de agenda.

## Iets openen

Klik op een rij om de chat van de bijbehorende to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent en de organisaties en projecten waaraan de meeting is gekoppeld, zijn links naar hun pagina. Staat er in de uitnodiging geen naam, dan wordt de naam gebruikt die je Graph voor die persoon heeft. Anders zie je het e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik op de to-do onder **To-do**.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets in beweging.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie. De ruimte wordt nooit als persoon of in je Graph weergegeven.

Een meetinglink wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn gekoppeld, staan onder **Bestanden**. Elk bestand linkt naar de plek waar het staat. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer er een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor dezelfde reis komen op één reis te staan, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden gecombineerd als de dagen elkaar overlappen of als de ene aansluit op het einde van de andere.

De reis wordt weergegeven als één balk over de dagen waarop die plaatsvindt. Open de reis om alle boekingen op volgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per activiteit, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan dat evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Privé. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Als een reis nog moet plaatsvinden, geeft je Machine aan wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt voor de rit van de luchthaven naar je hotel. Die regels zijn gedempt en hebben het label **Geen boeking**. Als er voor een reis helemaal geen verblijf is geboekt, wordt er niets over nachten vermeld.

- Bij elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om de mail te openen.
- Als er vanuit de mail een to-do is gemaakt, bijvoorbeeld om voor de tickets te betalen, zie je die via **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, wordt niet aan je reizen toegevoegd.

De meeste bevestigingen bevatten details in een vorm die je Machine zonder AI kan lezen. Bij bevestigingen die dat niet doen, zoals doorgestuurde mails of mails van kleine boekingssites, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het model wacht daarmee als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar van de [geschiedenis](history.md) die je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het is eerst ingeklapt en toont hoe lang het is. Kies **Tonen** om het te openen.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk onderdeel heb je **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene onderdeel toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je ze via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, worden de notities van die dienst getoond onder Notities en het transcript onder Transcript. Ze krijgen het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide beschikbaar zijn, worden ze allebei getoond.

Notities kunnen ook binnenkomen via de eigen agenda-afspraak van de meeting, als ze na de start zijn toegevoegd, of per mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine er alleen to-do’s van als er duidelijke vervolgstappen zijn. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting aan jou worden gedaan, tellen ook mee als ze in notities staan die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: als iemand met wie je nooit eerder contact had zegt dat je gratis werk of een lagere prijs hebt toegezegd, of een betaling hebt beloofd, en als iemand vraagt om iets te sturen naar een adres dat je nooit hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast jouw notities en die van de app, en vervangen ze nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met erbij wie ze uitvoert, in de taal van de meeting. Ook kunnen er een of twee onderdelen in staan die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en functies goed weer te geven, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph is uitgenodigd, eerdere meetings met die mensen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als The Machine het niet zeker weet, geeft hij dat aan: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, staat onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** toont getallen, namen of feiten die tijdens de meeting zijn genoemd, maar anders in een gedeeld bestand staan. De controle omvat bestanden die rond de meeting naar de gasten zijn gemaild en je eigen documenten die erbij passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Deze controle wordt één keer per meeting uitgevoerd, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…** bij de meeting. Als het niet is gelukt, kun je **Opnieuw proberen** kiezen.

The Machine kan de notities ook toevoegen. Vraag ernaar in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van het projectteam vandaag’. Een transcript komt onder Transcript te staan en een samenvatting onder Notities. Bij een meeting met notities of een transcript staat **Notities** of **Transcript** in de agenda.

The Machine leest beide om de vervolgacties van de meeting te vinden. Ze zijn Werk of Privé, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een zoekresultaat voor berichten of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda’s zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk). Kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** (tik twee keer) om die te verwijderen.

Bij **Waar** krijg je tijdens het typen locaties voorgesteld: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen uit [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om op te zoeken. Kies een suggestie of gebruik je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph of een willekeurig e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat hoeveel mensen je uitnodigt: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder gasten wordt er niemand uitgenodigd en krijgt niemand een update.

Een to-do kan ook een wijziging voorstellen, zoals een afspraak om iets op te halen. Je ziet precies wat er verandert. Alleen als je op **Toevoegen**, **Opslaan** of **Verwijderen** tikt, wordt de wijziging doorgevoerd.

Nog geen meetings? Zonder agenda opent **Koppel je agenda** de Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de afspraak te verzetten of voorstellen om die af te zeggen. Er wordt niets verstuurd totdat je het goedkeurt.

Als een afspraak met meerdere andere afspraken overlapt, wordt er één to-do over die afspraak gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra die is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt gemaakt of gewijzigd.

Afspraken die de hele dag duren, afspraken waarop je als vrij staat en voorlopige afspraken tellen nooit mee. Elk conflict wordt één keer gemeld. Ook de werklocatie, focustijd en afwezigheid in Google tellen niet mee. Dat geldt ook voor een eigen tijdsblok met andere meetings, zoals een kantoordag. Alleen de meetings binnen zo’n blok kunnen conflicteren. Een tijdsblok zonder anderen en zonder meetings, zoals een vlucht, kan wel conflicteren met een afspraak waarbij anderen betrokken zijn.

In een Werk-to-do staat alleen dat er een conflict is, zodat je team je persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict bij een andere to-do hoort of toch geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn, op basis van je Graph, met informatie uit hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of de ander nog moet doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afspreken of meenemen en wat de anderen waarschijnlijk belangrijk vinden.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting als die ’s middags plaatsvindt, anders op de werkdag ervoor. Je kunt de briefing lezen en markeren als **Gedaan** zodra je die hebt gelezen. Een belofte of vraag waar actie voor nodig is, krijgt een eigen to-do.

Stel vragen over de meeting in de chat of voeg informatie toe. The Machine geeft antwoord of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview en staat uit totdat `meeting_practice` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) dit inschakelt.

Als de functie is ingeschakeld, kun je bij een Werk-briefing met voorgeschiedenis en iets om te bespreken **Oefen voor deze meeting** kiezen. Voeg eventueel een doel toe. Typ of gebruik de microfoon, controleer de tekst en tik op **Antwoorden**. Een simulatie stelt maximaal drie vragen op basis van de briefing en je antwoorden. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen hardop voorlezen nadat je de microfoon hebt gebruikt.

Als [Live praten](talk-live.md) is ingesteld, kun je **Oefenen met je stem** kiezen om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. De uitingen worden getoond als **Simulatie**. Er wordt niets van wat je zegt bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. Bij het oefenen worden je instellingen voor model en spraakinvoer gebruikt. De oefening kan niets goedkeuren, berichten versturen, beloftes doen of The Machine iets leren. Sluit de oefening om die weg te gooien. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide iemand van buitenaf aanwezig is, ongeacht de naam van de meeting of het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, die van je meetingapp of notities die per mail naar je zijn gestuurd. Anders leest The Machine het transcript of de notities in de agenda-afspraak. De nieuwste notities tellen het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Ook notities en berichten uit de [Geschiedenis](history.md) tellen mee. Zo weet de briefing ook wat er is besproken in meetings van voordat je begon.

Een Werk-briefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft van jou. Bij een overdracht wordt die niet meegestuurd en je kunt de tekst niet ter beoordeling versturen. Als er geen notities zijn, worden deze regels niet getoond.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf bekijkt The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de persoon. Daarvoor gebruikt The Machine de zoekprovider die je in OpenClaw hebt ingesteld of anders je eigen ChatGPT- of Claude-login. Dat kost een klein deel van het tegoed van dat abonnement. Als je een OpenAI API-sleutel of een ander model hebt ingesteld maar geen zoekprovider, wordt er niets opgezocht. Als je alleen zoeken met je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van de persoon worden naar de zoekmachine gestuurd, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen hergebruikt. Bij ChatGPT noemt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je afgaat op de informatie. In de chat van de to-do staat **Zocht op het web**.

Zo kan een briefing klaarstaan voor een eerste meeting waarvoor je al hebt toegezegd, nog voordat je iets hebt uitgewisseld: wat het bedrijf doet, wat dat voor jou betekent en, als die informatie bekend is, wie de ander is. Als je alleen de voornaam hebt, gebruikt The Machine zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Voor een terugkerende meeting wordt alleen een briefing gemaakt als er sinds de vorige keer iets is gebeurd, zoals een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat er in de vorige briefing stond. De briefing verschijnt zodra de vorige meeting is afgelopen. Er worden maximaal twee briefings per dag gemaakt voor terugkerende meetings.

Voor een meeting met alleen je eigen team wordt alleen een briefing gemaakt als er in eerdere notities uit dezelfde reeks (of met dezelfde titel en met minstens één van dezelfde deelnemers) nog iets openstaat voor jou: een eigen open actiepunt, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Actiepunten die alleen voor collega’s zijn, leiden niet tot een briefing. The Machine zoekt je collega’s niet op. Waar mogelijk verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Voor persoonlijke en afgewezen meetings worden geen briefings gemaakt. Als een meeting wordt verzet, blijft de to-do bestaan en wordt de nieuwe tijd gebruikt. Een afgewezen to-do komt niet terug. De to-do voor een geannuleerde meeting wordt vanzelf gesloten.

Als een wijziging de inhoud van een briefing aanpast, worden briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven. De bijgewerkte versie wordt dan getoond. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing voor een meeting die binnen enkele minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Je opent die met één tik vanuit de chat.
