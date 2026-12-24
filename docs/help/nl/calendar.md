---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met een deadline op die dag en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting die in twee agenda's staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met de voornaam van die persoon. Die afspraken leiden nooit tot een to-do. Afspraken die de hele dag of meerdere dagen duren, staan op elke dag waarop ze vallen als afspraken voor de hele dag. In Agenda staat een reis bovenaan op elke dag ervan. In Week en Maand loopt er één balk over die dagen, bijvoorbeeld "Reis naar Lissabon".

Een plan dat je samen maakt, is één belofte, met het label "Met" en de naam van de ander. Een belofte over een meeting die die dag met diezelfde persoon plaatsvindt, staat bij die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je de status: **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat uit de uitvoering bleek dat hij al klaar was, staat niet als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen, of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. De agenda gaat terug tot een week vóór je je agenda koppelde. Bovenaan staat vanaf welke dag je kijkt. Zodra je [geschiedenis](history.md) is geladen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie afspraken per dag. Op een telefoon zie je stippen; tik op een dag om de afspraken te bekijken.

Met **Vandaag**, ‹ en › bovenaan ga je naar andere weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, maar blijven ze leesbaar. De rest wordt weergegeven als **+N**. Tik daarop om die dag in Agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt aanpassen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waar de meeting bij hoort, zijn links naar hun pagina. Als de uitnodiging geen naam vermeldt, zie je de naam die je Graph voor die persoon heeft, of anders diens e-mailadres.

Bij een meeting met een to-do opent de regel de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik onder **To-do** op de to-do.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen bekijken verandert niets.

Een vergaderruimte die voor een meeting is geboekt, staat bij de locatie. De ruimte verschijnt nooit als persoon of in je Graph.

Een meetinglink wordt weergegeven als de bijbehorende dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden bij een Google Calendar-uitnodiging staan onder **Bestanden**. Elk bestand is een link naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis staan bij elkaar op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden gecombineerd als de datums elkaar overlappen of de ene aansluit op het einde van de andere.

De reis wordt als één balk over de dagen ervan weergegeven. Open de reis om alle boekingen op volgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Voor een reis die nog moet beginnen, geeft je Machine aan wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf staat geen informatie over de nachten.

- Bij elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om de mail te openen.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, zie je die met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking wordt verwijderd. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten gegevens in een formaat dat je Machine zonder AI kan lezen. Bij een bevestiging die dat niet heeft, zoals een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is geladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting, met beslissingen en actiepunten. **Transcript** is een woordelijk verslag van wat er is gezegd. Het is standaard ingeklapt en toont hoe lang het duurt. Met **Tonen** open je het.

Als de gegevens niet laden, probeert de app het ongeveer een halve minuut lang automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Voor beide zijn er aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt aanpassen, open je de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, staan de notities ervan onder Notities en het transcript onder Transcript. Ze hebben het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, zie je ze allebei.

Notities kunnen ook worden toegevoegd aan de eigen agenda-afspraak van de meeting, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine er alleen to-do's van voor duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do, met de meeting als bron: "Bron: notities van" de meeting.

Beloftes die tijdens een meeting aan jou zijn gedaan, tellen ook mee als ze in notities staan die een teamgenoot heeft doorgestuurd. Twee dingen worden eerst gecontroleerd: iemand met wie je nog nooit zaken hebt gedaan die zegt dat je akkoord bent gegaan met gratis werk, een lagere prijs of een betaling, en een verzoek om iets te sturen naar een adres dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast jouw notities en die van de app. Ze vervangen die nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met de verantwoordelijke erbij, in de taal van de meeting. Daarnaast staan er een of twee onderdelen in die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en rollen goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph is uitgenodigd, eerdere meetings met die mensen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden weergegeven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: "Dentrion (waarschijnlijk Deltrian)". Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, staat onder **Mensen** en wordt toegevoegd aan je Graph.

**Gecontroleerd aan de hand van de presentatie** toont cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar waarover een gedeeld bestand iets anders zegt. De controle omvat bestanden die rond de meeting met de gasten zijn gemaild en je eigen documenten die relevant zijn, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De bestanden die zijn gecontroleerd, worden vermeld.

De controle wordt één keer per meeting uitgevoerd, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…** bij de meeting. Als het niet lukte, kun je op **Opnieuw proberen** tikken.

Je kunt ze ook door The Machine laten toevoegen. Vraag dat in een to-do, bijvoorbeeld: "voeg dit transcript toe aan de teammeeting van vandaag". Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities of een transcript staat in de Agenda **Notities** of **Transcript**.

The Machine leest beide om de vervolgacties van de meeting te bepalen. Ze zijn Werk of Persoonlijk, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. **Originele uitnodiging** in het menu **⋮** rechtsboven toont de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier aanpassen. Outlook en andere agenda's zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je deze onder **+** in de bovenbalk). Kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om deze te wijzigen, of tik twee keer op **Verwijderen** om de afspraak te verwijderen.

**Waar** stelt tijdens het typen locaties voor: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaartendienst. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of laat je eigen tekst staan.

Met een zelfgehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of deze uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een willekeurig e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder gasten wordt niemand uitgenodigd of bijgewerkt.

Een to-do kan ook een wijziging voorstellen, bijvoorbeeld om een ophaalmoment toe te voegen. Je ziet precies wat er verandert. De wijziging wordt pas doorgevoerd als je op **Toevoegen**, **Opslaan** of **Verwijderen** tikt.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** Koppelingen. Daar kun je [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md) koppelen.

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. Hij kan een kort bericht opstellen om de meeting te verplaatsen, of voorstellen om de uitnodiging af te wijzen. Er wordt niets verstuurd totdat je het goedkeurt.

Als een afspraak met meerdere afspraken overlapt, wordt er één to-do over die afspraak gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra de to-do is afgerond of afgewezen, zorgt alleen een meeting die later is gemaakt of gewijzigd ervoor dat hij terugkomt.

Afspraken voor de hele dag, afspraken als vrij en voorlopige afspraken tellen nooit mee. Elk conflict verschijnt één keer. Google's werklocatie, focustijd en afwezigheid tellen ook niet mee. Een eigen blok met andere meetings, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder andere deelnemers en zonder meetings, zoals een vlucht, kan wel conflicteren met een afspraak waar anderen bij zijn.

Bij een Werk-to-do staat alleen dat er een conflict is, zodat je team je persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict bij een andere to-do hoort of toch geen conflict was.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie de deelnemers zijn volgens je Graph, aangevuld met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat je hebt besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting staan die berichten bij de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar de informatie vandaan komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afronden of meenemen, en wat voor hen waarschijnlijk belangrijk is.

De briefing verschijnt op een werkdag in de ochtend: op de dag van de meeting als die 's middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Tik op **Gedaan** als je hem hebt gelezen. Een belofte of vraag in de briefing die actie vereist, krijgt een eigen to-do.

Vraag in de chat van de meeting iets over de meeting of voeg informatie toe die je al weet. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview en staat standaard uit. Je kunt hem inschakelen met `meeting_practice` in de [configuratiegids](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Als de functie is ingeschakeld en een Werk-briefing geschiedenis bevat en iets om te bespreken, kies je **Oefenen met je stem** niet, maar **Oefen voor deze meeting**. Voeg eventueel een doel toe. Typ je antwoord of gebruik de microfoon, controleer de tekst en tik op **Antwoorden**. De simulatie stelt op basis van de briefing en je antwoorden maximaal drie vragen. Hij weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan hij de vragen hardop voorlezen nadat je de microfoon hebt gebruikt.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. Zijn uitspraken staan onder **Simulatie**. Wat je zegt, wordt niet bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. Oefenen gebruikt je model- en spraakinvoerinstellingen. Je kunt er niets mee goedkeuren, berichten mee versturen, beloftes mee doen of The Machine mee trainen. Sluit de oefening om deze te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide meetings iemand van buiten aanwezig is, ongeacht de naam van de meeting of het e-mailadres dat die persoon heeft gebruikt. The Machine leest de notities die op je Machine staan: die van jou, die van je meeting-app of de notities die naar je zijn gemaild. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De meest recente informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat de briefing informatie over meetings van vóór je begon.

Een Werk-briefing leest geen persoonlijke notities en geen informatie van de Machine van iemand anders. De tekst blijft alleen voor jou zichtbaar. Hij wordt niet meegenomen bij een overdracht en kan niet worden gedeeld om te controleren. Als er geen notities zijn, ontbreken die regels.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf leest hij ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de deelnemers. Hij gebruikt de zoekprovider die je in OpenClaw hebt ingesteld, of anders je eigen ChatGPT- of Claude-login. Dat verbruikt een klein deel van je abonnement. Als je een OpenAI API-sleutel of een ander model gebruikt en geen zoekprovider hebt ingesteld, wordt er niets opgezocht. Wil je alleen zoeken via je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden gebruikt voor de zoekopdracht, nooit je berichten. De gevonden informatie wordt met een link toegevoegd en 30 dagen hergebruikt. In ChatGPT vermeldt het model de link, maar wordt de informatie niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat je een woord hebt uitgewisseld: wat het bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie de ander is. Als alleen de voornaam bekend is, gebruikt The Machine informatie uit de zoekresultaten alleen als die naar één persoon verwijst. Als **Werkcontacten opzoeken** uitstaat (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Voor een terugkerende meeting wordt alleen een briefing gemaakt als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing beschrijft wat er nieuw is, niet wat er in de vorige briefing stond. Hij verschijnt pas nadat de vorige meeting is afgelopen. Per dag worden er maximaal twee terugkerende meetings verwerkt.

Een meeting met alleen je eigen team krijgt alleen een briefing als er in eerdere notities uit dezelfde reeks (of met dezelfde titel en een van dezelfde deelnemers) nog iets voor jou openstaat: een eigen actiepunt, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die je hebt gedaan. Open actiepunten van alleen collega's leiden niet tot een briefing. The Machine zoekt niets op over je collega's. Als dat kan, verschijnt de briefing op de ochtend van de meeting.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Persoonlijke en afgewezen meetings krijgen geen briefing. Bij een verplaatste meeting blijft dezelfde to-do staan, met de nieuwe tijd. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt automatisch gesloten.

Als een wijziging invloed heeft op de inhoud van een briefing, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen enkele minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Je opent die met één tik vanuit de chat van de meeting.
