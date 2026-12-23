---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit Inbox berichten namens jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## Wat het leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Wanneer je koppelt, leest het de afgelopen 7 dagen en daarna alle nieuwe berichten. Het wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een stil kanaal wordt ongeveer één keer per dag gelezen. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine die meteen.

Ongeveer een jaar aan oudere berichten wordt later, beetje bij beetje, opgehaald als [geschiedenis](history.md).

Een doorgestuurd bericht wordt opgehaald met de naam van de schrijver, een bericht van een app met de tekst ervan en een gedeeld bestand met de bestandsnaam. Het bestand zelf wordt niet gelezen.

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account niet meer bestaat, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat je kunt versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Wil je reageren op een specifiek bericht, beweeg er dan met de muisaanwijzer overheen en kies **Reageren in thread**, of tik op een telefoon op het bericht. Het bericht waarop je reageert, krijgt een kader. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd tot je op **Versturen** drukt. Met Enter begin je een nieuwe regel. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het verstuurt. Kun je met je koppeling niets plaatsen of ben je geen lid meer, dan kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept voor een direct bericht aan één persoon bevatten. Een reactie op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. Het concept heeft het label **In thread** en wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Met Inloggen met Slack kun je vanuit het dashboard je eigen reactie toevoegen of ongedaan maken. Die wordt pas geplaatst wanneer je erop drukt. Een login van vóór de introductie van reacties heeft geen reactieknop. Op de Slack-kaart staat dan **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt toevoegen. Via Slack met een Maton API-sleutel kun je geen reacties versturen.

## The Machine in Slack

Als je team dit beschikbaar heeft, vermeld je The Machine of stuur je hem een bericht in Slack. Je eigen Machine antwoordt dan. Onder **Koppelingen**, **Chat**, **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of een beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken. Je accountpagina wordt geopend in de browser. Daarna geef je toestemming in Slack. Sommige teams kunnen dit gebruiken zolang het wordt getest.

Vraag hem wat je Claude of ChatGPT zou vragen wanneer The Machine is gekoppeld: wat er op je to-do-lijst staat, wat er vandaag op het programma staat, wat iemand heeft geschreven, of om een to-do te snoozen, een andere naam te geven of af te ronden. Hij gebruikt op je Machine dezelfde tools als zij. Werk waarbij iets wordt geschreven of verstuurd, wordt een to-do. Er wordt niets verstuurd zonder jouw toestemming. Op een hallo, bedankt of **help** antwoordt hij meteen.

## Wat het bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Ook wordt er geen AI-model getraind met je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom wordt er niets verstuurd zonder jouw goedkeuring.

Wanneer er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De dienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en daarna **Inloggen met Slack**. Geef vervolgens toestemming in Slack. Koppel je Machine op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen: een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack staat apps toe om ongeveer één gesprek per minuut te lezen. Oudere berichten worden daarom verspreid over een paar uur opgehaald.

Een bestaande Maton-koppeling blijft werken. Open die via **Koppelingen** en daarna **Chat**, en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack, kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast Slack op je installatiepagina.

## Verwijderen uit Slack

Ben je ingelogd met Slack? Open dan de pagina Manage apps van je workspace in Slack en verwijder The Machine. Hij stopt meteen met lezen en vraagt je opnieuw in te loggen. Wat al is opgehaald, blijft staan. Via Maton verwijder je de Slack-koppeling in Maton en verwijder je de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan beide apps ook uit de workspace verwijderen via Manage apps.
