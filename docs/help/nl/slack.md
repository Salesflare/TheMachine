---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit je Inbox berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## Wat wordt gelezen

De gesprekken waaraan je deelneemt: kanalen, privékanalen, directe berichten en groepsberichten. Bij het koppelen leest The Machine de afgelopen 7 dagen, daarna alle nieuwe berichten. Hij wordt nooit zelf lid van een kanaal en opent nooit zelf een gesprek. Een stil kanaal wordt ongeveer één keer per dag gelezen. Heeft een to-do de nieuwste berichten nodig, dan leest The Machine ze meteen.

Ongeveer een jaar aan oudere berichten wordt later beetje bij beetje toegevoegd als [geschiedenis](history.md).

Personen worden getoond met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account is verwijderd, wordt getoond als voormalige Slack-gebruiker.

## Wat je kunt versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) een Slack-kanaal of groeps-DM en typ in het vak onderaan. Beweeg de aanwijzer over een bericht en kies **Reageren in thread** om op een specifiek bericht te antwoorden. Op een telefoon tik je op het bericht. Het bericht waarop je antwoordt, krijgt een kader. Een antwoord op een bericht dat al in een thread staat, blijft in die thread. Kies **×** om terug te gaan naar het kanaal.

Er wordt niets verstuurd totdat je op **Versturen** drukt. Met Enter voeg je een nieuwe regel toe. Als je `@name` typt, krijgt niemand een melding. Als je `@channel`, `@here` of `@everyone` typt, verschijnt er een waarschuwing voordat je het verstuurt. Als je koppeling geen berichten kan versturen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een direct bericht aan één persoon als concept opstellen. Een antwoord op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. Het concept heeft de status **In thread** en wacht op je goedkeuring.

Reacties in Slack worden bij het bericht getoond. Met Inloggen met Slack kun je vanaf het dashboard je eigen reactie toevoegen of ongedaan maken. Die wordt pas verstuurd als je erop drukt. Een login van vóór de introductie van reacties heeft geen reactieknop. Op de Slack-kaart staat **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Via Slack met een Maton API-sleutel kun je geen reacties versturen.

## The Machine in Slack

Als je team The Machine kan gebruiken, vermeld hem dan in Slack of stuur hem een bericht. Je eigen Machine antwoordt. Onder **Koppelingen**, **Chat**, **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of een beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken. Je accountpagina wordt geopend in de browser. Geef The Machine daarna toestemming in Slack. Een aantal teams kan hem gebruiken terwijl we hem testen.

## Wat wordt bewaard

Wat The Machine leest, blijft op je Machine totdat je het of de Machine verwijdert. De hostingdienst bewaart geen kopieën van je berichten en geen Slack-login. Er wordt geen AI-model getraind met je Slack-gegevens. The Machine gebruikt AI, die fouten kan maken. Daarom wordt er niets verstuurd zonder je goedkeuring.

Wanneer er een bericht binnenkomt, laat Slack de hostingdienst weten in welk gesprek iets nieuws is. Die informatie wordt alleen doorgestuurd naar je Machine en nergens opgeslagen.

## Koppelen

1. Ga naar **Koppelingen**, **Chat**, **Slack** en vervolgens **Inloggen met Slack**. Geef The Machine toestemming in Slack. Koppel hem op je eigen computer eerst aan je account op themachine.computer.
2. Nieuwe berichten en directe berichten worden als eerste opgehaald. Een gesprek met een nieuw bericht wordt als volgende gelezen, meestal binnen een paar minuten. Slack laat apps ongeveer één gesprek per minuut lezen, dus oudere berichten worden in de loop van een paar uur opgehaald.

Een bestaande Maton-koppeling blijft werken. Open die via **Koppelingen** en daarna **Chat**, en druk op **Inloggen met Slack**. Log in als dezelfde Slack-gebruiker in dezelfde workspace om je geschiedenis en instellingen te behouden.

## Verwijderen

- In het dashboard: ga naar **Koppelingen**, open Slack en kies **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** ernaast drukken op je installatiepagina.

## Verwijderen uit Slack

Als je met Slack bent ingelogd, open je in Slack de pagina Apps beheren van je workspace en verwijder je The Machine. Hij stopt meteen met lezen en vraagt je om opnieuw in te loggen. Wat al is opgehaald, blijft staan. Via Maton verwijder je de Slack-koppeling in Maton en wis je de Maton API-sleutel die je hebt opgegeven. Een Slack-beheerder kan een van beide apps ook uit de workspace verwijderen via Apps beheren.
