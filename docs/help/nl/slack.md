---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit je Inbox berichten namens jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, privéberichten en groepsberichten. Bij het koppelen leest The Machine de berichten van de afgelopen 7 dagen en daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine die meteen.

Oudere berichten, tot ongeveer een jaar terug, worden later beetje bij beetje toegevoegd als [geschiedenis](history.md).

Personen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het veld onderaan. Wil je op een specifiek bericht reageren, beweeg er dan met de aanwijzer overheen en kies **Reageren in thread**. Op je telefoon tik je op het bericht. Het bericht waarop je reageert, wordt omlijnd. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Kies **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd voordat je op **Versturen** drukt. Met Enter voeg je een nieuwe regel toe. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je iets verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept voor een privébericht aan één persoon maken. Een reactie op het Slack-bericht waar een to-do vandaan komt, komt in de thread van dat bericht. Het concept vermeldt **In thread** en wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Met Inloggen met Slack kun je vanuit het dashboard je eigen reactie toevoegen of verwijderen. Die wordt pas verstuurd als je erop drukt. Een login van vóór de toevoeging van reacties heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Via een Maton API-sleutel kan Slack geen reacties versturen.

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of je Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Er wordt ook geen AI-model getraind op je Slack-berichten. The Machine gebruikt AI, en die kan fouten maken. Daarom wordt er niets verstuurd zonder jouw goedkeuring.

Wanneer er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws is. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Kies **Connections**, **Chat**, **Slack** en daarna **Inloggen met Slack**. Geef toestemming in Slack. Koppel op je eigen computer eerst je account op themachine.computer.
2. Nieuwe berichten en privéberichten komen als eerste binnen. Een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack staat apps toe ongeveer één gesprek per minuut te lezen, dus oudere berichten komen in de loop van een paar uur binnen.

Een bestaande Maton-koppeling blijft werken. Open die via **Connections** en **Chat**, en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde werkruimte om je geschiedenis en instellingen te behouden.

## Ontkoppelen

- In het dashboard: kies **Connections**, open Slack en kies **Details**. Druk daarna op **Ontkoppelen**. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina op **Verwijderen** naast Slack drukken.

## Slack verwijderen

Als je bent ingelogd met Slack: open in Slack de pagina Apps beheren van je werkruimte en verwijder The Machine. The Machine stopt meteen met lezen en vraagt je opnieuw in te loggen. Wat al is binnengehaald, blijft staan. Via Maton verwijder je de Slack-koppeling in Maton en verwijder je de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan een van beide apps ook verwijderen uit de werkruimte via Apps beheren.
