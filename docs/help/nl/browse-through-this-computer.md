---
title: Browsen via je desktopapp
area: troubleshooting
summary: Laat de browser van je gehoste Machine via de computer lopen waarop de desktopapp draait, zodat websites je eigen internetverbinding zien.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Sommige sites, zoals LinkedIn, weigeren logins vanuit een browser in de cloud. Als je bent ingelogd in de [desktopapp](desktop-app.md), kan de browser van je gehoste Machine voortaan via die computer verbinding maken. Sites zien dan je internetverbinding thuis of op kantoor, niet die van een datacenter.

## Inschakelen

Deze functie komt naar gehoste Machines, maar is daar nog niet beschikbaar. Zodra de functie beschikbaar is voor je Machine, staat die standaard aan. In de **Instellingen** van de desktopapp staat de schakelaar **Laat mijn Machine via deze computer browsen**. Zet die uit en de browser van je Machine maakt meteen weer rechtstreeks verbinding.

Terwijl de browser van je Machine dit gebruikt, tonen het robotvak en het appicoon in de menubalk of taakbalk **Je Machine browst via deze computer**.

## Wat er via de computer loopt

Alleen de browser van je Machine, naar websites: poorten 80 en 443 op openbare internetadressen. De app maakt nooit verbinding met deze computer zelf, je thuis- of kantoornetwerk of andere privéadressen, en opent geen poorten op je computer. De snelheid is beperkt tot 4 MB/s voor downloads, 1 MB/s voor uploads en 2 GB per dag.

## Als de computer uitstaat

De browser van je Machine maakt rechtstreeks verbinding vanaf je Machine. Zodra de app weer actief is, loopt de verbinding weer via de computer.
