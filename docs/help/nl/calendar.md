---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met die dag als deadline en gesnoozede to-do’s op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting die in twee agenda’s staat, wordt één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd, met de voornaam erbij. Die leiden nooit tot een to-do. Afspraken die de hele dag duren of meerdere dagen beslaan, worden op elke dag waarop ze vallen als hele-dagafspraak getoond. In Agenda staat een reis bovenaan op elk van de dagen waarop die plaatsvindt. In Week en Maand staat één balk over die dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een plan dat je samen hebt gemaakt, is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon staat op de regel van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je die met de status **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die klaar lijkt (je hebt al geantwoord of de uitvoering heeft vastgesteld dat hij klaar is), wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. De agenda gaat terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingeladen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen; tik erop om de items van die dag te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door de weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat ze leesbaar blijven. De overige afspraken worden weergegeven als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, zoals een meeting van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent en de organisaties en projecten waaraan de meeting is gekoppeld, zijn links naar hun pagina. Als de uitnodiging geen naam van iemand bevat, wordt de naam getoond waaronder je Graph die persoon kent, of anders diens adres.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen bekijken brengt niets in verandering.

Een vergaderzaal die voor een meeting is geboekt, staat onder ‘Waar’, nooit als persoon of in je Graph.

Een link naar een meeting wordt weergegeven met de naam van de bijbehorende dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand is een link naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden gecombineerd als hun dagen overlappen of als de ene aansluit op het einde van de andere.

De reis wordt weergegeven als één balk over de dagen waarop die plaatsvindt. Open de reis om alle boekingen op tijdsvolgorde te bekijken, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk; anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Als er voor een reis die nog moet plaatsvinden iets ontbreekt, zegt je Machine wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt om van de luchthaven naar je hotel te komen. Die regels zijn gedimd en hebben het label **Geen boeking**. Als er helemaal geen verblijf is geboekt, vermeldt de reis niets over overnachtingen.

- Op elke regel staat van wie de boeking afkomstig is, bijvoorbeeld **Van Example Tickets**. Open de regel om de bijbehorende mail te bekijken.
- Als er op basis van de mail een to-do is aangemaakt, bijvoorbeeld om voor de tickets te betalen, toont **De to-do openen** die to-do.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten hun gegevens in een formaat dat je Machine zonder AI kan lezen. Bij bevestigingen die dat niet doen, zoals een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting, met beslissingen en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het transcript staat eerst ingeklapt en toont hoelang het is. Met **Tonen** open je het.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut lang vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk onderdeel zijn er aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene onderdeel toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities ervan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf nadat die is begonnen, of binnenkomen via mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s op basis van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Ook beloftes die tijdens een meeting voor jou zijn gedaan, tellen mee. Dat geldt ook voor notities die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder contact had die zegt dat je gratis werk, een korting of een betaling hebt toegezegd, en een verzoek om dingen naar een adres te sturen dat je nooit eerder hebt gebruikt.

Wanneer notities of een transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die worden naast jouw notities en die van de app getoond en vervangen ze nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met de namen van de verantwoordelijken, in de taal van de meeting. Daarnaast bevatten ze een of twee onderdelen die bij het soort meeting passen, zoals bezwaren tijdens een verkoopgesprek. Om namen en functies goed weer te geven, leest The Machine het transcript (of, als dat er niet is, de notities van de app), wie er volgens je Graph was uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Een spreker zonder naam krijgt alleen een naam als duidelijk is wie het is. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** vermeldt cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar anders staan in een gedeeld bestand. The Machine controleert bestanden die rond de meeting met de gasten zijn gemaild en je eigen documenten die bij de meeting passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De bestanden die zijn gecontroleerd, worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…** bij de meeting. Als het niet is gelukt, kun je **Opnieuw proberen**.

Je kunt ze ook door The Machine laten toevoegen. Vraag dit in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag met het bord’. Een transcript komt onder Transcript te staan en een samenvatting onder Notities. Bij een meeting met notities staat in de agenda **Notities** of **Transcript**.

The Machine leest beide om de vervolgacties van de meeting te bepalen. Ze zijn Werk of Persoonlijk, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een zoekresultaat van berichten of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een apart scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda’s zijn alleen-lezen. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je deze onder **+** in de bovenbalk): kies de agenda, een titel en het tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** om die te verwijderen (tik twee keer).

Bij **Waar** worden tijdens het typen locaties voorgesteld: eerst plaatsen die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaartendienst. Alleen de woorden die je typt, worden verstuurd om de locaties op te zoeken. Kies een suggestie of houd je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph toe, of voer je een e-mailadres in. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen wanneer je erop tikt, niet eerder. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook een wijziging voorstellen, zoals een ophaalafspraak toevoegen. Je ziet precies wat er verandert. Alleen met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging door.

Nog geen meetings? Als je geen agenda hebt gekoppeld, opent **Koppel je agenda** Koppelingen. Daar kun je [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md) koppelen.

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. Hij kan een kort bericht opstellen om de afspraak te verzetten of voorstellen om af te zeggen. Er wordt niets verstuurd totdat je het goedkeurt.

Als een afspraak met meerdere andere afspraken overlapt, wordt er één to-do over die afspraak gemaakt. Een nieuwe overlap wordt aan die to-do toegevoegd zolang die openstaat. Zodra de to-do is afgerond of afgewezen, brengt alleen een meeting die later is gemaakt of gewijzigd hem terug.

Afspraken die de hele dag duren, afspraken met de status ‘vrij’ en voorlopige afspraken tellen niet mee. Elk conflict wordt één keer gemeld. De werklocatie, focustijd en afwezigheid van Google tellen ook niet mee. Dat geldt ook voor een blok in je eigen agenda met andere meetings, zoals een kantoordag: alleen de meetings in dat blok kunnen een conflict opleveren. Een blok zonder anderen en zonder meetings, zoals een vlucht, kan wel conflicteren met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel andere er zijn. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als het conflict een andere to-do betreft of toch geen conflict blijkt te zijn.

## Voorbereid naar je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dit is een korte briefing:

- **Wie:** wie de deelnemers zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat je hebt besproken, gevraagd en aangeboden, en wat de status is. Na de meeting worden die berichten als bron aan de to-do toegevoegd.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is voortgekomen. Bij elke regel staat de meeting of het bericht waaruit die informatie komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen en wat voor de anderen waarschijnlijk belangrijk is.

De briefing wordt ’s ochtends op een werkdag toegevoegd: op de dag van de meeting als die in de namiddag plaatsvindt, anders op de werkdag ervoor. Je hoeft er alleen maar naar te kijken: als je hem hebt gelezen, staat er **Gedaan**. Een belofte of vraag in de briefing die actie vereist, krijgt een eigen to-do.

Stel in de chat vragen over de meeting of voeg toe wat je weet. The Machine geeft antwoord of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er iemand van buitenaf bij beide aanwezig was, ongeacht de naam van de meeting of het adres dat die persoon gebruikte. The Machine leest de notities die je Machine heeft: jouw notities, die van je meeting-app of notities die je per mail hebt gekregen. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De meest recente notities wegen het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat een briefing ook informatie over meetings van voordat je bent begonnen.

Een werkbriefing leest geen persoonlijke notities en ook niets van de Machine van iemand anders. De inhoud blijft van jou: bij een overdracht wordt die nooit meegenomen en je kunt hem niet laten controleren. Als er geen notities zijn, worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf bekijkt The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de deelnemers. Hij gebruikt de zoekprovider die je in OpenClaw hebt ingesteld, of anders je eigen ChatGPT- of Claude-login. Dat verbruikt een klein deel van je abonnement. Zonder zoekprovider worden er geen zoekopdrachten uitgevoerd als je een OpenAI API-sleutel of een ander model gebruikt. Als je alleen zoeken via een login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden gebruikt voor de zoekopdracht, nooit je berichten. De gevonden informatie wordt samen met een link getoond en 30 dagen hergebruikt. In ChatGPT vermeldt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een briefing klaarstaan voordat je ook maar iets hebt uitgewisseld met iemand met wie je voor het eerst hebt ingestemd om te meeten. Je ziet wat diens bedrijf doet, wat dat voor jou betekent en, als die informatie bekend is, wie die persoon is. Als alleen de voornaam bekend is, gebruikt The Machine de gevonden informatie alleen als die naar één persoon verwijst. Als **Werkcontacten opzoeken** uitstaat (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Voor terugkerende meetings wordt alleen een briefing gemaakt als er sinds de vorige meeting iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat er in de vorige briefing stond. Hij wordt gemaakt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Voor een meeting met alleen je eigen team wordt alleen een briefing gemaakt als eerdere notities uit dezelfde reeks (of met dezelfde titel, als iemand die ook heeft bijgewoond) een punt voor jou bevatten: een open actiepunt van jezelf, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die je hebt gedaan. Actiepunten die alleen collega’s moeten uitvoeren, leveren geen briefing op. The Machine zoekt je collega’s niet op. Als het kan, ontvang je de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs in staat, wordt er geen to-do gemaakt. Voor persoonlijke en afgewezen meetings wordt geen briefing gemaakt. Als een meeting wordt verplaatst, blijft dezelfde to-do behouden op het nieuwe tijdstip. Een afgewezen briefing komt niet terug. De to-do voor een geannuleerde meeting wordt automatisch gesloten.

Als een wijziging de inhoud van een briefing verandert, worden briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven, met de nieuwe informatie. De titel, bronnen en plaats in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft ongewijzigd. Dat geldt ook voor een briefing van een meeting die binnen enkele minuten begint.

Bij de details van de meeting staat de to-do onder **To-do**. Je opent die met één tik vanuit de chat.
