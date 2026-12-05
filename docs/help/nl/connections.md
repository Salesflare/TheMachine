---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op een telefoon op een soort om die te openen. Tik op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een eigen regel, met de status (Verbonden, Wacht op eerste synchronisatie, Wordt automatisch opnieuw gekoppeld of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik op een bron om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de laatste is, wordt als probleem getoond, met het tijdstip waarop de volgende poging plaatsvindt.

De aantallen laten alles zien wat de bron heeft binnengebracht, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken mee.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of de persoon van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, gevolgd door het adres of de gebruikersnaam als die niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij hoe je ze uit elkaar kunt houden, bijvoorbeeld Slack of X, of het adres van de werkruimte.

Elke bron vermeldt ook in één regel wat hij binnenbrengt en, als hij acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan vind je de opties voor overige bronnen: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Mis je een bron? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Je Machine telt deze gegevens op je Machine. Er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams wordt twee keer getoond: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Koppel je de ene, dan wordt de andere ook gekoppeld.

In de lijst zie je welke bronnen je al hebt gekoppeld, met het bijbehorende account. Kies zo'n bron om er nog een naast te zetten. Het formulier vermeldt dat en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met de naam van het bedrijf, of **Privé**. Bij e-mail en agenda's wordt dit alleen gevraagd als het adres het niet duidelijk maakt. Druk daarna op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Daarna gaat alles vanzelf verder zodra je bent ingelogd. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram-chats en Signal-chats verschijnt een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder waar je was gebleven. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de inlogknop, bijvoorbeeld **Inloggen met Google**. Je komt terug bij dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hier ook hun code.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**: het menu toont elk bedrijf, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit op basis van het adres heeft bepaald. Werk-to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit bepaald aan de hand van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Anders wordt het één keer gevraagd, meteen nadat je inlogt. Met **Wijzigen** stel je het zelf in. Ziet je e-mail later dat het om de andere categorie gaat, dan vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan signalen binnenbrengen (wat binnenkomt, wordt een to-do), acties uitvoeren voor je to-do's (een document lezen, of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Als hij allebei kan, vind je onder **Details** voor elk een schakelaar: **Brengt signalen binnen** en **Kan dingen doen**. Eén ervan blijft altijd aan. Zet ze allebei uit door de bron te ontkoppelen. Een chat, Todoist, Microsoft To Do, Google Tasks en Obsidian hebben alleen **Kan dingen doen**.

Als **Brengt signalen binnen** uitstaat, wordt er niets gesynchroniseerd. Als **Kan dingen doen** uitstaat, leest, maakt of wijzigt je Machine er niets mee. Bij Obsidian staat **Kan dingen doen** uit totdat je het aanzet.

## Een bron verwijderen

Open de bron en ga naar **Details**. Kies daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengebracht, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina wordt beheerd (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Zolang de dienst dit nog niet heeft bevestigd, staat er In behandeling en blijft je Machine het opnieuw proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink **Bewaren voor de volgende keer** aan als je inlogt bij sites zoals LinkedIn of X. Je vindt ze daarna onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint met de categorie van de to-do zelf. Met **Andere naam…** geef je de categorie een eigen naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken. Dat wordt onthouden voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt de categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een categorie kiest. Als je de categorie wijzigt, kiest een to-do die een login gebruikte opnieuw een account.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en staat meteen in het dialoogvenster, net als bij **Doe het** van een to-do. Log daar in. Je Machine klikt door naar de exportpagina. In één regel staat wat jij nog moet doen, zoals je hoofdwachtwoord typen. LastPass stuurt een link om de export te bevestigen. Je Machine start de export één keer en opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Zo niet, dan wordt je gevraagd de export opnieuw te bevestigen en uit te voeren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan zie je in plaats daarvan de stappen om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies dat bestand. Als 1Password's `op` is ingelogd op je Machine, leest hij de gegevens daar vandaan (ook LastPass's `lpass`).
- **Uit een exportbestand**: een CSV uit 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je typt het wachtwoord zelf op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit onderdeel, met informatie over wat je Machine leest en wat hij kan versturen.
