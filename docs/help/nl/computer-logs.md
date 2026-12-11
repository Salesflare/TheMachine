---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de eigen logs van je computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op **Doe het** klikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## Wat hij leest

Op Linux met systemd leest je Machine de log van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma's. Op Omarchy controleert hij ook Hyprland en de balk. Hij leest nooit de log van het hele systeem en vraagt nooit om extra toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is gecrasht. Niet wat er in een logregel staat. Zo wordt er geen logtekst bewaard of van je computer verstuurd.

## Wat als een probleem telt

Een service die steeds opnieuw start, een service die meerdere keren op een dag is mislukt of niet meer actief is, een service die geen geheugen meer had en een programma dat is gecrasht. Op Omarchy ook een crash van Hyprland of de balk, en fouten in je Hyprland-instellingen.

Eén keer opnieuw starten of één mislukte start is normaal en blijft onvermeld. Hetzelfde geldt voor een service die een paar keer is mislukt en daarna weer goed werkte, bijvoorbeeld een service die uitviel door je netwerk en weer actief werd. Ook een mislukte service waarvoor niets om een start vraagt, blijft onvermeld. Dat is een service die niet is ingeschakeld en die geen andere service of timer start.

Een taak die alleen door een timer wordt gestart, geldt niet als uitgevallen terwijl hij wacht op de volgende geplande start. Er verschijnt een to-do als de taak twee keer achter elkaar of drie keer op één dag mislukt. Een latere geslaagde start sluit die to-do, ook als de taak tussen starts niet actief is.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven onvermeld. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw wordt gestart. Ontwikkelaarsruns blijven ook onvermeld: wat een codeeragent uitvoert, tests en programma's die vanuit een tijdelijke map of cachemap worden gestart. Als een programma steeds opnieuw crasht, verschijnt er één to-do met hoe vaak en wanneer dat is gebeurd.

Een script krijgt de naam van het script zelf, zoals backup.py, niet die van python3 of node. Een service die je Machine voor een van je koppelingen uitvoert, krijgt de naam van die koppeling, zoals Signal.

## Wat je krijgt

Een to-do die in gewone woorden vertelt wat er is gebeurd, waarom dat belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom, staan onder **Meer weergeven**, behalve bij een service die steeds opnieuw start. De chat van die service onderzoekt dat voor je. Stel een vraag in de chat en The Machine onderzoekt het. Alles wat hij verandert, wacht op je akkoord, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** bij de to-do. Bij een service van jou die niet meer actief is, start hij die opnieuw. Op Omarchy zet hij de balk weer aan. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat van de to-do. Hij wijzigt nooit de eigen services van The Machine of de OpenClaw Gateway.

Voor hetzelfde probleem verschijnt er maximaal één to-do per twee weken, en nooit zolang de to-do nog openstaat. Er verschijnen maximaal twee nieuwe to-do's per dag. Een to-do over een service die uitgevallen is, wordt gesloten bij de volgende gezondheidscontrole van The Machine zodra de service weer actief is of is verwijderd.

Bij een service die blijft draaien, wordt een to-do over eerdere fouten of herstarts gesloten zodra de service minstens 30 minuten goed heeft gedraaid. Een to-do over eerdere fouten blijft open zolang de chat ervan in gebruik is.

## In een terminal

`assistant doctor` toont dezelfde problemen van de afgelopen dag.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat in `assistant doctor`.

Bij een gehoste Machine zorgen wij ervoor dat de server blijft draaien. Problemen ermee gaan naar het team van The Machine, niet naar jou als to-do's.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw.
