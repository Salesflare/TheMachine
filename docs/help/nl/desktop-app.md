---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je is. Dit is een prototype.

## Downloaden

Elke link verwijst altijd naar de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of als je de store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt de downloads ook op je dashboard. Op een computer toont **Instellingen**, **Apps** alle drie de versies. Bij de versie voor jouw computer staat **Deze computer**. Op de Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer of open je de Linux-instructies hieronder. De to-do verdwijnt zodra je in de app bent ingelogd bij je Machine. Je ziet deze opties niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om dat klaar te zetten. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app in de Mac App Store. Dit kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

Het zipbestand bevat dezelfde app voor macOS 13 of nieuwer. Pak het uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt eenmalig of je een app van internet wilt openen: kies Open. De app is ondertekend en gelegaliseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer dan `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Het downloadt die versie, controleert die aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als hij in een map van jou staat, zoals ~/Applications. De .deb en het Arch-pakket beheer je met apt en pacman. Instellingen laat weten wanneer er een nieuwere versie is, met Download voor de .deb of PKGBUILD. Een AppImage die je naar een map hebt uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en bij gebruik van een AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, meteen na het opstarten of zodra geen van de vensters een halfuur open is geweest. De app installeert nooit een update terwijl er een venster openstaat.

Wil je de update meteen installeren, gebruik dan het appicoon naast de klok of open Instellingen. Na een update zie je dat in Instellingen.

## Een download controleren

Elk bestand heeft GitHub-buildprovenance. Daarin staat dat het is gebouwd op basis van de code van The Machine, met de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent de app met het inlogscherm. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser en keer je daarna terug naar de app. Bij een zelfgehoste Machine gebruik je het eigen adres, vanaf een computer op je Tailscale-netwerk.

Een pagina van je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je hem daar. De webpagina blijft ook gewoon werken.

Wil je het dashboard liever als app in Chrome of Edge gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster op de voorgrond staat, of wanneer je het appvenster minimaliseert of sluit. Met meerdere monitoren staat hij op de monitor waarop het appvenster staat, totdat je hem ergens anders naartoe sleept (op Hyprland, Sway en KDE staat hij op de hoofdmonitor). Je zet hem aan of uit via Instellingen (Ctrl+komma, of Command-komma op een Mac), Robot tonen.

In het vakje zie je wanneer je Machine opnieuw wordt opgestart of drie keer achter elkaar niet reageert. De melding verdwijnt zodra hij weer reageert.

## Een meeting opnemen

Op Linux kan de app een gesprek opnemen zonder dat er een bot aan deelneemt. Je microfoon en het geluid van je computer worden samen op één spoor opgenomen.

Als er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen (als de robot uitstaat, krijg je een melding). De app neemt pas op nadat je op Opnemen hebt geklikt. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Met Een meeting opnemen in het menu van de robot kun je elk gesprek opnemen.

Tijdens de opname toont de robot een rode stip en de verstreken tijd. Klik erop om te pauzeren of te stoppen. De opname stopt vanzelf wanneer het gesprek eindigt of na 2 uur. Laat de andere deelnemers weten dat je opneemt.

Je Machine ontvangt het geluid in fragmenten van 30 seconden, bewaart alleen de tekst en maakt notities en to-do's, net als bij een opname met je [watch](wear-os.md). Zonder verbinding blijven de fragmenten op je computer staan. Alleen jij kunt ze lezen en ze worden later verstuurd. Een opname wordt altijd alleen verstuurd naar de Machine waarop je was ingelogd toen je de opname maakte.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen**, **Meldingen** op je dashboard. Bekijk [Meldingen](notifications.md).
