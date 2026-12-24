---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de eigen logboeken van je computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op **Doe het** tikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## Wat hij leest

Op Linux met systemd leest je Machine het logboek van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma’s. Op Omarchy controleert hij ook Hyprland en de balk. Hij leest nooit het logboek van het hele systeem en vraagt nooit om meer toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is gecrasht. Niet wat er in een logregel staat. Er wordt dus geen logtekst bewaard of van je computer verstuurd.

## Wat als probleem telt

Een service die steeds opnieuw start, een service die meerdere keren op een dag is uitgevallen of uit blijft, een service die geen geheugen meer had en een programma dat is gecrasht. Op Omarchy ook een crash van Hyprland of de balk, en fouten in je Hyprland-instellingen.

Eén keer opnieuw starten of één mislukte uitvoering is normaal en blijft onopgemerkt. Dat geldt ook voor een service die een paar keer uitvalt en daarna weer goed werkt, zoals een service die uitvalt als je netwerk wegvalt en weer opkomt. Ook een mislukte service waar niets om vraagt, blijft onopgemerkt: een service die niet is ingeschakeld en die geen andere service of timer start.

Een taak die alleen door een timer wordt gestart, geldt niet als uitgevallen terwijl hij op de volgende geplande uitvoering wacht. Er verschijnt een to-do als de taak twee keer achter elkaar of drie keer op één dag mislukt. Een latere geslaagde uitvoering sluit die to-do, ook als de taak tussen uitvoeringen inactief is.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven onopgemerkt. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw gestart. Uitvoeringen door ontwikkelaars blijven ook onopgemerkt: wat een codeeragent uitvoert, tests en programma’s die vanuit een tijdelijke map of cachemap worden gestart. Als een programma steeds opnieuw crasht, maakt hij één to-do met hoe vaak en wanneer dat is gebeurd.

Een script wordt bij zijn eigen naam genoemd, zoals machine/backup/core.py, niet als python3 of node. Een service die je Machine voor een van je koppelingen uitvoert, wordt naar die koppeling genoemd, zoals Signal.

## Wat je krijgt

Een to-do die in gewone taal vertelt wat er is gebeurd, waarom dat belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom het is gebeurd, staan onder **Meer weergeven**, behalve bij een service die steeds opnieuw start: de chat onderzoekt dat voor je. Vraag het in de chat en The Machine onderzoekt het. Alles wat hij verandert, wacht op je akkoord, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** in de to-do. Als een service van jou uit blijft, start hij die opnieuw. Op Omarchy brengt hij de balk weer terug. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat van de to-do. Hij raakt nooit de eigen services van The Machine aan, of een OpenClaw Gateway als je die hebt.

Voor hetzelfde probleem verschijnt maximaal één to-do per twee weken, en nooit zolang de bijbehorende to-do nog openstaat. Er verschijnen maximaal twee nieuwe to-do’s per dag. Een to-do over een service die uit staat, wordt gesloten bij de volgende statuscontrole van Machine zodra de service weer draait of is gewist.

Voor een service die blijft draaien, wordt een to-do over eerdere fouten of herstarts gesloten zodra de service minstens 30 minuten goed heeft gedraaid. Een to-do over eerdere fouten blijft open zolang de chat ervan in gebruik is.

## In een terminal

`assistant doctor` geeft dezelfde problemen van de afgelopen dag weer.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat in `assistant doctor`.

Op een gehoste Machine zorgen wij ervoor dat de server blijft draaien. Problemen worden gemeld aan het team van The Machine, niet aan jou als to-do’s.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw.
