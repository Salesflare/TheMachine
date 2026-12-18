---
title: Slack
area: connections
summary: Lees Slack-gesprekken waaraan je deelneemt en verstuur vanuit je Inbox berichten namens jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## Wat hij leest

De gesprekken waarvan je lid bent: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest hij de laatste 7 dagen, daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een rustig kanaal leest hij ongeveer één keer per dag. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine die meteen.

Berichten van ongeveer een jaar oud komen later binnen als [geschiedenis](history.md), beetje bij beetje.

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account niet meer bestaat, wordt weergegeven als voormalige Slack-gebruiker.

## Wat hij kan versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Wil je op een specifiek bericht reageren, beweeg er dan met de muis over en kies **Reageren in thread**, of tik op het bericht op je telefoon. Het bericht waarop je reageert, krijgt een kader. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Kies **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd totdat je op **Versturen** drukt. Met Enter begin je een nieuwe regel. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het verstuurt. Kan je koppeling niets plaatsen of ben je geen lid meer, dan kun je het gesprek alleen lezen.

Een to-do kan nog steeds een direct bericht aan één persoon als concept opstellen. Een reactie op het Slack-bericht waar een to-do uit voortkwam, komt in de thread van dat bericht. Het concept heeft de aanduiding **In thread** en wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Met **Inloggen met Slack** kun je vanuit het dashboard je eigen reactie toevoegen of verwijderen. Die wordt pas verstuurd als je erop drukt. Een login van voordat reacties beschikbaar waren, heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Via Slack dat met een Maton API-sleutel is gekoppeld, kun je geen reacties versturen.

## The Machine in Slack

Als je team deze functie heeft, noem The Machine dan in Slack of stuur hem een bericht. Je eigen Machine antwoordt. Onder **Koppelingen**, **Chat**, **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of een beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken. Je accountpagina wordt geopend in de browser. Sta het daarna toe in Slack. De functie is beschikbaar voor sommige teams terwijl we hem uitproberen.

Vraag hem wat je ook aan Claude of ChatGPT zou vragen als The Machine is gekoppeld: wat er op je to-do-lijst staat, wat er vandaag speelt, wat iemand heeft geschreven, of om een to-do te snoozen, de naam te wijzigen of af te ronden. Hij gebruikt dezelfde tools als zij, op je Machine. Werk waarbij iets wordt geschreven of verstuurd, wordt een to-do. Er wordt niets verstuurd zonder jouw goedkeuring. Op een hallo, bedankje of **help** krijg je meteen antwoord.

## Wat hij bewaart

Wat hij leest, blijft op je Machine staan totdat je het verwijdert of de Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Er wordt ook geen AI-model getraind op je Slack. The Machine gebruikt AI, en die kan fouten maken. Daarom wordt er niets verstuurd zonder jouw goedkeuring.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Kies **Koppelingen**, **Chat**, **Slack** en daarna **Inloggen met Slack**. Sta het toe in Slack. Koppel het op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten komen als eerste binnen: een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen. Oudere berichten worden daarom in de loop van een paar uur ingelezen.

Een bestaande Maton-koppeling blijft werken. Open die via **Koppelingen** en daarna **Chat**, en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: kies **Koppelingen**, open Slack, kies **Details** en daarna **Ontkoppelen**. Wat al is binnengehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** drukken naast de koppeling op je installatiepagina.

## Verwijderen uit Slack

Als je bent ingelogd met Slack: open de pagina Apps beheren van je workspace in Slack en verwijder The Machine. Hij stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is binnengehaald, blijft staan. Via Maton verwijder je de Slack-koppeling in Maton en verwijder je de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan beide apps ook uit de workspace verwijderen via Apps beheren.
