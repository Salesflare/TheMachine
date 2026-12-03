---
title: Koppelingen
area: connections
summary: Je bronnen op één plek: hoe het ermee gaat, een nieuwe toevoegen of een bron ontkoppelen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een eigen regel: hoe het ermee gaat (Verbonden, Wacht op eerste synchronisatie, Opnieuw verbinden of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik op een bron om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukking die nog steeds de meest recente is, wordt als probleem weergegeven, met het tijdstip van de volgende poging.

De aantallen laten zien wat de bron allemaal heeft binnengebracht, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda worden de afspraken geteld.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als die niet al in de naam staat. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat er ook bij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat in één regel wat die binnenbrengt en, als je ermee kunt handelen, dat dit pas gebeurt nadat je op **Versturen** hebt gedrukt of de actie hebt goedgekeurd.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staat een optie voor de overige bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Bij elke soort staat onderaan **Mis je een bron? Vraag ernaar.** Als het formulier voor een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat in één regel, bijvoorbeeld e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Je Machine telt dit op je Machine; er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer vermeld: onder **Chat** voor de chats en onder **Meetings** als **Teams-meetings** voor de meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Kies de bron om er nog een naast te zetten. Het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul de benodigde gegevens in, zoals een sleutel of adres, kies **Werk** met de naam van je bedrijf of **Privé** (bij e-mail en agenda's wordt dit alleen gevraagd als het adres het niet aangeeft) en druk op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. Bij GitHub, WhatsApp en Codex krijg je een code om in te voeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw op een apparaat naar keuze. Je gaat dan verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je komt terug bij dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hier ook hun code.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen hebben ook een andere methode, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werk-to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Anders wordt er één keer naar gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je dit zelf in. Als later uit de e-mail blijkt dat het andersom is, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan signalen binnenbrengen (wat binnenkomt, wordt omgezet in to-do's), dingen doen voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Als de bron beide kan, staat er onder **Details** een schakelaar voor elk: **Brengt signalen binnen** en **Kan dingen doen**. Eén ervan blijft aan. Als je beide wilt stoppen, ontkoppel je de bron. Bij een chat is er alleen **Kan dingen doen**.

Als **Brengt signalen binnen** uitstaat, wordt er niets gesynchroniseerd. Als **Kan dingen doen** uitstaat, leest, schrijft of wijzigt je Machine er nooit iets mee.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat die al heeft binnengebracht, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Hiermee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Totdat de dienst dit bevestigt, staat er In behandeling en blijft je Machine het opnieuw proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink **Bewaren voor de volgende keer** aan als je inlogt bij sites zoals LinkedIn of X. Ze staan dan onder **Logins**. Als een site je Machine uitlogt, kan je Machine met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. Met **Opslaan als** begin je bij de kant van de to-do zelf. Met **Andere naam…** geef je een eigen naam op. Een to-do logt in met het account dat erbij past. Als niet duidelijk is welk account dat is, vraagt het venster één keer welke je wilt gebruiken en onthoudt het die keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt de categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts werden toegevoegd, staat **Werk of privé?** totdat je een keuze maakt. Een to-do die een login gebruikte, vraagt opnieuw om een account als je de categorie ervan wijzigt.

Met **Importeren** haal je logins op uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en verschijnt direct in het venster, net als bij **Doe het** van een to-do. Log daar in. Je Machine klikt daarna verder naar de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt je Machine je om de export opnieuw te bevestigen en te starten. Op een telefoon zoomt de weergave in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan worden in plaats daarvan de stappen getoond om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer vanuit de 1Password-app op een computer een CSV-bestand en kies daarna dat bestand. Als `op` van 1Password op je Machine is ingelogd, haalt je Machine de gegevens daar vandaan (dat geldt ook voor `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit namens jou in bij je wachtwoordmanager, voert je hoofdwachtwoord nooit in of leest het uit, en toont de pagina niet aan de assistent. Je typt het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met wat de bron leest en wat die kan versturen.
