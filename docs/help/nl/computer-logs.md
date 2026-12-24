---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de eigen logboeken van je computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op Doe het tikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## Wat hij leest

Op Linux met systemd leest je Machine het logboek van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma's. Op Omarchy controleert hij ook Hyprland en de balk. Hij leest nooit het logboek van het hele systeem en vraagt nooit om extra toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is vastgelopen. Niet wat er in een logregel staat, dus logtekst wordt niet bewaard en verlaat je computer niet.

## Wat als een probleem telt

Een service die steeds opnieuw opstart, meerdere keren op een dag is mislukt of uit blijft staan, een service die geen geheugen meer had en een programma dat is vastgelopen. Op Omarchy ook een crash van Hyprland of de balk, en fouten in je Hyprland-instellingen.

Eén keer opnieuw opstarten of één mislukte uitvoering is normaal en blijft onopgemerkt. Hetzelfde geldt voor een service die een paar keer mislukte en daarna weer goed werkte, zoals een service die uitviel toen je netwerk wegviel en weer werkte zodra het netwerk terug was. Ook een mislukte service die niets hoeft uit te voeren blijft onopgemerkt: een service die niet is ingeschakeld en niet door een andere service of timer wordt gestart.

Een taak die alleen door een timer wordt gestart, geldt niet als uitgevallen terwijl hij wacht op de volgende geplande uitvoering. Er verschijnt een to-do als de taak twee keer achter elkaar of drie keer op één dag mislukt. Een latere geslaagde uitvoering sluit die to-do, ook als de taak tussen uitvoeringen inactief is.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven buiten beeld. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw gestart. Ontwikkelwerk blijft ook buiten beeld: wat een codeeragent uitvoert, tests en programma's die vanuit een tijdelijke map of cachemap worden gestart. Een programma dat steeds opnieuw crasht, levert één to-do op met hoe vaak en wanneer dat gebeurde.

Een script wordt genoemd naar zijn eigen naam, zoals machine/backup/core.py, niet naar python3 of node. Een service die je Machine uitvoert voor een van je koppelingen, krijgt de naam van die koppeling, zoals Signal.

## Wat je krijgt

Een to-do met een duidelijke uitleg van wat er is gebeurd, waarom dat belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom het probleem is ontstaan, staan onder **Meer weergeven**. Bij een service die steeds opnieuw opstart, zoekt de chat dat voor je uit. Vraag ernaar in de chat en The Machine onderzoekt het. Alles wat hij wijzigt, wacht op je akkoord, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** bij de to-do. Als een service van jou uit blijft staan, start hij die opnieuw. Op Omarchy zet hij de balk weer aan. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat van de to-do. Hij raakt nooit de eigen services van The Machine of de OpenClaw Gateway aan.

Voor hetzelfde probleem verschijnt hooguit eens per twee weken een to-do, en nooit zolang de to-do nog openstaat. Er verschijnen maximaal twee nieuwe to-do's per dag. Een to-do over een service die uitstaat, wordt gesloten bij de volgende gezondheidscontrole van Machine zodra de service weer werkt of is verwijderd.

Voor een service die blijft draaien, wordt een to-do over eerdere fouten of herstarts gesloten zodra de service minstens 30 minuten goed heeft gedraaid. Een to-do over eerdere fouten blijft open zolang de chat ervan in gebruik is.

## In een terminal

`assistant doctor` toont dezelfde problemen van de afgelopen dag.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat ook in `assistant doctor`.

Op een gehoste Machine zorgen wij ervoor dat de server blijft draaien. Problemen ermee gaan naar het team van The Machine, niet naar jou als to-do's.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw.
