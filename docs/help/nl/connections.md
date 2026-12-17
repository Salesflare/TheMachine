---
title: Koppelingen
area: connections
summary: Je bronnen op één plek: bekijk hoe het ermee gaat, voeg er een toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort. Onder een scheidingslijn staan **Logins** en **Checks**. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een eigen regel: hoe het ermee gaat (Verbonden, Wacht op eerste synchronisatie, Bezig met automatisch opnieuw koppelen of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik erop om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukking die nog steeds de meest recente is, wordt als probleem getoond, met het tijdstip waarop de bron het opnieuw probeert.

Een koppeling die je Machine heeft gemaakt, wacht minstens een minuut tussen gewone uitleesacties. Hij kan sneller lezen als er meer binnen te halen is. Als er bij meerdere uitleesacties niets nieuws binnenkomt, keert hij terug naar het gebruikelijke tempo.

De aantallen laten alles zien wat is binnengekomen, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Een agenda telt de afspraken.

Elke bron is genoemd naar het account, zoals de dienst het noemt: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, en ook het adres of de gebruikersnaam als die nog niet in de naam staat. Heb je twee bronnen van dezelfde soort met dezelfde naam, dan staat er ook bij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat er binnenkomt en, als de bron acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** hebt gedrukt of de actie hebt goedgekeurd.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Helemaal onderaan staat een optie voor alles wat niet in de lijst staat: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server leest meetings, dus die staat onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Mis je een bron? Vraag erom.** Als het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Je Machine telt dit op je Machine; er gaat niets naar buiten. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Koppel je de ene, dan wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Kies de bron om er nog een naast te zetten. Het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul in wat de bron nodig heeft, zoals een sleutel of adres. Kies **Werk** met het bijbehorende bedrijf of **Privé**. Bij e-mail en agenda's wordt dit alleen gevraagd als het niet uit het adres blijkt. Druk daarna op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het proces vanzelf verder. GitHub, WhatsApp en Codex tonen een code om in te voeren. Voor Telegram-chats en Signal-chats krijg je een QR-code om te scannen.

Als de login bij LinkedIn vastloopt, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine meteen met lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de inlogknop, zoals **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hier ook hun code.

Als LinkedIn of X nog op je login wacht, toont de andere koppeling nog steeds de eigen code of het resultaat. Druk op **Terug** in dat formulier om verder te gaan met de login die nog wacht. Als je een andere bron probeert toe te voegen die de installatie ook op je Machine uitvoert, vraagt die je om de andere installatie af te ronden of te stoppen.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (voor een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**. Het menu toont al je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit op basis van het adres heeft gekozen. Werkgerelateerde to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt de instelling afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Anders wordt het één keer gevraagd, meteen na het inloggen. Met **Wijzigen** stel je het zelf in. Als de e-mail later aangeeft dat het om het andere gaat, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt een to-do), dingen doen voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- E-mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide mogelijkheden stoppen, koppel de bron dan los. Bij een chat, een takenapp en Obsidian is er alleen een schakelaar voor de tweede mogelijkheid. Alles wat ze binnenhalen, komt dus altijd binnen.

Als de eerste schakelaar uitstaat, wordt de bron niet gesynchroniseerd. Staat de tweede uit, dan leest, maakt of wijzigt je Machine er nooit iets mee. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron en kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengekomen, blijft staan. Op een gehoste Machine staat bij een bron waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je in de afgelopen 30 dagen hebt verwijderd, met het tijdstip erbij. Tot de dienst de verwijdering bevestigt, staat er In behandeling en blijft je Machine het opnieuw proberen. Een Google-account staat maar één keer in de lijst, ook als Google Meet of Docs een eigen login had. Elke bron staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink **Bewaren voor de volgende keer** aan wanneer je inlogt bij sites zoals LinkedIn of X. Je vindt de opgeslagen logins daarna onder **Logins**. Als een site je Machine uitlogt, kan die met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. Met **Opslaan als** begin je bij de categorie van de to-do zelf. Met **Andere naam…** kies je een eigen naam. Een to-do logt in met het account dat erbij past. Als niet duidelijk is welk account dat is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het dat voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt die categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts bestonden, staat **Werk of privé?** totdat je een keuze maakt. Een to-do die een login gebruikte, kiest opnieuw nadat je de categorie ervan wijzigt.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het dialoogvenster, net als bij Doe het van een to-do. Log daar in en je Machine klikt door naar de export. Er staat in één regel wat je nog zelf moet doen, zoals je hoofdwachtwoord invoeren. LastPass e-mailt een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt je Machine je om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt het scherm in op het invoerveld. Ziet de pagina er anders uit dan verwacht, dan worden de stappen getoond om de export handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies daarna dat bestand. Als de `op` van 1Password is ingelogd op je Machine, leest die de gegevens daar vandaan (`lpass` van LastPass ook).
- **Uit een exportbestand**: een CSV van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit namens jou in bij je wachtwoordmanager, voert je hoofdwachtwoord nooit in en leest het nooit. De assistent krijgt de pagina ook nooit te zien: je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen ingevuld op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een vergelijkbaar adres en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine leest wat er binnenkomt: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte. Daarin staat wat de koppeling leest en wat hij kan versturen.
