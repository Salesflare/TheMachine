---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline die dag en gesnoozede to-do’s op de dag waarop ze terugkomen,
- opvolging van werk dat je hebt overgedragen,
- beloftes met een datum,
- [trips en events](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda’s staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met diens voornaam. Die afspraken leiden nooit tot een to-do. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. In Agenda staat een trip als eerste op elke dag ervan. In Week en Maand loopt één balk over alle dagen, bijvoorbeeld ‘Trip naar Lissabon’.

Een afspraak die je samen hebt gemaakt, is één belofte, met ‘Met’ en de naam van de ander. Een belofte over een meeting die die dag plaatsvindt, staat bij die meeting als het om dezelfde persoon gaat.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je de status: **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat die tijdens de uitvoering als afgerond is herkend, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog, of kies **Eerdere dagen tonen**, voor eerdere dagen. De agenda gaat terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra de [geschiedenis](history.md) is ingelezen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de items te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door de weken of maanden. De gekozen weergave wordt op dat apparaat onthouden.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Daarmee open je die dag in de agenda.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de trip of het event, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent en de organisaties en projecten van de meeting linken naar hun pagina. Met **Openen in Google Calendar** (of **Openen in Outlook**) eronder open je de meeting daar. Alleen bekijken brengt niets teweeg.

Een vergaderruimte die voor een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een meetinglink wordt getoond met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Trips en events

Als een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, ferry, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een trip. Boekingen voor één reis komen bij elkaar op één trip, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen overlappen of als de ene eindigt op de dag waarop de andere begint.

De trip wordt als één balk over de dagen ervan getoond. Open de trip om alle boekingen op tijdsvolgorde te zien, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie maken één event per evenement, met de locatie, de boekingscode, de zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement komt bij hetzelfde event. Een event dat via je werkmail is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets tijdens een trip komen bij de trip.

Bij een trip die nog moet plaatsvinden, geeft je Machine aan wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een trip zonder verblijf worden er geen nachten vermeld.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om die mail te openen.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om voor de tickets te betalen, kun je die openen met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de trip of het event.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je trips.

In de meeste bevestigingen staan de gegevens in een vorm die je Machine zonder AI kan lezen. Bij bevestigingen waarbij dat niet zo is, zoals doorgestuurde mails of mails van een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model even. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond ingelezen zodra die geschiedenis beschikbaar is.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is alles wat er is gezegd, woord voor woord. Het transcript is eerst ingeklapt en toont hoe lang het duurt. Met **Tonen** open je het.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk onderdeel zijn er aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je toevoegt aan het ene onderdeel, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md) of [Granola](granola.md) is gekoppeld, verschijnen de notities onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet** of **Van Granola**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, zie je ze allebei.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do met de meeting als bron: ‘Bron: notities van’ de meeting.

Bij een meeting met een transcript maar zonder notities kun je **Notities maken** kiezen. The Machine schrijft ze op basis van het transcript: een korte samenvatting, beslissingen en actiepunten met erbij wie ze uitvoert, in de taal van de meeting.

The Machine toont **Notities schrijven…** en gaat door als je de meeting sluit. Een lange meeting duurt een paar minuten en gebruikt je eigen model. De notities krijgen het label **Geschreven door The Machine** en vervangen nooit notities die je zelf hebt toegevoegd.

The Machine kan ook notities toevoegen. Vraag dat in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag over het bord’. Een transcript komt bij Transcript, een samenvatting bij Notities. In de Agenda staat bij een meeting met notities of een transcript **Notities** of **Transcript**.

The Machine leest beide om de opvolging van de meeting te bepalen. Die is Werk of Persoonlijk, net als de meeting, en wordt alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de meetingdetails overal openen waar je de meeting vindt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** onderaan zie je de uitnodiging zoals die is binnengekomen.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda’s zijn alleen te bekijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je deze optie onder **+** in de bovenbalk): kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om deze te wijzigen, of kies **Verwijderen** (tik twee keer).

**Waar** stelt locaties voor terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om locaties op te zoeken. Kies een locatie of houd je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph of een willekeurig e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook een wijziging voorstellen, bijvoorbeeld een ophaalafspraak om toe te voegen. Je ziet precies wat er verandert. Alleen als je **Toevoegen**, **Opslaan** of **Verwijderen** kiest, wordt de wijziging doorgevoerd.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel daar [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Botsingen met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. Je kunt een kort bericht laten opstellen om de afspraak te verzetten, of voorstellen om af te zeggen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een event met meerdere afspraken overlapt, wordt er één to-do voor dat event gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do open is. Zodra die is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt gemaakt of gewijzigd.

Afspraken voor de hele dag, afspraken waarbij je als vrij staat en voorlopige afspraken tellen nooit mee. Elke botsing wordt één keer gemeld. De werklocatie, focustijd en afwezigheid in Google tellen ook niet mee. Een eigen agendablok met andere meetings, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen botsen. Een blok zonder anderen en zonder meetings, zoals een vlucht, botst wel met een event waar anderen bij zijn.

Bij een Werk-to-do staat alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee de afspraak botst: eerst de eerste twee, daarna het aantal overige afspraken. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als de botsing betrekking heeft op een andere to-do of toch geen botsing was.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting worden die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen kwam. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, volgens de beloftes op je Machine.
- **Open vragen:** wat nog niet is beantwoord.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen, en waar de anderen waarschijnlijk belang aan hechten.

De briefing verschijnt op een werkdag in de ochtend: op de dag van de meeting als die ’s middags plaatsvindt, anders op de werkdag ervoor. Je hoeft er alleen maar naar te kijken: de status wordt **Gedaan** zodra je de briefing hebt gelezen. Een belofte of vraag die om actie vraagt, krijgt een eigen to-do.

Stel vragen over de meeting in de chat, of voeg informatie toe die je al weet. The Machine beantwoordt je vragen of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er in beide meetings iemand van buiten aanwezig is, ongeacht de naam van de meeting of het adres dat die persoon gebruikte. The Machine leest de notities die op je Machine staan: je eigen notities, die van je meetingapp of notities die de app je heeft gemaild. Als die er niet zijn, gebruikt The Machine het transcript of de notities in de agenda-afspraak. De nieuwste notities wegen het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit de [Geschiedenis](history.md) tellen ook mee, zodat de briefing informatie bevat over meetings van voordat je begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft bij jou: bij een overdracht gaat die nooit mee en de tekst kan niet worden gedeeld om te laten nakijken. Als er geen notities zijn, worden die regels niet getoond.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf bekijkt The Machine ook de homepage van de bedrijfswebsite.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de ander. Hiervoor gebruikt The Machine de zoekprovider die je in OpenClaw hebt ingesteld, of anders je eigen ChatGPT- of Claude-login. Dat gebruikt een klein deel van je abonnement. Zonder provider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Wil je alleen zoeken via een login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden naar de zoekmachine gestuurd, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen hergebruikt. Bij ChatGPT kiest het model de link en wordt die niet gecontroleerd. Open de link voordat je afgaat op de informatie. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarvoor je ja hebt gezegd al een briefing krijgen voordat je een woord hebt uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als je alleen een voornaam hebt, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), worden er geen gegevens opgezocht of zoekopdrachten uitgevoerd.

Bij een terugkerende meeting wordt alleen een briefing gemaakt als er sinds de vorige keer iets is veranderd: een bericht, notities of een belofte. De briefing beschrijft wat nieuw is, niet wat er in de vorige briefing stond. De briefing verschijnt zodra de vorige meeting is afgelopen. Voor maximaal twee terugkerende meetings per dag wordt er een briefing gemaakt.

Voor een meeting met alleen je eigen team komt er alleen een briefing als eerdere notities uit dezelfde reeks meetings, of met dezelfde titel en minstens één van dezelfde deelnemers, een punt voor jou bevatten: een open actie van jou, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Acties die alleen collega’s moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt je collega’s niet op. De briefing verschijnt waar mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Voor persoonlijke meetings en meetings die je hebt geweigerd, worden geen to-do’s gemaakt. Als een meeting wordt verplaatst, blijft de to-do behouden en krijgt die de nieuwe tijd. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor toekomstige meetings één keer opnieuw geschreven, met de nieuwe informatie. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing voor een meeting die binnen een paar minuten begint.

De details van de meeting tonen de to-do onder **To-do**. Je kunt die met één tik vanuit de chat openen.
