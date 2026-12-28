---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit Postvak IN berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, privéberichten en groepsberichten. Bij het koppelen leest The Machine de laatste 7 dagen en daarna alle nieuwe berichten. Hij neemt nooit zelf deel aan een kanaal en opent nooit zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine die meteen.

Oudere berichten van ongeveer een jaar geleden worden later beetje bij beetje ingelezen als [geschiedenis](history.md).

Een doorgestuurd bericht wordt ingelezen met de naam van de afzender, een bericht van een app met de tekst ervan en een gedeeld bestand met de bestandsnaam. Het bestand zelf wordt niet gelezen.

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account niet meer bestaat, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit [Postvak IN](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Als je op een specifiek bericht wilt reageren, beweeg je de muisaanwijzer erboven en kies je **Reageren in thread**. Op je telefoon tik je op het bericht. Het bericht waarop je reageert, krijgt een omlijning. Een reactie op een bericht dat al in een thread staat, blijft in die thread. Selecteer **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd totdat je op **Versturen** drukt. Met Enter voeg je een nieuwe regel toe. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het bericht verstuurt. Als je koppeling geen berichten kan plaatsen of als je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept maken voor een privébericht aan één persoon. Een reactie op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. In het concept staat **In thread** en het wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven. Als je **Inloggen met Slack** gebruikt, kun je vanuit het dashboard je eigen reactie toevoegen of verwijderen. Die wordt pas verstuurd als je erop drukt. Een login van vóór de introductie van reacties heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt toevoegen. Met Slack via een Maton API-sleutel kun je geen reacties versturen.

## The Machine in Slack

Als The Machine beschikbaar is voor je team, kun je The Machine noemen of er een bericht naartoe sturen in Slack. Je eigen Machine antwoordt dan. Onder **Koppelingen**, **Chat** en **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken. Je accountpagina wordt geopend in de browser. Sta de koppeling daarna toe in Slack. De functie is beschikbaar voor sommige teams terwijl we hem uitproberen.

Vraag The Machine wat je ook aan Claude of ChatGPT zou vragen als The Machine is gekoppeld: wat er op je to-do-lijst staat, wat er vandaag gepland staat, wat iemand heeft geschreven, of om een to-do te snoozen, een andere naam te geven of af te ronden. The Machine gebruikt op je Machine dezelfde tools als zij. Werk waarbij iets wordt geschreven of verstuurd, wordt een to-do. Er wordt niets verstuurd zonder jouw toestemming. Op een begroeting, bedankje of **help** antwoordt The Machine meteen.

Voorbeelden en uitleg over hoe The Machine in een kanaal antwoordt: [Stel The Machine vragen in Slack en Telegram](ask-in-chat.md).

## Wat The Machine bewaart

Alles wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of je Machine verwijdert. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Er wordt ook geen AI-model getraind op je Slack. The Machine gebruikt AI, die fouten kan maken. Daarom wordt er niets verstuurd zonder jouw goedkeuring.

Als er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws staat. De hostingdienst geeft alleen die informatie door aan je Machine en slaat niets op.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en kies **Inloggen met Slack**. Sta de koppeling daarna toe in Slack. Koppel je Machine op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en privéberichten worden als eerste ingelezen. Een gesprek met een nieuw bericht wordt daarna gelezen, meestal binnen een paar minuten. Slack staat apps toe om ongeveer één gesprek per minuut te lezen, dus oudere berichten worden in de loop van een paar uur ingelezen.

Een bestaande Maton-koppeling blijft werken. Open die onder **Koppelingen** en **Chat** en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## De koppeling verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack, kies **Details** en druk op **Ontkoppelen**. Alles wat al is ingelezen, blijft staan.
- Op een gehoste Machine kun je ook op je installatiepagina naast de koppeling op **Verwijderen** drukken.

## Slack verwijderen

Als je met Slack bent ingelogd: open in Slack de pagina Apps beheren van je workspace en verwijder The Machine. The Machine stopt meteen met lezen en vraagt je om opnieuw in te loggen. Alles wat al is ingelezen, blijft staan. Als je Maton gebruikt: verwijder de Slack-koppeling in Maton en verwijder de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan beide apps ook uit de workspace verwijderen via Apps beheren.
