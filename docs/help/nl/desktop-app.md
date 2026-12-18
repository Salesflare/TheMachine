---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robotje in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een robotje: klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je is. Dit is een prototype.

## Downloaden

Elke link heeft altijd de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of zonder de store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie onder **Instellingen**, **Apps**, met **Deze computer** bij de versie voor jouw computer. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor jouw computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra je in de app bent ingelogd bij je Machine. Je ziet deze opties niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het installeert de app alleen voor jou, zonder administratorrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het installeren daarvan een paar seconden extra. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app in de Mac App Store. Dit kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

Het zipbestand bevat dezelfde app voor macOS 13 of nieuwer. Pak het uit, verplaats The Machine naar Applications en open het daar. macOS vraagt één keer of je een app van internet wilt openen: kies Open. De app is ondertekend en notarieel bekrachtigd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer dan `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Die downloadt de betreffende versie, controleert die aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage en het .deb-bestand zijn ondertekend. De AppImage werkt zichzelf bij als die in een map staat die van jou is, zoals ~/Applications. Het .deb-bestand en het Arch-pakket worden beheerd met apt en pacman. In het menu van de robot staat **Update beschikbaar…** als er een nieuwere versie is. In Instellingen vind je **Downloaden** voor het .deb-bestand of de PKGBUILD. Een AppImage die in een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update wanneer dat niets onderbreekt: als je de app afsluit, meteen nadat die is gestart of zodra geen van de vensters een halfuur open is geweest. De app installeert nooit een update terwijl een van de vensters open is.

Gebruik het pictogram van de app bij de klok of de Instellingen om de update meteen te installeren. Na een update zie je dat in de Instellingen.

## Een download controleren

Elk bestand heeft GitHub-buildprovenance. Daarin staat dat het is gebouwd op basis van de code van The Machine door de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Bij de Linux-AppImage en het .deb-bestand staat ook een handtekening (`.sig`) met dezelfde bestandsnaam. Die is gemaakt met de sleutel waarmee updates van de app worden gecontroleerd. In de [README van de desktopapp](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) lees je hoe je de handtekening controleert met minisign.

## Inloggen

De eerste keer opent het venster met het inlogscherm. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser, waarna je terugkeert naar de app. Voor een zelfgehoste Machine heb je het adres nodig. Je kunt de app gebruiken vanaf een computer op je Tailscale-netwerk. Op de computer waarop je Machine zelf draait (Linux of macOS) logt de app automatisch in, zonder Tailscale.

Een pagina van je Machine kan de app naar voren halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De browserpagina blijft ook werken.

De link **Openen in The Machine** in de tekst van een TickTick-kopie werkt op dezelfde manier.

Wil je het dashboard liever als Chrome- of Edge-app gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt wanneer het venster van de app op de voorgrond staat en komt terug zodra een ander venster op de voorgrond staat, of wanneer je het venster minimaliseert of sluit. Als je meer dan één monitor hebt, staat de robot op de monitor waarop het venster van de app staat, totdat je hem naar een andere plek sleept. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Je kunt hem aan- of uitzetten via **Instellingen** (Ctrl+komma, of Command-komma op een Mac) en **De robot tonen**.

In het vakje staat wanneer je Machine opnieuw wordt gestart of drie keer achter elkaar niet reageert. De melding verdwijnt zodra hij weer reageert.

## Een meeting opnemen

Op Linux kan de app een gesprek opnemen zonder dat er een bot aan deelneemt. Je microfoon en het geluid van je computer worden samen op één spoor opgenomen.

Als er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen. Zonder de robot krijg je een melding. De app neemt nooit op voordat je **Opnemen** kiest. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Met **Een meeting opnemen** in het menu van de robot kun je elk gesprek opnemen.

Tijdens de opname zie je een rode stip en de tijd op de robot. Klik erop om de opname te pauzeren of te stoppen. De opname stopt vanzelf wanneer het gesprek eindigt, of na 2 uur. Vertel de andere deelnemers dat je opneemt.

Je Machine ontvangt het geluid in fragmenten van 30 seconden, bewaart alleen de tekst en maakt er notities en to-do's van, net als bij een opname vanaf je [watch](wear-os.md). Zonder verbinding blijven de fragmenten op je computer staan. Alleen jij kunt ze lezen. Zodra er weer verbinding is, worden ze verstuurd. Een opname wordt altijd alleen verstuurd naar de Machine waarop je was ingelogd toen je die maakte.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen**, **Meldingen** op het dashboard. Bekijk [Meldingen](notifications.md).
