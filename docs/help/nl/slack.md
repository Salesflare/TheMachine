---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit Postvak IN berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest The Machine de berichten van de afgelopen 7 dagen, daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine ze meteen.

Ongeveer een jaar aan oudere berichten wordt later beetje bij beetje opgehaald als [geschiedenis](history.md).

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit [Postvak IN](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Als je op een specifiek bericht wilt reageren, beweeg je de aanwijzer erover en kies je **Reageren in thread**, of tik je op je telefoon op het bericht. Het bericht waarop je reageert, wordt omlijnd. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd tot je op **Versturen** drukt. Met Enter voeg je een nieuwe regel toe. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing te zien voordat je het bericht verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept maken voor een direct bericht aan één persoon. Een reactie op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. In het concept staat **In thread** en het wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Je kunt alleen reacties versturen of verwijderen met een bestaande Slack-gebruikerslogin die al toestemming heeft om reacties te plaatsen. Bij de standaardkoppeling wordt niet om die toestemming gevraagd.

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine staan tot je het verwijdert of je Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login, en er wordt geen AI-model getraind met je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom zie je elk bericht voordat het wordt verstuurd.

Wanneer er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. Die geeft alleen die informatie door aan je Machine en slaat niets op.

## Slack koppelen

1. Kies **Koppelingen**, **Chat**, **Slack** en daarna **Inloggen met Slack**. Geef vervolgens toestemming in Slack. Koppel je Machine op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten worden als eerste opgehaald: een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen, dus oudere berichten worden in de loop van een paar uur opgehaald.

Of gebruik een Maton API-sleutel: log in op maton.ai, koppel Slack daar en kopieer je Maton API-sleutel uit Home. Open daarna **Of gebruik een Maton-API-sleutel** onder Slack en plak de sleutel, of voer `assistant connect slack` uit op je eigen computer. Een Slack-koppeling via Maton blijft gewoon werken.

## Slack verwijderen

- In het dashboard: kies **Koppelingen**, open Slack, kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** kiezen naast Slack op je installatiepagina.

## The Machine verwijderen uit Slack

Als je bent ingelogd met Slack: open in Slack de pagina Apps beheren van je werkruimte en verwijder The Machine. The Machine stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is opgehaald, blijft staan. Via Maton: verwijder de Slack-koppeling in Maton en verwijder de Maton API-sleutel die je hebt gegeven. Een Slack-beheerder kan ook een van beide apps uit de werkruimte verwijderen via Apps beheren.
