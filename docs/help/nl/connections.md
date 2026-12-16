---
title: Koppelingen
area: connections
summary: Al je bronnen op één plek: bekijk hoe het ermee gaat, voeg een bron toe of ontkoppel er een.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Hoe het ermee gaat

Op het tabblad **Koppelingen** staan je bronnen per soort. Onder een lijn staan **Logins** en **Checks**. Tik op je telefoon op een soort om die te openen en op **Koppelingen** om terug te gaan. Een soort met een bron die op jou wacht, wordt als eerste geopend. Elke bron staat op een eigen rij met de status (Verbonden, Wacht op de eerste synchronisatie, Wordt automatisch opnieuw gekoppeld of Heeft je hulp nodig) en wat er onlangs is binnengekomen. Tik erop om de kaart en **Details** te openen.

Een mislukte synchronisatie die door een latere synchronisatie is ingehaald, wordt grijs weergegeven. Alleen een fout die nog steeds de laatste is, wordt als probleem weergegeven, met het tijdstip waarop opnieuw wordt geprobeerd.

Een connector die je Machine heeft gebouwd, wacht minstens een minuut tussen gewone leesacties. Hij kan sneller lezen als er meer op te halen is. Als er bij meerdere leesacties niets nieuws binnenkomt, gaat hij weer over op het gebruikelijke tempo.

De aantallen laten alles zien wat hij heeft binnengehaald, ook de [geschiedenis](history.md), wat er de afgelopen 24 uur is binnengekomen en wat nog niet is gecontroleerd. Een agenda telt de afspraken.

Elke bron is genoemd naar het account, zoals de dienst het zelf noemt: je adres, een X-profiel, een Slack-werkruimte of van wie de Signal- of Telegram-chat is. Onder de naam staat eerst **Werk** of **Privé**, plus het adres of de gebruikersnaam als dat niet al in de naam staat. Als twee bronnen van dezelfde soort dezelfde naam hebben, staat erbij waaraan je ze kunt onderscheiden, zoals Slack of X, of het adres van de werkruimte.

Bij elke bron staat ook in één regel wat hij binnenhaalt en, als hij acties kan uitvoeren, dat hij dat alleen doet nadat je op **Versturen** hebt gedrukt of de actie hebt goedgekeurd.

## Een bron toevoegen

Open een soort (**E-mail**, **Agenda**, **Chat**, **Meetings**, **Documenten en bestanden**, **Klanten**, **Projecten en taken**, **Code**, **Andere**) en kies een bron onder **Nog een toevoegen**, of onder de lijst als er nog geen bron is gekoppeld. Onderaan staat een optie voor overige bronnen: **Andere e-mail** onder E-mail, **Agendalink (ICS)** en **Andere agenda** onder Agenda. Exchange Server haalt meetings op en staat daarom onder Agenda.

Elke soort biedt alleen bronnen van die soort. Op een gehoste Machine vind je onder **E-mail** ook **Google koppelen**, **Microsoft koppelen** en **Andere e-mail koppelen**. Onderaan elke soort staat **Mis je een bron? Vraag ernaar.** Als het formulier van een bron openstaat, zie je alleen dat formulier en **Terug**.

**Voorgesteld voor jou** staat bovenaan **Koppelingen** als je Machine een reden ziet om een bron toe te voegen. Die reden staat er in één regel bij: e-mail van Stripe, Zoom-meetings in je agenda, berichten met links naar Google Docs of een installatie die niet is afgerond. De bron staat ook in de eigen groep, met de aanduiding **Voorgesteld**. Je Machine telt dit op je Machine. Er wordt niets naar buiten gestuurd. Een gekoppelde bron wordt nooit voorgesteld.

Microsoft Teams staat op twee plekken: onder **Chat** voor chats en onder **Meetings** als **Teams-meetings** voor meetingnotities. Beide gebruiken dezelfde Microsoft-login. Als je de ene koppelt, wordt de andere dus ook gekoppeld.

Als je een bron al hebt gekoppeld, staat dat met het account erbij in de lijst. Kies de bron om er nog een naast te zetten. Het formulier vermeldt dit en bevat een link naar de bron die je al hebt.

Vul in wat nodig is, zoals een sleutel of adres. Kies **Werk** met het bijbehorende bedrijf of **Privé**. Bij e-mail en agenda's wordt hier alleen naar gevraagd als dat niet uit het adres blijkt. Druk daarna op **Koppelen**. Bij een site zoals LinkedIn of X wordt de login geopend in de browser van je Machine. Zodra je bent ingelogd, gaat het vanzelf verder. Bij GitHub, WhatsApp en Codex krijg je een code om in te voeren. Voor Telegram- en Signal-chats krijg je een QR-code om te scannen.

Loopt de login bij LinkedIn vast? Kies dan **Gebruik de browser van je Machine** om verder te gaan waar je was gebleven.

Met **Annuleren** stop je met toevoegen. Ben je weggegaan voordat het klaar was? Open **Koppelingen** opnieuw, op welk apparaat dan ook, om verder te gaan bij dezelfde stap. Zodra de bron is gekoppeld, begint je Machine die meteen te lezen en zie je hoe de eerste synchronisatie verloopt.

Op een gehoste Machine kun je hier inloggen bij bronnen met een eigen login: Google, Microsoft (Outlook, OneDrive en Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce en Trello.

Kies **Werk** of **Privé** en druk op de login-knop, zoals **Inloggen met Google**. Je komt terug bij dit formulier, waar je ziet hoe het is gegaan. De codes voor GitHub, WhatsApp, Codex, Telegram-chats en je Android-telefoon verschijnen hier ook.

Als je nog moet inloggen bij LinkedIn of X, blijft de eigen code of het resultaat van de andere koppeling staan. Druk op **Terug** in dat formulier om verder te gaan met de login die nog wacht. Als je een andere bron probeert toe te voegen die de installatie ook op je Machine uitvoert, wordt je gevraagd om de installatie die nog wacht af te ronden of te stoppen.

Op je eigen computer kun je bij dezelfde bronnen inloggen zodra je Machine aan je account is gekoppeld. Druk de eerste keer op **Koppel deze Machine**. Sommige bronnen bieden ook een andere manier, zoals je eigen app of een sleutel.

Met **Opnieuw koppelen** bij een bron of onder **Wacht op jou** open je hetzelfde formulier. Op je eigen computer doet `assistant connect` hetzelfde in een terminal.

## Werk of privé

Elke bron is voor werk (bij een bedrijf dat je opgeeft) of privé. Je kunt dit wijzigen onder **Details**. Het menu bevat al je bedrijven, **Privé** en **Werk, een ander bedrijf…**. **Geschat** betekent dat je Machine dit heeft afgeleid van het adres. To-do's voor werk wachten tot je werkdagen.

Bij e-mail en agenda's van Google en Microsoft wordt dit afgeleid van het adres als dat duidelijk is: een e-maildienst zoals Gmail of Outlook.com is privé, het domein van je team is werk. Anders wordt er één keer naar gevraagd, meteen nadat je bent ingelogd. Met **Wijzigen** kun je dit zelf instellen. Als je e-mail later op het andere wijst, vraagt de to-do **Haal meer uit The Machine** één keer of je dit wilt wijzigen.

## Mogelijkheden

Een bron kan gegevens binnenhalen (wat binnenkomt, wordt omgezet in to-do's), acties uitvoeren voor je to-do's (een document lezen, iets versturen of beantwoorden, of iets wijzigen nadat je akkoord hebt gegeven), of beide. Onder **Details** staat voor elk van die mogelijkheden een schakelaar, met de eigen benaming van de bron:

- E-mail: **Mail lezen** en **E-mails versturen die je goedkeurt**.
- Google Calendar: **Gebeurtenissen lezen** en **Afspraken toevoegen en wijzigen die je goedkeurt**.
- Chats: **Berichten versturen die je goedkeurt**. Intercom: **Antwoorden versturen die je goedkeurt**.
- Docs en Notion: **Reacties en gedeelde berichten lezen** (Notion: **Pagina's en opmerkingen lezen**) en **Documenten openen en bewerken die je goedkeurt** (Notion: **Pagina’s openen en bewerken die je goedkeurt**).
- Linear: **Issues lezen** en **Issues toevoegen en bijwerken die je goedkeurt**.
- Todoist, Microsoft To Do en Google Tasks: **Taken toevoegen en afronden**.
- Obsidian: **Notities bewerken die je goedkeurt**.

Eén schakelaar blijft altijd aan. Wil je beide mogelijkheden stoppen, ontkoppel de bron dan. Bij een chat, een app voor taken en Obsidian is er alleen een schakelaar voor de tweede mogelijkheid. Alles wat ze binnenhalen, wordt altijd opgehaald.

Als de eerste schakelaar uitstaat, wordt er niet gesynchroniseerd. Als de tweede uitstaat, leest, maakt of wijzigt je Machine er nooit iets. Bij Obsidian staat **Notities bewerken die je goedkeurt** uit totdat je die inschakelt.

## Een bron verwijderen

Open de bron, kies **Details** en daarna **Ontkoppelen**. De bron wordt niet meer gelezen. Alles wat al is binnengehaald, blijft staan. Op een gehoste Machine staat bij bronnen waarvan de login door je installatiepagina wordt beheerd (Google, Microsoft, Google Meet, Slack, Zoom, Stripe en Salesforce) **Ontkoppelen ↗**. Daarmee open je je installatiepagina.

Onder **Onlangs ontkoppeld** staan de Google-, Microsoft-, Zoom-, Slack-, Stripe- en Salesforce-accounts die je de afgelopen 30 dagen hebt verwijderd, met het tijdstip erbij. Totdat de dienst dit bevestigt, staat er 'In afwachting' en blijft je Machine het proberen. Een Google-account staat er maar één keer, ook als Google Meet of Docs een eigen login had. Elk account staat onder de eigen soort: een Google- of Microsoft-account onder **E-mail**, Slack onder **Chat**.

## Opgeslagen logins

Vink bij het inloggen op sites zoals LinkedIn of X **Bewaren voor de volgende keer** aan. Daarna staan ze onder **Logins**. Als een site je Machine uitlogt, kan hij met één tik weer inloggen. Wachtwoorden blijven versleuteld op je Machine. Met **Vergeten** verwijder je een login.

Een site kan meerdere accounts hebben, zoals **Werk** en **Privé**. **Opslaan als** begint bij de eigen kant van de to-do. Met **Andere naam…** kies je zelf een naam. Een to-do logt in met het account dat erbij past. Als dat niet duidelijk is, vraagt het dialoogvenster één keer welk account je wilt gebruiken en onthoudt het je keuze voor die to-do.

Onder **Logins** staat elke site één keer, met de bijbehorende accounts eronder: de gebruikersnaam en een menu met de kant waartoe het account behoort. Je kunt die kant op elk moment via dat menu wijzigen. Bij logins die zijn opgeslagen voordat accounts beschikbaar waren, staat **Werk of privé?** totdat je een keuze maakt. Als je de kant van een login wijzigt, kiest een to-do die deze login gebruikte opnieuw.

Met **Importeren** haal je logins binnen uit een wachtwoordmanager. Kies er een:

- **LastPass**, **Bitwarden** of **Google Password Manager**: de exportpagina wordt geopend in de browser van je Machine, direct in het dialoogvenster, net als bij Doe het voor een to-do. Log daar in en je Machine klikt verder naar de export. In één regel staat wat je nog moet doen, zoals je hoofdwachtwoord invoeren. LastPass stuurt een link om de export te bevestigen. Je Machine start dit één keer en opent de link zelf zodra de e-mail binnen 10 minuten in een gekoppelde mailbox binnenkomt. Anders wordt je gevraagd om opnieuw te bevestigen en te exporteren. Op een telefoon zoomt het scherm in op het veld waarin je typt. Ziet de pagina er anders uit dan verwacht, dan worden in plaats daarvan de stappen getoond om de export handmatig af te ronden. Je Machine haalt het bestand op, leest het één keer en verwijdert het.
- **1Password**: exporteer een CSV-bestand vanuit de 1Password-app op een computer en kies daarna dat bestand. Als `op` van 1Password is ingelogd op je Machine, haalt hij de gegevens daar op (en ook `lpass` van LastPass).
- **Uit een exportbestand**: een CSV-bestand van 1Password, LastPass, Bitwarden of Chrome. Verwijder het bestand zodra je klaar bent.

Vink daarna aan welke logins je wilt bewaren. Je Machine logt nooit voor je in bij je wachtwoordmanager, typt of leest nooit je hoofdwachtwoord en laat de pagina nooit aan de assistent zien. Je voert het wachtwoord zelf in op de pagina.

Een opgeslagen login wordt alleen gebruikt voor het bijbehorende webadres: dezelfde site, `https` en poort. Niet voor een adres dat erop lijkt of een ander subdomein.

## Checks

Onder **Checks** zie je hoe je Machine binnenkomende gegevens leest: recente controles en wat er bij elke controle is gevonden. Zie [Geen nieuwe to-do's](reviews-paused.md).

Elke koppeling heeft een eigen artikel in dit gedeelte, met informatie over wat de koppeling leest en kan versturen.
