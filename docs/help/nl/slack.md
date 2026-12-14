---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit de Inbox berichten namens jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## Wat The Machine leest

De gesprekken waarvan je deel uitmaakt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest The Machine de afgelopen 7 dagen en daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een kanaal waar weinig gebeurt, wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine die meteen.

Ongeveer een jaar aan oudere berichten wordt later beetje bij beetje toegevoegd als [geschiedenis](history.md).

Personen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Als je op een specifiek bericht wilt reageren, houd je de muisaanwijzer erboven en kies je **Reageren in thread**, of tik je op je telefoon op het bericht. Het bericht waarop je reageert, krijgt een kader. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd totdat je op **Versturen** drukt. Met Enter voeg je een nieuwe regel toe. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het bericht verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een direct bericht aan één persoon als concept opstellen. Een reactie op het Slack-bericht waaruit een to-do is ontstaan, komt in de thread van dat bericht. Het concept heeft het label **In thread** en wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Met Inloggen met Slack kun je vanaf het dashboard je eigen reactie toevoegen of ongedaan maken. Die wordt pas verstuurd als je erop drukt. Een login van vóór de toevoeging van reacties heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Via een Maton API-sleutel gelezen Slack-berichten kunnen geen reacties versturen.

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of je Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Ook wordt er geen AI-model getraind op je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom zie je elk bericht voordat het wordt verstuurd.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en vervolgens **Inloggen met Slack**. Geef Slack toestemming. Koppel op je eigen computer eerst je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen. Een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen, dus het duurt een paar uur voordat de oudere berichten zijn binnengehaald.

Een bestaande Maton-koppeling blijft werken. Open die via **Koppelingen** en vervolgens **Chat**, en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack en kies **Details** en vervolgens **Ontkoppelen**. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast drukken op je installatiepagina.

## Verwijderen uit Slack

Als je bent ingelogd met Slack: open in Slack de pagina Apps beheren van je workspace en verwijder The Machine. Hij stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is binnengehaald, blijft staan. Via Maton: verwijder de Slack-koppeling in Maton en verwijder de Maton API-sleutel die je hebt verstrekt. Een Slack-beheerder kan beide apps ook verwijderen uit de workspace, via Apps beheren.
