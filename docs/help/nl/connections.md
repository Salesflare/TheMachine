---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort. Onder een scheidingslijn vind je **Logins** en **Checks**. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die aandacht nodig heeft, wordt als eerste geopend. Elke bron staat op een rij met de status (Connected, Waiting for first sync, Reconnecting automatically of Needs your help) en wat er recent is binnengekomen. Tik erop om de kaart en **Details** te openen.

Een mislukte synchronisatie die later is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de meest recente is, wordt als probleem getoond, met het tijdstip waarop het opnieuw probeert.

Een koppeling die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone uitleesbeurten. Als er meer binnen te halen is, kan hij sneller lezen. Als er bij meerdere uitleesbeurten niets nieuws binnenkomt, gaat hij weer terug naar zijn gebruikelijke tempo. Werkt de code niet meer, bijvoorbeeld na een update, dan stopt alleen die koppeling. Op de kaart staat **De code moet worden bijgewerkt**. Vraag The Machine in de chat om dit op te lossen. Daarna leest hij vanzelf weer.

De aantallen laten alles zien wat hij heeft binnengehaald, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda worden afspraken geteld.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, met daarnaast het adres of de gebruikersnaam als dat niet al in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij wat ze van elkaar onderscheidt, zoals Slack of X, of het adres van de werkruimte.

Elke bron vermeldt in één regel wat hij binnenhaalt en, als hij acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. De optie voor andere bronnen staat onderaan: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server leest meetings en staat daarom onder Agenda.

Elke soort toont alleen bronnen die daarbij horen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Een bron gevonden die ontbreekt? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in zijn eigen groep staan, met het label **Voorgesteld**. Je Machine telt deze gegevens op je Machine. Er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Koppel je de ene, dan is de andere ook gekoppeld.

Een bron die je al hebt gekoppeld, wordt met het bijbehorende account in de lijst getoond. Kies die bron om er nog een naast toe te voegen. Het formulier vermeldt dat en bevat een link naar de bron die je al hebt.

Vul de gevraagde gegevens in, zoals een sleutel of adres, kies **Werk** met het bijbehorende bedrijf of **Privé**, en druk op **Koppelen**. Bij e-mail en agenda wordt dit alleen gevraagd als het adres geen uitsluitsel geeft. Bij een site zoals LinkedIn of X opent de login in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Telegram-chats en Signal-chats tonen een QR-code om te scannen.

Loopt de login van LinkedIn vast? Kies **Gebruik de browser van je Machine** om verder te gaan waar je gebleven was.

Met **Annuleren** stop je het toevoegen. Ben je gestopt voordat het klaar was? Open **Koppelingen** opnieuw op een apparaat naar keuze. Je gaat dan verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine meteen met lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier meteen inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, bijvoorbeeld **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code hier ook.

Als LinkedIn of X nog op je login wacht, blijft de eigen code of het resultaat van de andere koppeling zichtbaar. Druk in dat formulier op **Terug** om verder te gaan met de login die nog wacht. Probeer je een andere bron toe te voegen die de installatie ook op je Machine uitvoert, dan vraagt die je om de andere installatie af te ronden of te stoppen.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron open je hetzelfde formulier. Dat geldt ook voor **Opnieuw koppelen** en **Afronden** onder **Wacht op jou**. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**. Het menu toont je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. To-do's voor werk wachten tot je werkdagen.

Bij e-mail en agenda van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Anders wordt het je één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je dit zelf in. Staat er later in de mail dat het om de andere optie gaat, dan vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt een to-do), acties uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de bewoordingen van die bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide mogelijkheden stoppen, koppel de bron dan los. Bij een chat, een takenapp en Obsidian is alleen de tweede schakelaar beschikbaar. Alles wat ze binnenhalen, komt dus altijd binnen.

Met de eerste schakelaar uit wordt er niet gesynchroniseerd. Met de tweede uit leest, schrijft of wijzigt je Machine er nooit iets. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je de schakelaar aanzet.

## Een bron verwijderen

Open de bron en kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer uitgelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine duurt het een minuut of twee voordat Google Meet, Google Tasks, Slack, Zoom, Stripe en Salesforce zijn ontkoppeld. Bij een Google- of Microsoft-account dat door meerdere koppelingen kan worden gedeeld, staat **Ontkoppelen ↗**. Hiermee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip waarop dat is gebeurd. Zolang de dienst de ontkoppeling nog niet heeft bevestigd, staat er Pending en blijft je Machine het opnieuw proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elke bron staat onder zijn eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink voor sites zoals LinkedIn of X tijdens het inloggen **Bewaren voor de volgende keer** aan. Ze staan dan onder **Logins**. Als een site je Machine uitlogt, logt hij met één tik weer in. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint bij de eigen kant van de to-do. Met **Andere naam…** geef je die zelf een naam. Een to-do logt in met het account dat erbij past. Is dat niet duidelijk, dan vraagt het dialoogvenster één keer welk account je wilt gebruiken. Dat wordt onthouden voor die to-do.

Onder **Logins** staat elke site één keer, met daaronder de accounts: de gebruikersnaam en een menu met de bijbehorende categorie. Je kunt die categorie daar op elk moment wijzigen. Logins die zijn opgeslagen voordat accounts beschikbaar waren, tonen **Werk of privé?** totdat je een optie kiest. Een to-do die een login heeft gebruikt, vraagt opnieuw om een keuze als je de categorie wijzigt.

Met **Importeren** haal je logins binnen vanuit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het dialoogvenster, net als bij **Doe het** van een to-do. Log daar in. Je Machine gaat daarna verder met de export. Eén regel vertelt je wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt een bevestigingslink voor de export per e-mail. Je Machine start de export één keer en opent de link zelf zodra de mail binnenkomt in een gekoppelde mailbox, binnen 10 minuten. Gebeurt dat niet, dan vraagt hij je om de export opnieuw te bevestigen en te starten. Op een telefoon zoomt het scherm in op het veld waarin je moet typen. Ziet de pagina er anders uit dan verwacht, dan zie je in plaats daarvan de stappen om de export zelf af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies daarna dat bestand. Als `op` van 1Password is ingelogd op je Machine, leest hij de gegevens daar vandaan (ook `lpass` van LastPass).
- **Uit een exportbestand**: een CSV van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat hij leest en wat hij kan versturen.
