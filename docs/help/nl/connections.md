---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een streep. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, wordt als eerste geopend. Elke bron staat op een rij: hoe het ermee gaat (Verbonden, Wachten op eerste synchronisatie, Automatisch opnieuw koppelen of Hulp nodig) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die later is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de nieuwste is, wordt als probleem getoond, met wanneer er opnieuw wordt geprobeerd.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesacties. Hij kan sneller lezen als er meer binnen te halen is. Als er bij meerdere leesacties niets nieuws binnenkomt, gaat hij weer over op het gebruikelijke tempo.

De aantallen laten alles zien wat hij heeft binnengehaald, ook de [geschiedenis](history.md), wat er in de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda worden de afspraken geteld.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als die niet al in de naam staan. Als twee bronnen van hetzelfde soort dezelfde naam hebben, staat erbij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Elke bron geeft ook in één regel aan wat hij binnenhaalt en, als je er acties mee kunt uitvoeren, dat hij dat alleen doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staan de opties voor andere bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onderaan elke soort staat **Mis je een bron? Vraag ernaar.** Als het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron staat ook in de eigen groep, met het label **Voorgesteld**. Je Machine telt dit op je Machine; er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Kies de bron om er nog een naast te zetten: het formulier geeft dit aan en linkt naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met het bedrijf erbij, of **Privé**. Bij e-mail en agenda's wordt hier alleen om gevraagd als het adres geen uitsluitsel geeft. Druk daarna op **Koppelen**. Bij sites zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat de koppeling automatisch verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Bij Telegram- en Signal-chats scan je een QR-code.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder vanaf dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hun code hier ook.

Op je eigen computer log je bij dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron wordt gerekend als werk, voor een bedrijf dat je opgeeft, of als privé. Je kunt dit wijzigen onder **Details**. Het menu toont elk van je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werk-to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt het bepaald aan de hand van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Anders wordt het één keer gevraagd, meteen nadat je inlogt. Met **Wijzigen** stel je het zelf in. Als latere e-mail iets anders aangeeft, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen, die vervolgens to-do's worden, acties uitvoeren voor je to-do's, zoals een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd, of beide. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Koppel de bron los om beide uit te zetten. Bij een chat, een taakapp en Obsidian is alleen de tweede schakelaar beschikbaar: wat ze binnenhalen, wordt altijd binnengehaald.

Zet je de eerste schakelaar uit, dan wordt er niets gesynchroniseerd. Zet je de tweede uit, dan leest, maakt of wijzigt je Machine er niets mee. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die aanzet.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt dan niet meer gelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login op je installatiepagina wordt beheerd (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Hiermee open je je installatiepagina.

**Onlangs ontkoppeld** toont de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, en wanneer dat is gebeurd. Zolang de dienst het nog niet heeft bevestigd, staat er In behandeling en blijft je Machine het proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink **Bewaren voor de volgende keer** aan als je inlogt bij een site zoals LinkedIn of X. De account staat dan onder **Logins**. Als de site je Machine uitlogt, kan die met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. **Opslaan als** begint aan de kant van de to-do zelf, en met **Andere naam…** geef je de account een eigen naam. Een to-do logt in met de account die erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welke account je wilt gebruiken en onthoudt het die keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende categorie. Je kunt die categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je er een kiest. Een to-do die een login gebruikte, vraagt opnieuw om een keuze als je de categorie ervan wijzigt.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en is meteen in het dialoogvenster te zien, net als bij **Doe het** van een to-do. Log daar in, waarna je Machine doorklikt naar de export. Eén regel geeft aan wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt je een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt je Machine je om de export opnieuw te bevestigen en te starten. Op een telefoon zoomt de weergave in op het invoerveld. Als de pagina er anders uitziet dan verwacht, worden de stappen getoond om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer vanuit de 1Password-app op een computer een CSV-bestand en kies dat bestand. Als `op` van 1Password is ingelogd op je Machine, leest die de gegevens daarvandaan. Dat geldt ook voor `lpass` van LastPass.
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, voert je hoofdwachtwoord nooit in of leest het nooit uit en toont de pagina nooit aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een vergelijkbaar adres en ook niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Lees [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft in dit gedeelte een eigen artikel met informatie over wat de bron leest en kan versturen.
