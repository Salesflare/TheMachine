---
title: Slack
area: connections
summary: Lees de Slack-gesprekken waaraan je deelneemt en verstuur vanuit Postvak IN berichten als jezelf.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## Wat The Machine leest

De gesprekken waaraan je deelneemt: kanalen, privékanalen, privéberichten en groepsberichten. Bij het koppelen leest The Machine de laatste 7 dagen en daarna alle nieuwe berichten. Hij neemt nooit zelf deel aan een kanaal en opent nooit zelf een gesprek. Een rustig kanaal wordt ongeveer één keer per dag gelezen. Als een to-do de nieuwste berichten nodig heeft, leest The Machine die meteen.

Oudere berichten van ongeveer een jaar geleden worden later beetje bij beetje ingelezen als [geschiedenis](history.md).

Slack laat niet weten wanneer iemand later op een oud bericht reageert. The Machine blijft 30 dagen threads volgen die hij kent en zoekt naar een eerste reactie op berichten van de afgelopen week. Een latere reactie wordt alleen weergegeven als die ook naar het kanaal is verstuurd.

Een doorgestuurd bericht wordt ingelezen met de naam van de afzender, een bericht van een app met de tekst ervan en een gedeeld bestand met de bestandsnaam. Het bestand zelf wordt niet gelezen.

Mensen worden weergegeven met hun naam en apps met hun naam, nooit met een Slack-ID. Iemand van wie het Slack-account niet meer bestaat, wordt weergegeven als een voormalige Slack-gebruiker.

## Wat The Machine kan versturen

Open vanuit de [Inbox](people.md#reply-from-the-timeline) of een to-do een Slack-gesprek en typ in het veld onderaan. Je ziet of je in een thread reageert (**Reageren in thread**) of voor iedereen in het gesprek schrijft (**Bericht** en de naam van de persoon of het kanaal).

Reacties in een thread staan onder het bericht waarop ze reageren, met een lijn ertussen. In een kanaal zie je hoeveel reacties er zijn, bijvoorbeeld **3 reacties**. Selecteer dit om ze daar te lezen. Een ouder bericht waarop iemand opnieuw heeft gereageerd, staat op de plek waar die reactie is binnengekomen. Een reactie die ook naar het kanaal is verstuurd, wordt één keer weergegeven, met de thread waarop die reageert.

Als je een reactie in een thread opent, komt je antwoord in die thread. Vanuit een to-do begint een antwoord in een kanaal of groeps-DM altijd in de thread van het bericht. Selecteer **×** om in plaats daarvan in het gesprek te schrijven.

Wil je in de thread op een ander bericht reageren, beweeg er dan met de muis overheen en kies **Reageren in thread**. Op een telefoon tik je op het bericht. Het bericht waarop je reageert, krijgt een kader en je tekst wordt meegenomen.

Er wordt niets verstuurd voordat je op **Versturen** drukt. In een kanaal of groeps-DM maakt Enter een nieuwe regel. Als je `@name` typt, krijgt niemand daar een melding van. Als je `@channel`, `@here` of `@everyone` typt, krijg je een waarschuwing voordat je het verstuurt. Als je koppeling geen berichten kan plaatsen of je geen lid meer bent, kun je het gesprek alleen lezen.

Een to-do kan nog steeds een concept maken voor een privébericht aan één persoon. Een reactie op het Slack-bericht waar een to-do vandaan komt, wordt in de thread van dat bericht geplaatst. In het concept staat **In thread** en het wacht op je goedkeuring.

Slack-reacties worden bij het bericht weergegeven als emoji. Met **Inloggen met Slack** kun je vanuit het dashboard je eigen reactie toevoegen of intrekken. Die wordt pas verstuurd als je erop klikt. Een login van vóór de introductie van reacties heeft geen knop om te reageren. Op de Slack-kaart staat dan **Opnieuw koppelen om reacties toe te voegen**. Koppel opnieuw als je reacties wilt gebruiken. Een Slack-koppeling via een Maton API-sleutel kan geen reacties versturen.

De eigen emoji’s van je werkruimte, zoals `:party-blob:`, worden in Chat, de Inbox en berichten die je opent als afbeelding weergegeven, ook als reactie. Ze worden meegenomen wanneer je Slack koppelt. Bij zoeken en gekopieerde tekst wordt altijd de naam gebruikt.

Als je Slack al eerder hebt gekoppeld, wordt bij het eerste bericht dat je opent met zo’n emoji gevraagd **De emoji's van je werkruimte weergeven?** Druk op **Toestaan** en sta dit toe in Slack. Je keert terug naar het bericht, waar de emoji als afbeelding wordt weergegeven. Dit wordt maar één keer gevraagd. Kies je **Nee**, dan staat bij Slack onder **Koppelingen** nog steeds **Emoji’s toestaan**. Zonder toestemming zie je de namen. Verder werkt alles hetzelfde.

## The Machine in Slack

Waar dit beschikbaar is voor je team, noem je The Machine in Slack of stuur je hem een bericht. Je eigen Machine antwoordt. Onder **Koppelingen** > **Chat** > **The Machine in Slack** zie je in welke workspaces hij zit. De eigenaar of een beheerder van een Werk-Fleet kan daar op **Toevoegen aan Slack** drukken en daarna op **Toestaan** op de Slack-pagina. Deze functie wordt getest en is beschikbaar voor sommige teams.

Als er bij de workspace staat dat The Machine nog geen bestanden kan lezen, druk je op **Bestanden toestaan**. Staat er dat hij nog geen reacties kan zien, druk je op **Reacties toestaan**. Al het andere werkt ook zonder deze toestemmingen.

Vraag The Machine wat je ook aan Claude of ChatGPT zou vragen als The Machine is gekoppeld: wat er op je to-do-lijst staat, wat er vandaag gepland staat, wat iemand heeft geschreven, of om een to-do te snoozen, een andere naam te geven of af te ronden. The Machine gebruikt op je Machine dezelfde tools als zij. Werk waarbij iets wordt geschreven of verstuurd, wordt een to-do. Er wordt niets verstuurd zonder jouw toestemming. Op een begroeting, bedankje of **help** antwoordt The Machine meteen.

In je privéberichten met hem kan hij reageren op wat je schrijft in plaats van te antwoorden, bijvoorbeeld met een hartje als je hem bedankt. Deze functie wordt getest en is beschikbaar voor sommige mensen. Als je team dit toestaat, ziet hij ook je reacties op zijn berichten aan jou, dus een 👍 kan je antwoord zijn. Andere reacties negeert hij. Zie [Reageren met een emoji](main-chat.md#react-with-an-emoji).

Voorbeelden en uitleg over hoe The Machine in een kanaal antwoordt: [Stel The Machine vragen in Slack en Telegram](ask-in-chat.md).

## Wat The Machine bewaart

Wat The Machine leest, blijft op je Machine staan totdat je het verwijdert of je Machine verwijdert. Een bericht uit de afgelopen week dat je in Slack verwijdert, wordt hier ook verwijderd, meestal binnen een dag. De hostingdienst bewaart geen kopie van je berichten en geen Slack-login. Er wordt geen AI-model getraind met je Slack-berichten. The Machine gebruikt AI, die fouten kan maken. Daarom wordt er niets verstuurd zonder jouw toestemming.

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
