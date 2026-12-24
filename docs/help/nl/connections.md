---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk de status, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per type, met **Logins** en **Checks** onder een scheidingslijn. Tik op je telefoon op een type om het te openen en op **Koppelingen** om terug te gaan. Een type met een bron waarvoor je iets moet doen, wordt als eerste geopend. Elke bron staat op een rij: de status (Gekoppeld, Wachten op eerste synchronisatie, Automatisch opnieuw koppelen of Wacht op jouw hulp) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een mislukte synchronisatie die nog steeds de laatste is, wordt als probleem getoond, met het tijdstip waarop opnieuw wordt geprobeerd.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesbeurten. Als er meer binnen te halen is, kan hij sneller lezen. Na meerdere leesbeurten zonder nieuwe resultaten gaat hij weer over op het gebruikelijke tempo. Als de code niet meer werkt, bijvoorbeeld na een update, stopt alleen die connector. Op de kaart staat **De code moet worden bijgewerkt**: vraag The Machine in de chat om het probleem op te lossen. Daarna leest hij vanzelf weer.

De aantallen laten alles zien wat hij heeft binnengehaald, ook zijn [geschiedenis](history.md), wat er in de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Bij een agenda tellen de afspraken mee.

Elke bron is genoemd naar het account, zoals de dienst het noemt: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-chat is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als dat niet al in de naam staat. Als twee bronnen van hetzelfde type dezelfde naam hebben, staat er ook bij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat hij binnenhaalt en, als hij dingen kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** hebt gedrukt of het hebt goedgekeurd.

## Een bron toevoegen

Open een type (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onderaan de lijst als er nog niets is gekoppeld. De algemene opties staan als laatste: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elk type biedt alleen de bijbehorende bronnen. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elk type eindigt met **Een bron missen? Vraag ernaar.** Als het formulier van een bron openstaat, zie je alleen het formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron staat ook in de eigen groep, met de markering **Voorgesteld**. Je Machine telt deze bronnen op je Machine; er gaat niets van af. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login, dus als je de ene koppelt, wordt de andere ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account in de lijst. Selecteer de bron om er nog een naast toe te voegen: het formulier geeft dat aan en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met het bijbehorende bedrijf of **Privé**. Bij e-mail en agenda's wordt hier alleen om gevraagd als het adres dat niet aangeeft. Druk daarna op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. GitHub, WhatsApp en Codex tonen een code die je moet invoeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Als je niet verder komt bij het inloggen op LinkedIn, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je keert terug naar dit formulier, waar je ziet hoe het is gegaan. De codes voor GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon verschijnen hier ook.

Als je nog moet inloggen bij LinkedIn of X, blijft de eigen code of het resultaat van de andere koppeling zichtbaar. Druk in dat formulier op **Terug** om verder te gaan met de login die nog openstaat. Als je een andere bron probeert toe te voegen die de installatie ook op je Machine uitvoert, wordt gevraagd om eerst de openstaande installatie af te ronden of te stoppen.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld: druk de eerste keer op **Koppel deze Machine**. Sommige bronnen hebben ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron open je hetzelfde formulier. Dat geldt ook voor **Opnieuw koppelen** en **Afronden** onder **Wacht op jou**. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (voor een bedrijf dat je opgeeft) of privé. Wijzig dit onder **Details**: het menu toont elk bedrijf dat je hebt opgegeven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. Werk-to-do's wachten tot je werkdagen.

Bij Google- en Microsoft-e-mail en agenda's wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com is privé, het domein van je team is werk. Een adres met de naam van een bedrijf dat je al voor werk hebt gekoppeld, zoals acme.io naast acme.com, wordt aan dat bedrijf gekoppeld.

Anders wordt het je één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je het zelf in. Als je e-mail later aangeeft dat het om de andere optie gaat, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (die worden to-do's), dingen uitvoeren voor je to-do's (een document lezen of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of allebei. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- E-mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar staat altijd aan. Wil je beide mogelijkheden stoppen, ontkoppel dan de bron. Bij een chat, een taken-app en Obsidian is er alleen een schakelaar voor de tweede mogelijkheid: alles wat ze binnenhalen, komt altijd binnen.

Als de eerste schakelaar uitstaat, wordt er niets gesynchroniseerd. Als de tweede uitstaat, leest, schrijft of wijzigt je Machine nooit iets met die bron. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron, kies **Details** en vervolgens **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengehaald, blijft staan.

Op een gehoste Machine duurt dit een minuut of twee voor Google Meet, Google Tasks, Slack, Zoom, Stripe en Salesforce. Bij een Google- of Microsoft-account dat door meerdere koppelingen kan worden gedeeld, staat **Ontkoppelen ↗**. Daarmee open je je installatiepagina. Bij Google Docs, Microsoft OneDrive, Teams en To Do staat **Verwijderen ↗**. Daarmee open je de bijbehorende regel op die pagina.

**Onlangs ontkoppeld** toont de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je in de afgelopen 30 dagen hebt verwijderd, en wanneer dat was. Zolang de dienst dit nog niet heeft bevestigd, staat er In behandeling en blijft je Machine het proberen. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elk account staat onder het bijbehorende type: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink **Bewaren voor de volgende keer** aan als je inlogt op een site zoals LinkedIn of X. De login staat dan onder **Logins**. Als een site je Machine uitlogt, kan die met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. Met **Opslaan als** begin je bij de eigen kant van de to-do. Met **Andere naam…** geef je de login een eigen naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het venster één keer welk account je wilt gebruiken en onthoudt het je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende werk- of privéstatus. Je kunt die status daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een optie kiest. Als je de status wijzigt, kiest een to-do die de login al gebruikte opnieuw een account.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies een optie:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het venster, net als bij **Doe het** van een to-do. Log daar in. Je Machine gaat vervolgens verder met de export. Er staat in één regel wat je zelf nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt je een link om de export te bevestigen. Je Machine start die één keer, opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt en vraagt je anders om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt de pagina in op het veld waarin je typt. Als de pagina er anders uitziet dan verwacht, verschijnen de stappen om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV vanuit de 1Password-app op een computer en kies dat bestand. Als `op` van 1Password op je Machine is ingelogd, leest je Machine de gegevens daaruit. Dat geldt ook voor `lpass` van LastPass.
- **Uit een exportbestand**: een CSV uit 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt op het bijbehorende webadres: dezelfde site, `https` en poort. Niet op een adres dat erop lijkt en niet op een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de koppeling leest en kan versturen.
