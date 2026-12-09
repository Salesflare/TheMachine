---
title: Slack
area: connections
summary: De kanalen en directe berichten waar je deel van uitmaakt. Stuurt pas een direct bericht nadat je dat hebt goedgekeurd.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## Wat de app leest

De gesprekken waar je deel van uitmaakt: kanalen, privékanelen, directe berichten en groepsberichten. Bij het koppelen leest de app de afgelopen 7 dagen en daarna alle nieuwe berichten. Hij neemt nooit zelf deel aan een kanaal of opent zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine het kanaal meteen.

Ongeveer een jaar aan oudere berichten komt later beetje bij beetje binnen als [geschiedenis](history.md).

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt weergegeven als voormalige Slack-gebruiker.

## Wat de app kan versturen

Een direct bericht aan één persoon, namens jou, en alleen nadat je het op de to-do hebt goedgekeurd. Een antwoord op het Slack-bericht waar een to-do vandaan komt, wordt geplaatst in de thread van dat bericht, in het directe bericht of kanaal. In het concept staat **In thread**. De app plaatst nooit zelf een nieuw bericht in een kanaal.

## Wat de app bewaart

Wat de app leest, blijft op je Machine staan totdat je het verwijdert of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Er wordt geen AI-model getraind op je Slack. The Machine gebruikt AI, die fouten kan maken, dus je ziet elk bericht voordat het wordt verstuurd.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek er nieuws is. De hostingdienst geeft alleen die informatie door aan je Machine en bewaart niets.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack**, kies **Inloggen met Slack** en geef toestemming in Slack. Gebruik je je eigen computer, koppel die dan eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen: gesprekken met een nieuw bericht worden als volgende gelezen, meestal binnen een paar minuten. Slack staat apps toe om ongeveer één gesprek per minuut te lezen, dus oudere berichten komen in de loop van een paar uur binnen.

Je kunt ook een Maton API-sleutel gebruiken: log in op maton.ai, koppel Slack daar en kopieer je Maton API-sleutel vanuit Home. Open daarna **Of gebruik een Maton-API-sleutel** onder Slack en plak de sleutel, of voer `assistant connect slack` uit op je eigen computer. Een Slack-koppeling via Maton blijft gewoon werken.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack en kies **Details** en daarna **Ontkoppelen**. Wat al is binnengekomen, blijft staan.
- Op een gehoste Machine kun je ook **Verwijderen** naast Slack kiezen op je installatiepagina.

## Slack verwijderen

Als je bent ingelogd met Slack: open de pagina Apps beheren van je Slack-werkruimte en verwijder The Machine. De app stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is binnengekomen, blijft staan. Als je Slack via Maton gebruikt, verwijder dan de Slack-koppeling in Maton en verwijder de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan ook een van beide apps uit de werkruimte verwijderen via Apps beheren.
