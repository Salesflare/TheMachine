---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een lijn. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, wordt als eerste geopend. Elke bron staat op een rij: hoe het ermee gaat (Verbonden, Wacht op de eerste synchronisatie, Automatisch opnieuw koppelen of Wacht op jouw hulp) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de meest recente is, wordt als probleem getoond, met het tijdstip waarop het opnieuw wordt geprobeerd.

Als je bij een bron opnieuw moet inloggen, laat je Machine dat één keer weten, binnen je werkuren: ‘Gmail (sam@acme.com) wacht op je login. Sinds di 22 dec om 14:10 is er geen nieuwe mail binnengekomen.’ Open de melding om naar **Opnieuw koppelen** te gaan. Als de bron na 3 dagen nog steeds wacht, krijg je één herinnering. Gmail en Google Calendar gebruiken dezelfde login, dus daar krijg je één melding voor.

Problemen die je zelf niet kunt oplossen, zoals een storing of een limiet, worden automatisch opnieuw geprobeerd. Na een dag staat er een melding onder **Wacht op jou**. Een bron waar al 60 dagen niets uit is binnengekomen, of die je hebt gepauzeerd, wordt alleen hier getoond.

Een connector die je Machine zelf heeft gemaakt, wacht minstens een minuut tussen gewone leesacties. Als er meer binnen te halen is, kan hij sneller lezen. Als er bij meerdere leesacties niets nieuws binnenkomt, gaat hij terug naar het gebruikelijke tempo. Als de code niet meer werkt, bijvoorbeeld na een update, stopt alleen die connector. Op de kaart staat **De code moet worden bijgewerkt**. Vraag The Machine in de chat om dit op te lossen. Daarna leest hij vanzelf weer.

De aantallen laten alles zien wat de connector heeft binnengehaald, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken mee.

Elke bron krijgt de naam die de dienst aan het account geeft: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als dat niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Elke bron vermeldt ook in één regel wat hij binnenhaalt en, als je er acties mee kunt uitvoeren, dat hij dat pas doet nadat je op **Versturen** hebt gedrukt of de actie hebt goedgekeurd.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Statistieken**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staan de opties voor overige bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Ander e-mailaccount koppelen**. Elke soort eindigt met **Een bron missen? Vraag ernaar.** Als het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Deze gegevens worden op je Machine geteld en verlaten die niet. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat er twee keer: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Een bron die je al hebt gekoppeld, staat als zodanig in de lijst, met het bijbehorende account. Kies die bron om er nog een naast te zetten. Het formulier vermeldt dat en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met de naam van het bedrijf of **Privé**. Bij mail en agenda wordt dit alleen gevraagd als het adres dit niet aangeeft. Druk daarna op **Koppelen**. Bij een site zoals LinkedIn of X opent de login in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. Bij GitHub, WhatsApp en Codex krijg je een code om in te voeren. Voor Telegram-chats en Signal-chats scan je een QR-code.

Als de login bij LinkedIn vastloopt, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je kunt verdergaan bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en laat hij zien hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je bij bronnen met een eigen login meteen hier inloggen: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Druk op de inlogknop, bijvoorbeeld **Inloggen met Google**. Of het **Werk** of **Privé** is, hangt af van het adres of de werkruimte waarmee je inlogt. Op het formulier staat welke, met **Wijzigen** ernaast.

Als bij een login niet duidelijk is van wie die is, zoals bij WhatsApp of GitHub, kies je **Werk** met de naam van je bedrijf, of **Privé**. WhatsApp staat standaard op **Privé**. Als een login niet wordt afgerond, behoud je met **Opnieuw proberen** je keuze en log je in op hetzelfde account.

Na het inloggen laat dit formulier zien hoe het is gegaan. Bij GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon staat de code hier ook.

Als LinkedIn of X nog op je login wacht, blijft de eigen code of status van de andere koppeling zichtbaar. Druk op **Terug** in dat formulier om verder te gaan met de login die wacht. Als je een andere bron wilt toevoegen die ook op je Machine wordt ingesteld, moet je eerst de wachtende installatie afronden of stoppen.

Op je eigen computer loggen dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen hebben ook een andere optie, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron open je hetzelfde formulier. Dat geldt ook voor **Opnieuw koppelen** en **Afronden** onder **Wacht op jou**. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**: in het menu staan al je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. To-do's voor werk wachten tot je werkdagen. In een Werk-Fleet ziet je team het [klantwerk dat je deelt](team-graph.md). Privé blijft van jou.

Bij mail en agenda van Google en Microsoft wordt dit bepaald aan de hand van het adres, als dat duidelijk is: een mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Als dit niet duidelijk is, wordt het één keer gevraagd, meteen nadat je inlogt. Met **Wijzigen** stel je het zelf in. Als de mail later aangeeft dat het anders zit, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (die worden to-do's), acties uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Afspraken lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**. De tweede werkt alleen als de [login schrijfrechten heeft](google-calendar.md#what-it-can-do).
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Opmerkingen en gedeelde documenten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Als je beide mogelijkheden wilt stoppen, ontkoppel je de bron. Bij een chat, een taakapp en Obsidian is alleen de tweede schakelaar beschikbaar. Alles wat ze binnenhalen, wordt altijd opgehaald.

Als de eerste schakelaar uitstaat, wordt er niets gesynchroniseerd. Als de tweede uitstaat, leest, schrijft of wijzigt je Machine er nooit iets mee. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron en kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengehaald, blijft staan. Er zijn twee uitzonderingen, die ook in het venster worden vermeld: de notities uit een Obsidian-kluis en de eigen kopie van je Telegram- of Signal-chats worden van je Machine verwijderd.

Wil je die gegevens ook verwijderen, kies dan **Ontkoppelen en de gegevens verwijderen**. Je kunt ook later **Gegevens verwijderen** kiezen onder **Onlangs ontkoppeld**. Je Machine laat eerst zien hoeveel berichten en to-do's worden verwijderd. Een to-do die ook op een andere koppeling is gebaseerd, of die je zelf hebt geschreven, behoudt de titel en de bestanden die je hebt toegevoegd. De tekst, het concept en de resultaten worden verwijderd. Een concept dat je hebt aangepast of goedgekeurd, blijft staan.

Informatie die je Machine heeft geleerd, blijft staan als je die ook ergens anders hebt genoemd: in een andere to-do, in een chat of in een bericht dat blijft staan. Google Docs-koppelingen die met een Gmail-login lezen, stoppen ook, maar behouden wat ze hebben binnengehaald totdat je ook daarvoor **Gegevens verwijderen** kiest.

Er verandert niets aan het account zelf of aan wat je met een Werk-Fleet hebt gedeeld. Een veiligheidskopie blijft 7 dagen op je Machine staan. Daarna wordt die ook verwijderd.

Oude back-ups bevatten de gegevens nog. Als je er een terugzet, komen de gegevens dus terug. Na de volgende nachtelijke back-up worden ze opnieuw verwijderd. Als je het account opnieuw koppelt, leest je Machine de afgelopen dagen opnieuw in.

Bij veel berichten kan dit een uur duren. Je Machine blijft doorwerken en gaat na een herstart verder.

Op een gehoste Machine duurt het ontkoppelen van Google Meet, Google Tasks, Slack, Zoom, Stripe en Salesforce een minuut of twee. Bij een Google- of Microsoft-account dat meerdere koppelingen delen, staat **Ontkoppelen ↗**. Daarmee open je je installatiepagina. Bij Google Docs, Microsoft OneDrive, Teams en To Do staat **Verwijderen ↗**. Daarmee open je de bijbehorende rij op je installatiepagina.

Onder **Onlangs ontkoppeld** staan de koppelingen waarvan de gegevens nog hier staan, en de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd.

Tot de dienst de ontkoppeling bevestigt, staat er ‘In behandeling’ en blijft je Machine het proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink tijdens het inloggen bij sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Je vindt ze dan onder **Logins**. Als een site je Machine uitlogt, kan die met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. Met **Opslaan als** begin je aan de kant van de to-do zelf. Met **Andere naam…** geef je de login een eigen naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het venster één keer welk account je wilt gebruiken en onthoudt het je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende categorie. Je kunt die categorie op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een categorie kiest. Een to-do die een login gebruikt, kiest opnieuw zodra je de categorie ervan wijzigt.

Met **Importeren** haal je logins binnen uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en staat meteen in het venster, net als bij Doe het voor een to-do. Log daar in. Je Machine gaat daarna verder met exporteren. Eén regel vertelt wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass mailt een bevestigingslink voor de export. Je Machine start die één keer, opent de link zelf zodra de mail binnen 10 minuten in een gekoppelde mailbox aankomt en vraagt je anders om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt de weergave in op het invoerveld. Als de pagina er anders uitziet dan verwacht, krijg je de stappen om het handmatig af te ronden te zien. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies dat bestand. Als `op` van 1Password is ingelogd op je Machine, haalt hij de gegevens daar op (en die van `lpass` van LastPass ook).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, voert je hoofdwachtwoord nooit in of leest het nooit uit en laat de pagina nooit aan de assistent zien. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het eigen webadres: dezelfde site, `https` en poort. Niet voor een adres dat erop lijkt en niet voor een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat hij daarbij heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de bron leest en wat je ermee kunt versturen.
