---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit je Inbox berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest The Machine de afgelopen 7 dagen, daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine die meteen.

Ongeveer een jaar aan oudere berichten komt later binnen als [geschiedenis](history.md), beetje bij beetje.

Een doorgestuurd bericht komt binnen met de naam van de schrijver, een bericht van een app met de tekst ervan en een gedeeld bestand met de bestandsnaam. Het bestand zelf wordt niet gelezen.

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Als je op een specifiek bericht wilt reageren, beweeg je de muisaanwijzer erboven en kies je **Reageren in thread**, of tik je op je telefoon op het bericht. Het bericht waarop je reageert, krijgt een kader. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt pas iets verstuurd als je op **Versturen** drukt. Met Enter begin je een nieuwe regel. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een direct bericht aan één persoon opstellen. Een reactie op het Slack-bericht waar een to-do vandaan komt, komt in de thread van dat bericht. Het concept ervan heeft het label **In thread** en wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Als je inlogt via **Inloggen met Slack**, kun je vanaf het dashboard je eigen reactie toevoegen of ongedaan maken. Die wordt pas verstuurd als je erop drukt. Een login van vóór de introductie van reacties heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Slack dat via een Maton-API-sleutel is gekoppeld, kan geen reacties versturen.

## The Machine in Slack

Als The Machine beschikbaar is voor je team, kun je hem in Slack vermelden of hem daar een bericht sturen. Je eigen Machine antwoordt. Onder **Koppelingen**, **Chat**, **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of een beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken. Je accountpagina wordt geopend in de browser. Geef vervolgens toestemming in Slack. De functie is beschikbaar voor een aantal teams terwijl we hem uitproberen.

Vraag The Machine wat je ook aan Claude of ChatGPT zou vragen als The Machine is gekoppeld: wat er op je to-do-lijst staat, wat er vandaag op de planning staat, wat iemand heeft geschreven, of vraag hem een to-do te snoozen, hernoemen of afronden. Hij gebruikt dezelfde tools als die assistenten, op je Machine. Werk waarbij iets wordt geschreven of verstuurd, wordt een to-do. Er wordt niets verstuurd zonder jouw goedkeuring. Op een begroeting, bedankje of **help** wordt meteen gereageerd.

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine totdat je het of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Ook wordt er geen AI-model getraind met je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom wordt er niets verstuurd zonder jouw goedkeuring.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en kies **Inloggen met Slack**. Geef vervolgens toestemming in Slack. Koppel The Machine op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen. Een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen, dus oudere berichten komen in de loop van een paar uur binnen.

Een bestaande Maton-koppeling blijft werken. Open die via **Koppelingen** en daarna **Chat**, en druk op **Inloggen met Slack**. Log in met dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack, kies **Details** en daarna **Ontkoppelen**. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast de koppeling op je installatiepagina.

## Verwijderen uit Slack

Als je via Slack bent ingelogd: open in Slack de pagina Apps beheren van je workspace en verwijder The Machine. Hij stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is binnengehaald, blijft staan. Via Maton: verwijder de Slack-koppeling in Maton en verwijder de Maton-API-sleutel die je hebt verstrekt. Een Slack-beheerder kan beide apps ook uit de workspace verwijderen via Apps beheren.
