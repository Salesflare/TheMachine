---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk de status van elke bron, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## Hoe het ermee staat

Op het tabblad **Koppelingen** staan je bronnen per soort, met daaronder **Logins** en **Checks**. Tik op je telefoon op een soort om die te openen, en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een rij: de status (Verbonden, Wacht op de eerste synchronisatie, Bezig opnieuw te koppelen of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik op een bron om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de meest recente is, wordt als probleem weergegeven, met het tijdstip waarop de bron het opnieuw probeert.

De aantallen laten zien wat de bron allemaal heeft binnengebracht, ook in de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken.

Elke bron is genoemd naar het account, zoals de dienst dat weergeeft: je e-mailadres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het e-mailadres of de gebruikersnaam als dat niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat erbij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat hij binnenbrengt en, als hij acties kan uitvoeren, dat hij dat pas doet nadat je op **Versturen** drukt of toestemming geeft.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog niets is gekoppeld. Onderaan staan de algemene opties: **Andere e-mail** bij E-mail, en **Agendalink (ICS)** en **Andere agenda** bij Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bronnen die erbij horen. Op een gehoste Machine vind je bij **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onderaan elke soort staat **Mis je een bron? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met de aanduiding **Voorgesteld**. Je Machine telt deze gegevens op je Machine; er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Koppel de ene en de andere wordt ook gekoppeld.

Bij een bron die je al hebt gekoppeld, staat dat in de lijst, samen met het account. Kies de bron om er nog een naast te zetten. Dat staat in het formulier, met een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres, kies **Werk** met de naam van je bedrijf of **Privé** (bij mail en agenda's wordt dit alleen gevraagd als het adres niet duidelijk is) en druk op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram-chats en Signal-chats krijg je een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw op een apparaat naar keuze. Je gaat dan verder bij dezelfde stap. Na het koppelen begint je Machine meteen met lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, bijvoorbeeld **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code hier ook.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron en onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit aanpassen onder **Details**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. To-do's voor werk wachten tot je werkdagen.

Bij mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com betekent Privé, en het domein van je team betekent Werk. Anders wordt er één keer naar gevraagd, meteen nadat je bent ingelogd. Je kunt het zelf instellen met **Wijzigen**. Als je mail later iets anders aangeeft, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt aanpassen.

## Mogelijkheden

Een bron kan signalen binnenbrengen (wat binnenkomt, wordt omgezet in to-do's), acties uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of aanpassen nadat je toestemming hebt gegeven), of allebei. Als een bron beide kan, vind je onder **Details** een schakelaar voor elk: **Brengt signalen binnen** en **Kan dingen doen**. Er blijft er altijd minstens één aan. Wil je beide uitzetten, koppel de bron dan los. Bij Chat, Todoist, Microsoft To Do, Google Tasks en Obsidian is alleen **Kan dingen doen** beschikbaar.

Als **Brengt signalen binnen** uitstaat, synchroniseert de bron niet. Als **Kan dingen doen** uitstaat, leest, maakt of wijzigt je Machine er nooit iets mee. Bij Obsidian staat **Kan dingen doen** uit totdat je het aanzet.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. Je Machine stopt met lezen. Wat hij al heeft binnengebracht, blijft staan. Op een gehoste Machine staat bij een bron waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je in de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Tot de dienst de verwijdering bevestigt, staat er In behandeling en blijft je Machine het opnieuw proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Daarna staan ze onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint met de categorie van de to-do zelf. Met **Andere naam…** geef je een eigen naam op. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het venster één keer welk account je wilt gebruiken en onthoudt het dit voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt die categorie daar op elk moment aanpassen. Logins die zijn opgeslagen voordat accounts beschikbaar waren, tonen **Werk of privé?** totdat je een categorie kiest. Als je de categorie wijzigt, kiest een to-do die een login gebruikte opnieuw een login.

Met **Importeren** haal je logins uit een wachtwoordmanager:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en is zichtbaar in het venster, net als bij **Doe het** voor een to-do. Log daar in. Je Machine klikt verder naar de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass mailt een link om de export te bevestigen. Je Machine start de export één keer, opent de link zelf als de mail binnen 10 minuten in een gekoppelde mailbox aankomt en vraagt je anders om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Als de pagina er anders uitziet dan verwacht, worden in plaats daarvan de stappen getoond om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies daarna dat bestand. Als 1Password's `op` is ingelogd op je Machine, haalt hij de gegevens daarvandaan op (en die van LastPass's `lpass` ook).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit namens jou in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je typt het wachtwoord zelf op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente checks en wat elke check heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft in deze sectie een eigen artikel met wat je Machine leest en wat hij kan versturen.
