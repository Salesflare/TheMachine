---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## Hoe het ermee gaat

Het tabblad **Koppelingen** toont je bronnen per type, met **Logins** en **Checks** onder een lijn. Tik op je telefoon op een type om het te openen, en op **Koppelingen** om terug te gaan. Een type met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een rij met de status (Verbonden, Wacht op de eerste synchronisatie, Automatisch opnieuw koppelen of Heeft je hulp nodig) en wat er recent is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de laatste is, wordt als probleem getoond, met het tijdstip waarop opnieuw wordt geprobeerd.

De aantallen tonen alles wat de bron heeft binnengehaald, inclusief de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken.

Elke bron is genoemd naar het account, zoals de dienst het noemt: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, en ook het adres of de gebruikersnaam als die niet al in de naam staat. Als twee bronnen van hetzelfde type dezelfde naam hebben, staat erbij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat die binnenhaalt en, als de bron acties kan uitvoeren, dat dit alleen gebeurt nadat je op **Versturen** drukt of toestemming geeft.

## Een bron toevoegen

Open een type (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onderaan de lijst als er nog geen bron is gekoppeld. Onderaan vind je altijd een algemene optie: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server leest meetings en staat daarom onder Agenda.

Elk type biedt alleen bronnen die erbij passen. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elk type eindigt met **Mis je een bron? Vraag ernaar.** Als het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat in één regel: mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Je Machine telt deze gegevens op je Machine; er wordt niets vanaf verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Als je de ene koppelt, wordt de andere dus ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Kies de bron om er nog een naast te zetten. In het formulier staat dat je een extra bron toevoegt en staat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres, kies **Werk** met het bijbehorende bedrijf of **Privé**, en druk op **Koppelen**. Bij e-mail en agenda's wordt hier alleen om gevraagd als het adres geen uitsluitsel geeft. Voor een site als LinkedIn of X opent de login in de browser van je Machine. Daarna gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open dan opnieuw **Koppelingen**, op welk apparaat dan ook. Je gaat verder waar je gebleven was. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de inlogknop, zoals **Inloggen met Google**. Je keert terug naar het formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code ook hier.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron wordt als werk (voor een bedrijf dat je opgeeft) of privé geregistreerd. Je kunt dit wijzigen onder **Details**. Het menu toont al je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit op basis van het adres heeft bepaald. To-do's voor werk wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-maildienst zoals Gmail of Outlook.com betekent privé, het domein van je team betekent werk. Anders wordt er één keer om gevraagd, direct nadat je inlogt. Met **Wijzigen** stel je het zelf in. Als mail later aangeeft dat het om de andere categorie gaat, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (die vervolgens to-do's worden), acties uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je toestemming hebt gegeven), of allebei. Onder **Details** vind je voor elke bron een schakelaar, met de eigen omschrijving:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Reacties en vermeldingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide functies stoppen, koppel de bron dan los. Bij een chat, een taak-app en Obsidian is alleen de tweede schakelaar beschikbaar. Wat deze bronnen binnenhalen, wordt altijd binnengehaald.

Als de eerste schakelaar uitstaat, wordt er niet gesynchroniseerd. Als de tweede uitstaat, leest, maakt of wijzigt je Machine er niets mee. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron en ga naar **Details**. Kies daarna **Ontkoppelen**. De bron wordt niet meer gelezen, maar wat al is binnengehaald blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Tot de dienst dit bevestigt, staat er In behandeling en blijft de Machine het proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elke bron staat onder het eigen type: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Je vindt de sites daarna onder **Logins**. Als een site je Machine uitlogt, kan die met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** gebruikt standaard de categorie van de to-do. Met **Andere naam…** geef je zelf een naam op. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt de categorie daar altijd wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een categorie kiest. Na een wijziging van de categorie kiest een to-do die een login gebruikte opnieuw een account.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies een optie:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina opent in de browser van je Machine en wordt direct in het dialoogvenster getoond, net als bij **Doe het** van een to-do. Log daar in en je Machine klikt verder naar de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass e-mailt een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf als de mail binnen 10 minuten aankomt in een gekoppelde mailbox. Anders vraagt je Machine je om de export opnieuw te bevestigen en uit te voeren. Op een telefoon zoomt de weergave in op het invoerveld. Ziet de pagina er anders uit dan verwacht, dan zie je in plaats daarvan de stappen om het zelf af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies daarna dat bestand. Als `op` van 1Password op je Machine is ingelogd, leest je Machine de gegevens daar vandaan (dat geldt ook voor `lpass` van LastPass).
- **Uit een exportbestand**: een CSV uit 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit namens jou in bij je wachtwoordmanager, voert je hoofdwachtwoord nooit in en leest het nooit. Ook toont je Machine de pagina niet aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het eigen webadres: dezelfde site, `https` en poort. Niet voor een adres dat erop lijkt en ook niet voor een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de bron leest en kan versturen.
