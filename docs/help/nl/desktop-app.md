---
title: De desktopapp
area: getting-started
summary: The Machine voor Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je klaarstaat. Dit is een prototype.

## Downloaden

Elke link leidt altijd naar de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of als je de store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie onder **Instellingen**, **Apps**. Op je eigen computer staat erbij **Deze computer**. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. Deze opties zie je niet op een telefoon of in de desktopapp.

## Windows

Open het installatiebestand. Het wordt alleen voor jou geïnstalleerd, zonder administratorrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om dat klaar te zetten. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app uit de Mac App Store. Je hebt macOS 14 of nieuwer nodig, met Apple silicon of Intel. De store houdt de app up-to-date.

Het zipbestand bevat dezelfde app voor macOS 13 of nieuwer. Pak het uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt één keer of je een app van het internet wilt openen. Kies **Openen**. De app is ondertekend en door Apple notarieel bekrachtigd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Het bestand downloadt die versie, controleert die aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder eigen venster.

De AppImage werkt zichzelf bij als die in een map van jou staat, zoals ~/Applications. De .deb en het Arch-pakket beheer je met apt en pacman. In Instellingen zie je wanneer er een nieuwere versie is, met **Downloaden** voor de .deb of PKGBUILD. Een AppImage die je naar een map hebt uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, meteen nadat die is gestart of zodra er een halfuur geen vensters open zijn geweest. De update wordt nooit geïnstalleerd terwijl er een venster openstaat.

Wil je de update meteen installeren? Gebruik dan het pictogram van de app bij de klok of open de Instellingen van de app. Na een update staat dat in de Instellingen.

## Een download controleren

Elk bestand heeft GitHub-buildprovenance. Daarmee kun je zien dat het is gebouwd vanuit de code van The Machine, via de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent het venster met de loginpagina. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna ga je terug naar de app. Een zelfgehoste Machine heeft een eigen adres nodig, vanaf een computer op je Tailscale-netwerk. Op de computer waarop je Machine zelf draait (Linux of macOS) logt de app automatisch in, zonder Tailscale.

Een pagina van je Machine kan de app naar voren halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De pagina in de browser blijft ook werken.

De link **Openen in The Machine** in de tekst van een TickTick-kopie werkt op dezelfde manier.

Wil je het dashboard liever als Chrome- of Edge-app gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt wanneer het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster vooraan staat, of wanneer je het venster minimaliseert of sluit. Als je meerdere beeldschermen hebt, staat de robot op het scherm waarop het appvenster staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op het hoofdscherm. Je kunt hem aan- of uitzetten via Instellingen (Ctrl+comma, of Command-comma op een Mac) en **Robot weergeven**.

In het kader van de robot zie je wanneer je Machine opnieuw opstart of drie keer achter elkaar niet reageert. De melding verdwijnt zodra hij weer reageert.

## Een meeting opnemen

Op Linux kan de app een gesprek opnemen zonder dat er een bot aan deelneemt. Je microfoon en het geluid van je computer worden op één spoor opgenomen.

Als er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen. Zonder robot krijg je een melding. Er wordt pas opgenomen als je **Opnemen** kiest. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Met **Een meeting opnemen** in het menu van de robot kun je elk gesprek opnemen.

Tijdens de opname zie je een rode stip en de tijd op de robot. Klik erop om de opname te pauzeren of te stoppen. De opname stopt automatisch wanneer het gesprek eindigt of na 2 uur. Laat de anderen in de meeting weten dat je opneemt.

Je Machine ontvangt het geluid in clips van 30 seconden, bewaart alleen de tekst en maakt de notities en to-do's, net als bij een opname vanaf je [horloge](wear-os.md). Zonder verbinding blijven de clips op je computer staan. Alleen jij kunt ze lezen. Zodra er weer verbinding is, worden ze verstuurd. Een opname gaat altijd alleen naar de Machine waarop je was ingelogd toen je die maakte.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen**, **Meldingen** op het dashboard. Bekijk [Meldingen](notifications.md).
