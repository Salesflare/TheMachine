---
title: Koppelingen
area: connections
summary: Je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort. Onder een lijn vind je **Logins** en **Checks**. Tik op een telefoon op een soort om die te openen, en op **Koppelingen** om terug te gaan. Een soort met een bron die aandacht nodig heeft, wordt als eerste geopend. Elke bron staat op een rij met de status (Connected, Waiting for first sync, Reconnecting automatically of Needs your help) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukking die nog steeds de laatste is, wordt als probleem getoond, met het tijdstip waarop de volgende poging plaatsvindt.

De aantallen laten alles zien wat de bron heeft binnengebracht, ook de [geschiedenis](history.md), wat er in de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken mee.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, en ook het adres of de gebruikersnaam als dat niet al in de naam staat. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat er ook bij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat in één regel wat hij binnenbrengt en, als hij ook acties kan uitvoeren, dat hij dat pas doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staan de opties voor andere bronnen: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen bronnen die erbij passen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onderaan elke soort staat **Mis je een bron? Vraag erom.** Zolang een formulier voor een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij, zoals e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. De telling is gebaseerd op gegevens op je Machine; er wordt niets naar buiten gestuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Als je de ene koppelt, wordt de andere dus ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat in de lijst bij het account. Kies die bron om er nog een naast toe te voegen: het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres, kies **Werk** met de naam van je bedrijf of **Privé** (bij e-mail en agenda's wordt dit alleen gevraagd als het adres geen uitsluitsel geeft) en druk op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Daarna gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Bij Telegram- en Signal-chats wordt een QR-code getoond om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op elk apparaat, om verder te gaan bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en laat hij zien hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de inlogknop, bijvoorbeeld **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code hier ook.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. **Guessed** betekent dat je Machine dit heeft afgeleid van het adres. Werkgerelateerde to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-maildienst zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Anders wordt het één keer gevraagd, direct nadat je bent ingelogd. Met **Wijzigen** stel je dit zelf in. Als e-mails later op het andere wijzen, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan signalen binnenbrengen (wat binnenkomt, wordt omgezet in to-do's), acties voor je to-do's uitvoeren (een document lezen of iets versturen, beantwoorden of wijzigen nadat je akkoord hebt gegeven), of allebei. Als een bron beide kan, vind je onder **Details** een schakelaar voor elk: **Brengt signalen binnen** en **Kan dingen doen**. Eén van de twee blijft ingeschakeld. Schakel beide uit door de bron te ontkoppelen. Voor een chat, Todoist, Microsoft To Do en Google Tasks is alleen **Kan dingen doen** beschikbaar.

Als **Brengt signalen binnen** is uitgeschakeld, wordt er niet gesynchroniseerd. Als **Kan dingen doen** is uitgeschakeld, leest, schrijft of wijzigt je Machine er nooit iets mee.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengebracht, blijft bewaard. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina is opgeslagen (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Hiermee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip erbij. Zolang de dienst dit nog niet heeft bevestigd, staat er Pending en blijft je Machine het proberen. Een Google-account wordt één keer getoond, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen **Bewaren voor de volgende keer** aan voor sites zoals LinkedIn of X. Je vindt ze dan onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint bij de eigen kant van de to-do. Met **Andere naam…** geef je de login zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het venster één keer welk account je wilt gebruiken en onthoudt het dit voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende kant. Je kunt die kant op elk moment in het menu wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een keuze maakt. Als je de kant van een login wijzigt, kiest een to-do die de login gebruikte opnieuw.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en is meteen in het venster te zien, net als bij **Doe het** van een to-do. Log daar in; je Machine gaat daarna zelf verder met de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass e-mailt een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt hij je de export opnieuw te bevestigen en uit te voeren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan worden de stappen getoond waarmee je het handmatig kunt afronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer vanuit de 1Password-app op een computer een CSV-bestand en kies dat bestand. Als `op` van 1Password op je Machine is ingelogd, leest hij de gegevens daar vandaan (ook `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand als je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit het hoofdwachtwoord en laat de pagina nooit aan de assistent zien. Je typt het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het eigen webadres: dezelfde site, `https` en poort. Niet voor een vergelijkbaar adres of een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft in dit gedeelte een eigen artikel, met informatie over wat de bron leest en wat hij kan versturen.
