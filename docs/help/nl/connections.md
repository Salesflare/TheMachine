---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort. Onder een scheidingslijn vind je **Logins** en **Checks**. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een rij, met de status (Connected, Waiting for first sync, Reconnecting automatically of Needs your help) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die later is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de laatste is, wordt als probleem weergegeven, samen met het tijdstip van de volgende poging.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesbeurten. Als er meer binnen te halen is, leest hij sneller. Als meerdere leesbeurten niets nieuws opleveren, gaat hij weer op het gebruikelijke tempo verder. Werkt de code niet meer, bijvoorbeeld na een update, dan stopt alleen die connector. Op de kaart staat **De code moet worden bijgewerkt**. Vraag The Machine in de chat om dit op te lossen. Daarna leest hij vanzelf weer.

De aantallen laten alles zien wat hij heeft binnengehaald, ook zijn [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda gaat het om afspraken.

Elke bron is genoemd naar het account, zoals de dienst het noemt: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als die niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Elke bron geeft ook in één regel aan wat hij binnenhaalt en, als hij ook acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** drukt of toestemming geeft.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onderaan de lijst als er nog niets is gekoppeld. Een optie voor overige bronnen staat als laatste: **Andere e-mail** bij E-mail, en **Agendalink (ICS)** en **Andere agenda** bij Agenda. Exchange Server haalt meetings op en staat daarom bij Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine staan bij **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Een bron missen? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat in één regel, bijvoorbeeld mail van Stripe, Zoom-meetings in je agenda, berichten met een link naar Google Docs of een niet-afgeronde installatie. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Deze tellingen blijven op je Machine; er wordt niets verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Als je de ene koppelt, wordt de andere dus ook gekoppeld.

In de lijst staat welke bronnen je al hebt gekoppeld, met het bijbehorende account. Kies zo'n bron om er nog een naast te zetten. Het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul de gevraagde gegevens in, zoals een sleutel of adres. Kies **Werk** met de naam van het bedrijf, of **Privé**. Bij mail en agenda's wordt hier alleen om gevraagd als het adres dit niet aangeeft. Druk daarna op **Koppelen**. Bij een site als LinkedIn of X opent de login in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram-chats en Signal-chats krijg je een QR-code om te scannen.

Loopt de login bij LinkedIn vast? Kies dan **Gebruik de browser van je Machine** om verder te gaan waar je gebleven was.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw op een apparaat naar keuze. Je gaat verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine meteen met lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine log je hier in bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, bijvoorbeeld **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code hier ook.

Wacht LinkedIn of X nog op je login, dan toont de andere koppeling nog steeds de eigen code of het resultaat. Druk op **Terug** in dat formulier om verder te gaan met de wachtende login. Als je een andere bron wilt toevoegen waarvan de installatie ook op je Machine plaatsvindt, vraagt die of je de wachtende installatie wilt afronden of stoppen.

Op je eigen computer loggen dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. Het menu toont elk bedrijf, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werk-to-do's wachten tot je werkdagen.

Bij Google- en Microsoft-mail en -agenda's wordt dit afgeleid van het adres als dat duidelijk is: een maildienst zoals Gmail of Outlook.com is privé, het domein van je team is werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt bij dat bedrijf ingedeeld.

Anders vraagt je Machine het één keer, meteen nadat je inlogt. Met **Wijzigen** stel je het zelf in. Als je mail later aangeeft dat het andersom is, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen, die to-do's opleveren, dingen doen voor je to-do's, zoals een document lezen of iets versturen, beantwoorden of wijzigen nadat je toestemming geeft, of allebei. Onder **Details** vind je voor elke mogelijkheid een schakelaar, met de benaming die de bron gebruikt:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide mogelijkheden stoppen, ontkoppel de bron dan. Bij een chat, een takenapp en Obsidian is alleen de tweede schakelaar beschikbaar. Alles wat ze binnenhalen, wordt altijd opgehaald.

Als de eerste schakelaar uitstaat, wordt er niet gesynchroniseerd. Als de tweede uitstaat, leest, schrijft of wijzigt je Machine er nooit iets. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron en kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina wordt beheerd (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Totdat de dienst het bevestigt, staat er In behandeling en blijft je Machine het proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites als LinkedIn of X **Bewaren voor de volgende keer** aan. Je vindt ze dan onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. **Opslaan als** begint bij de eigen kant van de to-do. Met **Andere naam…** geef je die zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het die keuze voor de to-do.

Onder **Logins** staat elke site één keer, met daaronder de accounts: de gebruikersnaam en een menu met de bijbehorende kant. Je kunt die op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een keuze maakt. Als je de kant van een gebruikte login wijzigt, kiest de to-do opnieuw.

Met **Importeren** haal je logins op uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina opent in de browser van je Machine, direct in het dialoogvenster, net als bij **Doe het** van een to-do. Log daar in. Je Machine klikt door naar de exportpagina. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt je een link om de export te bevestigen. Je Machine start het proces één keer en opent de link zelf zodra de mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt je Machine je om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan worden de stappen getoond om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer vanuit de 1Password-app op een computer een CSV-bestand en kies dat bestand. Als 1Password's `op` op je Machine is ingelogd, leest hij de gegevens daar vandaan (en die van LastPass's `lpass` ook).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand als je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, voert het hoofdwachtwoord nooit in of leest het uit, en toont de pagina nooit aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen ingevuld op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een vergelijkbaar adres of een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de bron leest en wat hij kan versturen.
