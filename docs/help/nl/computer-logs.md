---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de eigen logboeken van je computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op **Doe het** tikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## Wat hij leest

Op Linux met systemd leest je Machine het logboek van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma's. Op Omarchy controleert hij ook Hyprland en de balk. Hij leest nooit het logboek van het hele systeem en vraagt nooit om meer toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is gecrasht. Niet wat er in een logregel staat, dus logtekst wordt niet bewaard en verlaat je computer niet.

## Wat als een probleem telt

Een service die steeds opnieuw start, een service die meerdere keren op een dag is uitgevallen of uitgevallen blijft, een service die geen geheugen meer had en een programma dat is gecrasht. Op Omarchy ook een crash van Hyprland of de balk, en fouten in je Hyprland-instellingen.

Een enkele herstart of mislukte uitvoering is normaal en blijft onopgemerkt. Dat geldt ook voor een service die een paar keer is uitgevallen of geen geheugen meer had en het daarna weer goed deed, zoals een service die uitviel toen je netwerk wegviel en weer opkwam. Ook een mislukte service waar niets om vraagt, blijft onopgemerkt: een service die niet is ingeschakeld en die geen andere service of timer start.

Een taak die alleen door een timer wordt gestart, is niet uitgevallen terwijl hij wacht op de volgende geplande uitvoering. Er verschijnt een to-do als hij twee keer achter elkaar of drie keer op een dag mislukt. Een latere geslaagde uitvoering sluit die to-do, ook als de taak tussen uitvoeringen inactief is.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven onopgemerkt. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw gestart. Uitvoeringen door ontwikkelaars blijven ook onopgemerkt: wat een programmeeragent uitvoert, tests en programma's die vanuit een tijdelijke map of cachemap worden gestart. Als een programma steeds opnieuw crasht, wordt er één to-do aangemaakt met hoe vaak en wanneer dat gebeurde.

Een script wordt genoemd bij zijn eigen naam, zoals machine/backup/core.py, niet als python3 of node. Een service die je Machine uitvoert voor een van je koppelingen, wordt naar die koppeling genoemd, zoals Signal.

## Wat je krijgt

Een to-do met in gewone taal wat er is gebeurd, waarom dat belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom dat gebeurde, staan onder **Meer weergeven**, behalve bij een service die steeds opnieuw start: de chat onderzoekt dat voor je. Stel een vraag in de chat en The Machine onderzoekt het. Alles wat hij wijzigt, wacht op je akkoord, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** bij de to-do. Als een service van jou uitgevallen blijft, start hij die opnieuw. Op Omarchy brengt hij ook de balk weer terug. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat van de to-do. Hij komt nooit aan de eigen services van The Machine of aan een OpenClaw Gateway, als je die hebt.

Leg uit waarom je **Niet nodig** kiest en die keuze geldt voor de volgende keer: met ‘geen to-do als ik er niets aan kan doen’ blijft dat soort probleem onopgemerkt, voor deze service of voor alle services, afhankelijk van wat je bedoelt. Een probleem dat blijft bestaan, verschijnt nog steeds, tenzij je zegt dat je dat ook niet wilt. **Leren** laat zien wat is onthouden. Als je iets daar vergeet, verschijnen die to-do's weer.

Voor hetzelfde probleem verschijnt hooguit één to-do per twee weken, en nooit zolang de bijbehorende to-do nog openstaat. Er verschijnen hooguit twee nieuwe to-do's per dag. Een to-do over een uitgevallen service wordt gesloten bij de volgende gezondheidscontrole van Machine zodra de service weer actief is of is gewist.

Bij een service die blijft draaien, wordt een to-do over eerdere fouten, herstarts of geheugengebruik gesloten zodra de service minstens 30 minuten goed heeft gedraaid. Een to-do over eerdere fouten blijft open zolang de chat ervan in gebruik is.

## In een terminal

`assistant doctor` toont dezelfde problemen van de afgelopen dag.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat in `assistant doctor`.

Op een gehoste Machine zorgen wij ervoor dat de server blijft draaien: problemen ermee gaan naar het team van The Machine, niet naar jou als to-do's.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw.
