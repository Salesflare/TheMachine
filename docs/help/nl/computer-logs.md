---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de eigen logboeken van je computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op **Doe het** tikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## Wat er wordt gelezen

Op Linux met systemd leest je Machine het logboek van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma's. Op Omarchy controleert hij ook Hyprland en de balk. Hij leest nooit het volledige systeemlogboek en vraagt nooit om extra toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is gecrasht. Nooit wat er in een logregel staat, dus er wordt geen logtekst bewaard of van je computer verstuurd.

## Wat als een probleem telt

Een service die steeds opnieuw start, meerdere keren op een dag uitvalt of uit blijft staan, een service die geen geheugen meer heeft en een programma dat is gecrasht. Op Omarchy ook een crash van Hyprland of de balk, en fouten in je Hyprland-instellingen.

Eén keer opnieuw starten of één mislukte start is normaal en blijft onopgemerkt. Dat geldt ook voor een service die een paar keer uitviel en daarna weer goed draaide, en een mislukte service die niet hoeft te starten: een service die niet is ingeschakeld en die geen andere service of timer start.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven onopgemerkt. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw gestart. Ontwikkelaarsruns blijven ook onopgemerkt: wat een codeeragent uitvoert, tests en programma's die vanuit een tijdelijke map of cachemap worden uitgevoerd. Een programma dat steeds opnieuw crasht, levert één to-do op met hoe vaak en wanneer dat is gebeurd.

Een script wordt genoemd bij zijn eigen naam, zoals backup.py, niet als python3 of node. Een service die je Machine voor een van je Koppelingen uitvoert, wordt genoemd naar die koppeling, zoals Signal.

## Wat je krijgt

Een to-do waarin in gewone woorden staat wat er is gebeurd, waarom het belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom staan onder **Meer weergeven**, behalve bij een service die steeds opnieuw start: de chat onderzoekt dat voor je. Vraag ernaar in de chat en The Machine onderzoekt het. Alles wat hij wijzigt, wacht op je akkoord, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** bij de to-do. Voor een service van jou die uit blijft staan, start hij de service opnieuw. Op Omarchy zet hij de balk weer aan. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat bij de to-do. Hij komt nooit aan de eigen services van The Machine of de OpenClaw Gateway.

Voor hetzelfde probleem verschijnt hoogstens één to-do per twee weken, en nooit zolang de bijbehorende to-do nog openstaat. Er verschijnen hoogstens twee nieuwe to-do's per dag. Een to-do over een service die uitstaat, wordt automatisch gesloten zodra die service weer draait of het probleem is opgelost.

## In een terminal

`assistant doctor` toont dezelfde problemen van de afgelopen dag.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat ook in `assistant doctor`.

Bij een gehoste Machine zorgen wij ervoor dat de server blijft draaien. Problemen ermee gaan naar het team van The Machine, niet naar jou als to-do's.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw.
