---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op een telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, wordt als eerste geopend. Elke bron staat op een rij: hoe het ermee gaat (Verbonden, Wacht op eerste synchronisatie, Bezig met opnieuw koppelen of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de meest recente is, wordt als probleem getoond, met het tijdstip waarop er opnieuw wordt geprobeerd.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesrondes. Als er meer op te halen is, kan hij sneller lezen. Als er bij meerdere leesrondes niets nieuws binnenkomt, gaat hij weer terug naar zijn gewone tempo. Als de code niet meer werkt, bijvoorbeeld na een update, stopt alleen die connector. Op de kaart staat **De code moet worden bijgewerkt**. Vraag The Machine in de chat om dit op te lossen. Daarna leest hij vanzelf weer verder.

De aantallen tonen alles wat hij heeft opgehaald, ook zijn [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Een agenda telt de afspraken.

Elke bron krijgt de naam van het account, zoals de dienst die weergeeft: je adres, een X-profiel, een Slack-werkruimte of van wie het Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als dat nog niet uit de naam blijkt. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat er ook bij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Elke bron vermeldt ook in één regel wat hij binnenhaalt en, als hij acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog niets is gekoppeld. Onderaan staan opties voor andere soorten bronnen: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Bij elke soort staat onderaan **Mis je een bron? Vraag ernaar.** Als het formulier voor een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs, of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Deze gegevens worden op je Machine geteld en verlaten die niet. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Koppel je de ene, dan wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat in de lijst, samen met het account. Kies die bron om er nog een naast te zetten. Dat staat in het formulier, met een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met de naam van het bedrijf, of **Privé**. Bij mail en agenda's wordt dit alleen gevraagd als het adres het niet duidelijk maakt. Druk daarna op **Koppelen**. Bij een site als LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Telegram-chats en Signal-chats tonen een QR-code die je kunt scannen.

Als je bij LinkedIn niet verder komt tijdens het inloggen, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je met toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op een apparaat naar keuze. Je gaat dan verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine meteen met lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je voor bronnen met een eigen login hier inloggen: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon tonen hier ook hun code.

Als LinkedIn of X nog wacht tot je inlogt, toont de andere koppeling nog steeds de eigen code of het resultaat. Druk bij dat formulier op **Terug** om verder te gaan met de login die nog wacht. Als je een andere bron probeert toe te voegen waarvan de installatie ook op je Machine wordt uitgevoerd, vraagt die je om de andere installatie af te ronden of te stoppen.

Op je eigen computer log je voor dezelfde bronnen in zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen hebben ook een andere optie, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (bij een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**. Het menu toont elk bedrijf van je, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit op basis van het adres heeft bepaald. Werk-to-do's wachten tot je werkdagen.

Bij mail en agenda's van Google en Microsoft wordt dit bepaald op basis van het adres als dat duidelijk is: een mailprovider zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Is het niet duidelijk, dan wordt het één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je het zelf in. Als mail later aangeeft dat het anders zit, vraagt de to-do **Haal meer uit The Machine** één keer of je het wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt een to-do), dingen doen voor je to-do's (een document lezen, of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen omschrijving van de bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide mogelijkheden stoppen, ontkoppel de bron dan. Bij een chat, een taken-app en Obsidian is alleen de tweede schakelaar beschikbaar. Alles wat deze bronnen binnenhalen, komt altijd binnen.

Als de eerste schakelaar uitstaat, wordt er niets gesynchroniseerd. Als de tweede uitstaat, leest, maakt of wijzigt je Machine nooit iets met die bron. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron en kies **Details**, gevolgd door **Ontkoppelen**. De bron wordt niet meer uitgelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine duurt het een minuut of twee voordat Google Meet, Google Tasks, Slack, Zoom, Stripe en Salesforce zijn ontkoppeld. Bij een Google- of Microsoft-account dat door meerdere koppelingen kan worden gedeeld, staat **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip erbij. Tot de dienst de verwijdering bevestigt, staat er In behandeling en blijft je Machine het proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elke bron staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites als LinkedIn of X **Bewaren voor de volgende keer** aan. De login staat dan onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint aan de kant van de to-do zelf. Met **Andere naam…** kies je zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het venster één keer welk account je wilt gebruiken. Je Machine onthoudt dit voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de categorie. Je kunt die categorie daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een keuze maakt. Een to-do die een login heeft gebruikt, kiest opnieuw nadat je de categorie hebt gewijzigd.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het venster, net als bij **Doe het** van een to-do. Log daar in. Je Machine klikt vervolgens door naar de export. Er staat in één regel wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass mailt een link om de export te bevestigen. Je Machine start de export één keer en opent die link zelf zodra de mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt hij je om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt het scherm in op het veld waarin je typt. Als de pagina er anders uitziet dan verwacht, krijg je de stappen te zien om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies daarna dat bestand. Als `op` van 1Password is ingelogd op je Machine, leest hij de gegevens daarvandaan in plaats daarvan (dat geldt ook voor `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je typt het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en ook niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat hij bij elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft in dit gedeelte een eigen artikel, met informatie over wat de bron leest en wat hij kan versturen.
