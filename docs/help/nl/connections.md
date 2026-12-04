---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het met elke bron gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een streep. Tik op een telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een eigen rij met de status (Verbonden, Wacht op de eerste synchronisatie, Bezig met automatisch opnieuw koppelen of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik op een bron om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de nieuwste is, wordt als probleem getoond, met het tijdstip waarop er opnieuw wordt geprobeerd.

De aantallen laten alles zien wat de bron heeft binnengebracht, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken mee.

Elke bron is vernoemd naar het account, zoals de dienst het noemt: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-chat is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als die niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat in één regel wat hij binnenbrengt en, als je er iets mee kunt doen, dat hij pas iets doet nadat je op **Versturen** drukt of het goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder aan de lijst als er nog geen bron is gekoppeld. Helemaal onderaan vind je een optie voor andere bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort biedt alleen bronnen die daarbij passen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Mis je een bron? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron te koppelen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in zijn eigen groep staan, met de aanduiding **Voorgesteld**. Deze informatie wordt op je Machine verzameld en blijft daar. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor de chats en onder **Meetings** als **Teams-meetings** voor de meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Kies de bron om er nog een naast te zetten: het formulier vermeldt dat en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met de naam van je bedrijf of **Privé**. Bij e-mail en agenda's wordt hier alleen om gevraagd als het adres niet duidelijk maakt wat je moet kiezen. Druk daarna op **Koppelen**. Bij een site als LinkedIn of X wordt de login geopend in de browser van je Machine. Als je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder waar je was gebleven. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en laat hij zien hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je keert terug naar het formulier, waar je ziet hoe het is gegaan. De codes voor GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon worden hier ook getoond.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen hebben ook een andere manier, bijvoorbeeld via je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron en onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. **Geschat** betekent dat je Machine dit op basis van het adres heeft bepaald. To-do's voor werk wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit bepaald aan de hand van het adres, als dat duidelijk is: een e-maildienst zoals Gmail of Outlook.com is privé, het domein van je team is werk. Anders wordt het je één keer gevraagd, direct nadat je bent ingelogd. Met **Wijzigen** stel je het zelf in. Als later uit je e-mail blijkt dat het anders zit, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan signalen binnenbrengen (wat er binnenkomt, wordt omgezet in to-do's), dingen doen voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd) of allebei. Als een bron beide mogelijkheden heeft, vind je onder **Details** voor elk een schakelaar: **Brengt signalen binnen** en **Kan dingen doen**. Eén daarvan blijft altijd ingeschakeld. Wil je beide uitzetten, koppel de bron dan los. Bij een chat, Todoist en Microsoft To Do is alleen **Kan dingen doen** beschikbaar.

Als **Brengt signalen binnen** uitstaat, wordt de bron niet gesynchroniseerd. Als **Kan dingen doen** uitstaat, leest, schrijft of wijzigt je Machine er niets mee.

## Een bron verwijderen

Open de bron en ga naar **Details**. Kies daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengebracht, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Tot de dienst de verwijdering bevestigt, staat er In behandeling en blijft je Machine het proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elke bron staat onder zijn eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. De login staat dan onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. Met **Opslaan als** begin je bij de kant van de to-do zelf. Met **Andere naam…** geef je die zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende kant. Je kunt de kant daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een optie kiest. Een to-do die een login gebruikte, vraagt je opnieuw om er een te kiezen als je de bijbehorende kant wijzigt.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en is direct in het dialoogvenster te zien, net als bij **Doe het** voor een to-do. Log daar in. Je Machine gaat daarna verder met de export. In één regel staat wat je nog moet doen, bijvoorbeeld je hoofdwachtwoord invoeren. LastPass mailt een link om de export te bevestigen. Je Machine start de export één keer en opent de link zelf als de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders wordt je gevraagd de export opnieuw te bevestigen en uit te voeren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Als de pagina er anders uitziet dan verwacht, worden in plaats daarvan de stappen getoond om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies dat bestand. Als `op` van 1Password op je Machine is ingelogd, leest je Machine de gegevens daar vandaan (dat geldt ook voor `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en laat de pagina nooit aan de assistent zien. Je typt het wachtwoord zelf op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het bijbehorende webadres: dezelfde site, `https` en poort. Niet voor een vergelijkbaar adres of een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende informatie leest: recente controles en wat elke controle heeft gevonden. Bekijk [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de bron leest en wat hij kan versturen.
