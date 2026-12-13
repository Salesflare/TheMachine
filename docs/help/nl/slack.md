---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit de Inbox berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest The Machine de afgelopen 7 dagen en daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een stil kanaal wordt ongeveer één keer per dag gelezen. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine het kanaal meteen.

Ongeveer een jaar aan oudere berichten wordt later, beetje bij beetje, opgehaald als [geschiedenis](history.md).

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als voormalige Slack-gebruiker.

## Wat je kunt versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Wil je op een specifiek bericht reageren, beweeg er dan met de muis overheen en kies **Reageren in thread**, of tik op je telefoon op het bericht. Het bericht waarop je reageert, krijgt een kader. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt pas iets verstuurd als je op **Versturen** drukt. Met Enter begin je een nieuwe regel. Als je `@name` typt, krijgt niemand daar een melding van. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het verstuurt. Kun je met je koppeling niets plaatsen of ben je geen lid meer, dan kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept voor een direct bericht aan één persoon maken. Een reactie op het Slack-bericht waar een to-do vandaan komt, komt in de thread van dat bericht. In het concept staat **In thread**. Het wordt pas verstuurd nadat je het hebt goedgekeurd.

Slack-reacties worden bij het bericht weergegeven. Met Inloggen met Slack kun je via het dashboard je eigen reactie toevoegen of intrekken. Die wordt pas verstuurd als je erop drukt. Bij een login van vóór de introductie van reacties staat geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel Slack opnieuw als je reacties wilt gebruiken. Via Slack lezen met een Maton API-sleutel kun je geen reacties versturen.

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Ook wordt geen AI-model getraind met je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom zie je elk bericht voordat het wordt verstuurd.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De hostingdienst geeft alleen die informatie door aan je Machine en bewaart niets.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack**, kies **Inloggen met Slack** en geef toestemming in Slack. Koppel de Machine op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen. Een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen, dus het ophalen van oudere berichten duurt een paar uur.

Of gebruik een Maton API-sleutel: log in op maton.ai, koppel Slack daar en kopieer je Maton API-sleutel vanuit Home. Open daarna onder Slack **Of gebruik een Maton-API-sleutel** en plak de sleutel, of voer `assistant connect slack` uit op je eigen computer. Een Slack-koppeling via Maton blijft werken zoals die is.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack, kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast kiezen op je installatiepagina.

## De app in Slack verwijderen

Als je bent ingelogd met Slack: open in Slack de pagina Apps beheren van je workspace en verwijder The Machine. Het lezen stopt meteen en je wordt gevraagd opnieuw in te loggen. Wat al is opgehaald, blijft staan. Via Maton verwijder je de Slack-koppeling in Maton en verwijder je de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan ook een van beide apps verwijderen uit de workspace, via Apps beheren.
