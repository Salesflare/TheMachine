---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit het Postvak IN berichten namens jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## Wat het leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest het de laatste 7 dagen en daarna alle nieuwe berichten. Het wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een stil kanaal wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine die meteen.

Ongeveer een jaar aan oudere berichten komt later beetje bij beetje binnen als [geschiedenis](history.md).

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand wiens Slack-account is verwijderd, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat het kan versturen

Open vanuit het [Postvak IN](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Als je op een specifiek bericht wilt reageren, beweeg je de aanwijzer erover en kies je **Reageren in thread**, of tik je op een telefoon op het bericht. Het bericht waarop je reageert, wordt omlijnd. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt pas iets verstuurd als je op **Versturen** drukt. Met Enter begin je een nieuwe regel. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, verschijnt er een waarschuwing voordat je het bericht verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een direct bericht aan één persoon als concept opstellen. Een reactie op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. Het concept heeft het label **In thread** en wacht op je goedkeuring.

## Wat het bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Ook wordt er geen AI-model getraind op je Slack. The Machine gebruikt AI, die fouten kan maken. Daarom zie je elk bericht voordat het wordt verstuurd.

Wanneer er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek nieuws is. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en vervolgens **Inloggen met Slack**. Geef Slack toegang. Koppel het op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen: een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack staat apps toe om ongeveer één gesprek per minuut te lezen. Daarom worden oudere berichten in een paar uur ingeladen.

Je kunt ook een Maton API-sleutel gebruiken: log in op maton.ai, koppel daar Slack en kopieer je Maton API-sleutel vanaf de startpagina. Open daarna onder Slack **Of gebruik een Maton-API-sleutel** en plak de sleutel, of voer `assistant connect slack` uit op je eigen computer. Een Slack-koppeling via Maton blijft werken zoals die is.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack en kies **Details** en daarna **Ontkoppelen**. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** ernaast selecteren op je installatiepagina.

## Verwijderen uit Slack

Als je bent ingelogd met Slack: open in Slack de pagina **Apps beheren** van je werkruimte en verwijder The Machine. Het lezen stopt meteen en je wordt gevraagd opnieuw in te loggen. Wat al is binnengehaald, blijft staan. Via Maton: verwijder de Slack-koppeling in Maton en verwijder de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan een van beide apps ook uit de werkruimte verwijderen via **Apps beheren**.
