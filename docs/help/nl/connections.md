---
title: Koppelingen
area: connections
summary: Je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of koppel er een los.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, wordt als eerste geopend. Elke bron staat op een rij: hoe het ermee gaat (Gekoppeld, Wacht op eerste synchronisatie, Wordt automatisch opnieuw gekoppeld of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de nieuwste is, wordt als probleem getoond, met het tijdstip waarop de bron het opnieuw probeert.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesbeurten. Hij kan sneller lezen als er meer op te halen is. Als er bij meerdere leesbeurten niets nieuws binnenkomt, gaat hij weer terug naar zijn gebruikelijke tempo. Als de code niet meer werkt, bijvoorbeeld na een update, stopt alleen die connector. Op de kaart staat **De code moet worden bijgewerkt**. Vraag The Machine in de chat om het op te lossen. Hij leest daarna vanzelf weer.

De aantallen laten alles zien wat hij heeft binnengehaald, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda gaat het om afspraken.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of de naam van degene bij wie Signal of Telegram hoort. Onder de naam staat eerst **Werk** of **Privé**, met daarnaast het adres of de gebruikersnaam als dat niet al in de naam staat. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat erbij waaraan je ze kunt herkennen, zoals Slack of X, of het adres van de werkruimte.

Elke bron beschrijft ook in één regel wat hij binnenhaalt en, als hij acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** hebt gedrukt of toestemming hebt gegeven.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Statistieken**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog niets is gekoppeld. De algemene opties staan onderaan: **Andere e-mail** bij E-mail, en **Agendalink (ICS)** en **Andere agenda** bij Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort biedt alleen de bijbehorende bronnen. Op een gehoste Machine staan bij **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onderaan elke soort staat **Mis je een bron? Vraag erom.** Als het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat in één regel, zoals mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Je Machine telt dit op je Machine. Er wordt niets naar buiten gestuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Als een bron al is gekoppeld, staat dat met het account in de lijst. Kies die bron om er nog een naast te zetten: het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul de gevraagde gegevens in (een sleutel, een adres), kies **Werk** met het bijbehorende bedrijf of **Privé** (bij mail en agenda's wordt dit alleen gevraagd als het adres het niet duidelijk maakt) en druk op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Bij Telegram-chats en Signal-chats krijg je een QR-code om te scannen.

Als de login bij LinkedIn vastloopt, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw op een apparaat naar keuze. Je gaat verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je voor bronnen met een eigen login hier inloggen: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de bijbehorende login-knop, zoals **Inloggen met Google**. Je komt terug in dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hier ook hun code.

Als LinkedIn of X nog op je login wacht, toont de andere koppeling nog steeds zijn eigen code of resultaat. Druk op **Terug** in dat formulier om verder te gaan met de login die nog wacht. Als je een andere bron probeert toe te voegen die de installatie ook op je Machine uitvoert, wordt je gevraagd om eerst de openstaande installatie af te ronden of te stoppen.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron open je hetzelfde formulier. Dat geldt ook voor **Opnieuw koppelen** en **Afronden** onder **Wacht op jou**. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron geldt als werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**: het menu toont elk bedrijf dat je hebt opgegeven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werk-to-do's wachten op je werkdagen.

Bij mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een mailprovider zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Anders wordt het één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je het zelf in. Als je mail later aangeeft dat het anders zit, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt omgezet in to-do's), acties uitvoeren voor je to-do's (een document lezen, of iets versturen, beantwoorden of wijzigen nadat je toestemming hebt gegeven), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Als je beide mogelijkheden wilt stoppen, koppel je de bron los. Bij een chat, een takenapp en Obsidian is er alleen de tweede schakelaar: alles wat ze binnenhalen, komt altijd binnen.

Als de eerste schakelaar uitstaat, wordt er niet gesynchroniseerd. Staat de tweede uit, dan leest, maakt of wijzigt je Machine nooit iets met die bron. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die aanzet.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat hij al heeft binnengehaald, blijft staan.

Op een gehoste Machine duurt dit een minuut of twee bij Google Meet, Google Tasks, Slack, Zoom, Stripe en Salesforce. Bij een Google- of Microsoft-account dat door meerdere koppelingen kan worden gedeeld, staat **Ontkoppelen ↗**. Daarmee open je je installatiepagina. Bij Google Docs, Microsoft OneDrive, Teams en To Do staat **Verwijderen ↗**. Daarmee open je de bijbehorende rij op die pagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Tot de dienst de verwijdering bevestigt, staat er In behandeling en blijft je Machine het opnieuw proberen. Een Google-account staat er één keer, ook als Google Meet of Docs een eigen login had. Elke bron staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. De sites staan daarna onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. **Opslaan als** begint aan de kant van de to-do zelf. Met **Andere naam…** geef je zelf een naam op. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt de categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een keuze maakt. Een to-do die een login gebruikte, vraagt opnieuw om een keuze nadat je de categorie ervan wijzigt.

Met **Importeren** haal je logins op uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het dialoogvenster, net als bij Doe het van een to-do. Log daar in. Je Machine klikt verder naar de exportpagina. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass e-mailt een link om de export te bevestigen. Je Machine start de export één keer, opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt, en vraagt je anders om de export opnieuw te bevestigen en uit te voeren. Op een telefoon wordt ingezoomd op het veld waarin je typt. Als de pagina er anders uitziet dan verwacht, worden in plaats daarvan de stappen getoond om het zelf af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies daarna dat bestand. Als `op` van 1Password is ingelogd op je Machine, haalt hij de gegevens daar op (en ook die van `lpass` van LastPass).
- **Uit een exportbestand**: een CSV van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke je wilt bewaren. Je Machine logt nooit namens jou in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je typt het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het bijbehorende webadres: dezelfde site, `https` en poort. Niet voor een adres dat erop lijkt en ook niet voor een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat hij bij elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat hij leest en wat hij kan versturen.
