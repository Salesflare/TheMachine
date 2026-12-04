---
title: Problemen op je computer
area: troubleshooting
summary: Je Machine leest de logboeken op zijn computer en vertelt je over echte problemen, met de oorzaak en een oplossing. Een oplossing wordt alleen uitgevoerd als je op **Doe het** tikt.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## Wat hij leest

Op Linux met systemd leest je Machine het logboek van je eigen gebruikerssessie: je eigen services en de crashrapporten van je eigen programma's. Op Omarchy controleert hij ook Hyprland en de bar. Hij leest nooit het volledige systeemlogboek en vraagt nooit om extra toegang.

Hij leest welke service is gestopt, hoe dat is gebeurd en welk programma is gecrasht. Niet wat er in een logregel staat, dus er wordt geen logtekst bewaard of van je computer verstuurd.

## Wat als een probleem telt

Een service die steeds opnieuw start, meerdere keren op een dag is mislukt of uit blijft, een service die geen geheugen meer had en een programma dat is gecrasht. Op Omarchy ook een crash van Hyprland of de bar en fouten in je Hyprland-instellingen.

Eén keer opnieuw starten of één mislukte uitvoering is normaal en daar krijg je geen melding van. Dat geldt ook voor een service die een paar keer is mislukt en daarna weer goed werkte, zoals een service die uitviel toen je netwerk wegviel en weer terugkwam. Ook een mislukte service die nergens voor nodig is, blijft stil: een service die niet is ingeschakeld en die geen andere service of timer start.

Browsers die door tests en agents worden aangestuurd (headless, Playwright, Puppeteer, CI) blijven buiten beschouwing. Dat geldt ook voor een programma dat stopt terwijl de bijbehorende service wordt gestopt of opnieuw gestart. Hetzelfde geldt voor ontwikkelwerk: wat een codeeragent uitvoert, tests en programma's die vanuit een tijdelijke map of cachemap worden gestart. Als een programma steeds opnieuw crasht, maakt dat één to-do met hoe vaak en wanneer dat gebeurde.

Een script krijgt de naam van het script zelf, zoals backup.py, niet van python3 of node. Een service die je Machine voor een van je Koppelingen uitvoert, krijgt de naam van die koppeling, zoals Signal.

## Wat je krijgt

Een to-do met in gewone taal wat er is gebeurd, waarom dat belangrijk is en wat je kunt doen. De opdrachten die laten zien waarom, staan onder **Meer weergeven**. Bij een service die steeds opnieuw start, zoekt de chat dat voor je uit. Stel je vraag in de chat en The Machine zoekt het uit. Alles wat hij wijzigt, gebeurt pas nadat je akkoord bent gegaan, net als bij **Doe het**.

Als er een veilige oplossing is, staat **Doe het** in de to-do. Als een service van jou uit blijft, start hij die opnieuw. Op Omarchy zet hij ook de bar weer aan. **Doe het** voert alleen die opdracht uit en het resultaat verschijnt in de chat van de to-do. Hij komt nooit aan de eigen services van The Machine of de OpenClaw Gateway.

Voor hetzelfde probleem krijg je hooguit één to-do per twee weken, en nooit zolang de bijbehorende to-do nog openstaat. Je krijgt maximaal twee nieuwe to-do's per dag. Een to-do over een service die uit staat, wordt automatisch gesloten zodra de service weer werkt of het probleem is opgelost. Een to-do over een service die steeds mislukte of opnieuw startte, wordt automatisch gesloten zodra de service 30 minuten goed heeft gewerkt, tenzij je in de to-do aan het chatten bent.

## In een terminal

`assistant doctor` toont dezelfde problemen van de afgelopen dag.

## Andere computers

Op macOS, Windows en computers zonder systemd leest hij niets. Dat staat ook in `assistant doctor`.

Op een gehoste Machine zorgen wij ervoor dat de server blijft werken. Problemen daarmee gaan naar het team van The Machine, niet naar jou als to-do's.

## Uitschakelen

Stel `"computer_logs": false` in config.json in en start de service opnieuw op.
