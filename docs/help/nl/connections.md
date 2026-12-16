---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort, met **Logins** en **Checks** onder een scheidingslijn. Tik op je telefoon op een soort om die te openen, en op **Koppelingen** om terug te gaan. Een soort met een bron die op je wacht, wordt als eerste geopend. Elke bron staat op een rij met de status (Gekoppeld, Wacht op eerste synchronisatie, Bezig met opnieuw koppelen of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik erop voor de kaart en **Details**.

Een mislukte synchronisatie die door een latere is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de meest recente is, wordt als probleem getoond, met het tijdstip waarop opnieuw wordt geprobeerd.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesacties. Hij kan sneller lezen als er meer op te halen is. Als er bij meerdere leesacties niets nieuws binnenkomt, gaat hij weer over op het gebruikelijke tempo.

De aantallen laten alles zien wat hij heeft opgehaald, ook de [geschiedenis](history.md), wat er in de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Een agenda telt de afspraken.

Elke bron krijgt de naam van de bijbehorende account, zoals de dienst die weergeeft: je e-mailadres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-account is. Onder de naam staat eerst **Werk** of **Privé**, plus het e-mailadres of de gebruikersnaam als die niet al in de naam staan. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat erbij waaraan je ze kunt herkennen, bijvoorbeeld Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat hij binnenhaalt en, als hij acties kan uitvoeren, dat hij dat pas doet nadat je op **Versturen** drukt of de actie goedkeurt.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog niets is gekoppeld. Onderaan staan de opties voor overige bronnen: **Andere e-mail** onder E-mail, en **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server leest meetings en staat daarom onder Agenda.

Elke soort toont alleen de bijbehorende bronnen. Op een gehoste Machine staan onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Elke soort eindigt met **Een bron kwijt? Vraag ernaar.** Als het formulier voor een bron is geopend, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron blijft ook in de eigen groep staan, met het label **Voorgesteld**. Deze gegevens worden op je Machine geteld; er wordt niets van je Machine verstuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat twee keer in de lijst: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Als je de ene koppelt, wordt de andere dus ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat bij de bron in de lijst, samen met de account. Kies die bron om er nog een naast te zetten. Het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres, kies **Werk** met het bijbehorende bedrijf of **Privé** (bij e-mail en agenda's wordt dit alleen gevraagd als het adres niet duidelijk maakt welke optie van toepassing is) en druk op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het proces vanzelf verder. Bij GitHub, WhatsApp en Codex verschijnt een code die je moet invullen. Bij Telegram-chats en Signal-chats verschijnt een QR-code om te scannen.

Als de login bij LinkedIn vastloopt, kies je **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je het toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, en je gaat verder bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, bijvoorbeeld **Inloggen met Google**. Je komt terug bij dit formulier, waar je ziet hoe het is gegaan. De codes voor GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon verschijnen hier ook.

Als je bij LinkedIn of X nog moet inloggen, blijft de eigen code of status van de andere koppeling zichtbaar. Druk op **Terug** in dat formulier om verder te gaan met de login die nog wacht. Als je een andere bron probeert toe te voegen die de installatie ook op je Machine uitvoert, vraagt die je om eerst de wachtende installatie af te ronden of te stoppen.

Op je eigen computer kunnen dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is werk (voor een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. Het menu toont elk van je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit op basis van het adres heeft gekozen. Werk-to-do's wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-mailprovider zoals Gmail of Outlook.com betekent Privé, het domein van je team betekent Werk. Anders wordt het één keer gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** stel je het zelf in. Als e-mail later iets anders aangeeft, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt omgezet in to-do's), acties uitvoeren voor je to-do's (een document lezen, of iets versturen, beantwoorden of wijzigen nadat je het hebt goedgekeurd), of beide. Onder **Details** staat voor elke mogelijkheid een schakelaar, met de eigen benaming van de bron:

- Mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, TickTick, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Als je beide mogelijkheden wilt stoppen, ontkoppel je de bron. Bij een chat, een takenapp en Obsidian is alleen de tweede schakelaar beschikbaar. Wat ze binnenhalen, komt altijd binnen.

Met de eerste schakelaar uit wordt er niets gesynchroniseerd. Met de tweede schakelaar uit leest, maakt of wijzigt je Machine er nooit iets. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Wat al is binnengehaald, blijft staan. Op een gehoste Machine staat bij een bron waarvan de login op je installatiepagina staat (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je in de afgelopen 30 dagen hebt verwijderd, met het tijdstip. Totdat de dienst de verwijdering bevestigt, staat er In behandeling en wordt het opnieuw geprobeerd. Een Google-account wordt maar één keer getoond, ook als Google Meet of Docs een eigen login had. Elke account staat onder de bijbehorende soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op een site zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Daarna staan de logins onder **Logins**. Als een site je Machine uitlogt, kun je met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, bijvoorbeeld **Werk** en **Privé**. **Opslaan als** begint bij de eigen instelling van de to-do. Met **Andere naam…** geef je de account zelf een naam. Een to-do logt in met de account die erbij past. Als dat niet duidelijk is, vraagt het venster één keer welke account je wilt gebruiken en onthoudt het die keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de accounts eronder: de gebruikersnaam en een menu met de bijbehorende instelling. Je kunt die instelling daar op elk moment wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een optie kiest. Nadat je de instelling wijzigt, kiest een to-do die de login al gebruikte opnieuw een account.

Met **Importeren** importeer je logins uit een wachtwoordmanager. Kies een optie:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine en staat meteen in het venster, net als bij **Doe het** van een to-do. Log daar in. Je Machine gaat daarna verder met de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt een link om de export te bevestigen. Je Machine start de export één keer en opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox aankomt. Anders vraagt hij je om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt het venster in op de plek waar je typt. Als de pagina er anders uitziet dan verwacht, verschijnen de stappen om het handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies dat bestand. Als `op` van 1Password op je Machine is ingelogd, leest hij de gegevens daarvandaan. Dat geldt ook voor `lpass` van LastPass.
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en toont de pagina nooit aan de assistent. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het bijbehorende webadres: dezelfde site, `https` en poort. Niet voor een adres dat erop lijkt of voor een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat elke controle heeft gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de koppeling leest en wat ermee verstuurd kan worden.
