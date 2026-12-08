---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: hoe het ermee gaat, een nieuwe toevoegen of er een ontkoppelen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, opent als eerste. Elke bron staat op een eigen regel: hoe het ermee gaat (Verbonden, Wacht op de eerste synchronisatie, Wordt automatisch opnieuw gekoppeld of Hulp nodig) en wat er recent is binnengekomen. Tik erop om de kaart met **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de recentste is, wordt als probleem getoond, met het tijdstip waarop het opnieuw wordt geprobeerd.

De aantallen laten alles zien wat de bron heeft binnengehaald, ook de [geschiedenis](history.md), wat er in de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda worden de afspraken geteld.

Elke bron is genoemd naar het account, zoals de dienst dat zelf noemt: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als die niet al in de naam staat. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat er ook bij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat in één regel wat er wordt binnengehaald en, als de bron ook acties kan uitvoeren, dat dit alleen gebeurt nadat je op **Versturen** drukt of het goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staat een optie voor andere bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server leest meetings en staat daarom onder Agenda.

Elke soort biedt alleen bronnen van die soort. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onder elke soort staat **Mis je een bron? Vraag ernaar.** Zolang het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron staat ook in de eigen groep, met het label **Voorgesteld**. Je Machine telt dit op je Machine; er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor de chats en onder **Meetings** als **Teams-meetings** voor de meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

In de lijst staat bij een bron die je al hebt gekoppeld dat die gekoppeld is, met het account. Selecteer de bron om er nog een naast toe te voegen: in het formulier staat dat je er een toevoegt en een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met het bedrijf of **Privé** (bij e-mail en agenda's wordt dit alleen gevraagd als het adres dit niet aangeeft) en druk op **Koppelen**. Bij een site als LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. Bij GitHub, WhatsApp en Codex krijg je een code om in te voeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder vanaf dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en laat hij zien hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je bij bronnen met een eigen login hier inloggen: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, bijvoorbeeld **Inloggen met Google**. Je komt terug bij dit formulier, waar je ziet hoe het is gegaan. De code voor GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon wordt hier ook weergegeven.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld: druk de eerste keer op **Koppel deze Machine**. Bij sommige bronnen kun je ook op een andere manier koppelen, bijvoorbeeld met je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron en onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**: het menu bevat elk van je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werkgerelateerde to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Anders wordt het één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je dit zelf in. Als later uit de e-mail blijkt dat het anders zit, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan informatie binnenhalen (wat binnenkomt, wordt omgezet in to-do's), acties uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de naam die de bron zelf gebruikt:

- E-mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan: als je beide mogelijkheden wilt stoppen, moet je de bron ontkoppelen. Bij een chat, een takenapp en Obsidian is er alleen een schakelaar voor de tweede mogelijkheid: wat ze binnenhalen, komt altijd binnen.

Als de eerste schakelaar uitstaat, wordt er niets gesynchroniseerd. Als de tweede uitstaat, leest, schrijft of wijzigt je Machine nooit iets via die bron. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron, ga naar **Details** en kies **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine staat bij een bron waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Hiermee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Totdat de dienst dit bevestigt, staat er In behandeling en blijft je Machine het proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Ze staan dan onder **Logins**. Als een site je Machine uitlogt, logt hij met één tik weer in. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. Met **Opslaan als** kies je de categorie van de to-do zelf. Met **Andere naam…** geef je die zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het die keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt de categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een categorie kiest. Als je de categorie wijzigt, kiest een to-do die deze login gebruikte opnieuw een account.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het dialoogvenster, net als bij **Doe het** van een to-do. Log daar in. Je Machine klikt vervolgens door naar de export. In één regel staat wat je zelf nog moet doen, bijvoorbeeld je hoofdwachtwoord invoeren. LastPass mailt een link om de export te bevestigen. Je Machine start de export één keer, opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt, en vraagt je anders om de export opnieuw te bevestigen en uit te voeren. Op een telefoon zoomt de weergave in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan worden de stappen getoond om de export handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en selecteer dat bestand. Als `op` van 1Password is ingelogd op je Machine, leest hij de gegevens daaruit in plaats daarvan (dat geldt ook voor `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent: je typt het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een vergelijkbaar adres en niet op een ander subdomein.

## Controles

Onder **Checks** zie je hoe je Machine binnenkomende informatie leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de koppeling leest en kan versturen.
