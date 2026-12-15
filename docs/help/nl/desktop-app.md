---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, vragen te stellen over je berichten of te zien wat er voor je klaarstaat. Dit is een prototype.

## Downloaden

Elke link bevat altijd de nieuwste versie:

- Windows 10 of 11, 64-bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of zonder de store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bits: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), de [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt de downloads ook op je dashboard. Op een computer staan ze alle drie onder **Instellingen** en **Apps**. Op de computer die je gebruikt, staat **Deze computer** erbij. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-instructies hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. De downloadlinks verschijnen niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. De installatie is alleen voor jou en vereist geen beheerdersrechten. Het programma is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het installeren daarvan een paar seconden langer. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app uit de Mac App Store. Hiervoor heb je macOS 14 of nieuwer nodig, met Apple silicon of Intel. De store houdt de app up-to-date.

De zip bevat dezelfde app voor macOS 13 of nieuwer. Pak het bestand uit, verplaats The Machine naar Programma's en open de app daar. macOS vraagt één keer of je een app van het internet wilt openen. Kies **Openen**. De app is ondertekend en genotariseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. De opdracht downloadt die versie, controleert hem aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als die in een map van jou staat, zoals ~/Applications. De .deb- en Arch-pakketten blijven bij apt en pacman. In Instellingen staat wanneer er een nieuwere versie is, met **Downloaden** voor de .deb of PKGBUILD. Een AppImage die in een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage controleert de app om de paar uur of er een nieuwe versie is en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, direct na het opstarten of zodra geen van de vensters een halfuur open is geweest. De app installeert nooit een update terwijl er een venster openstaat.

Je kunt de update meteen installeren via het pictogram van de app naast de klok of via de instellingen. Na een update staat dat in Instellingen.

## Een download controleren

Elk bestand bevat GitHub-buildprovenance. Daarmee kun je zien dat het is gebouwd vanuit de code van The Machine, met de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent het venster met de optie om in te loggen. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna keert de app terug. Bij een zelfgehoste Machine heb je het eigen adres nodig, vanaf een computer in je Tailscale-netwerk. Op de computer waarop je Machine zelf draait (Linux of macOS), logt de app vanzelf in, zonder Tailscale.

Een pagina van je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De browserpagina blijft ook werken.

Wil je het dashboard liever als Chrome- of Edge-app gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster op de voorgrond staat of wanneer je het venster minimaliseert of sluit. Met meerdere monitors staat hij op de monitor waarop het venster van de app staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Je kunt hem aan- of uitzetten via Instellingen (Ctrl+komma, of Command-komma op een Mac) en **De robot weergeven**.

In het vakje staat het als je Machine opnieuw wordt opgestart of drie keer achter elkaar niet reageert. De melding verdwijnt zodra hij reageert.

## Een meeting opnemen

Op Linux kan de app een gesprek opnemen zonder dat er een bot aan deelneemt. De opname bevat je microfoon en het geluid dat je computer afspeelt, op één spoor.

Wanneer er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen. Zonder robot krijg je een melding. Er wordt pas opgenomen nadat je op **Opnemen** hebt geklikt. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Met **Een meeting opnemen** in het menu van de robot neem je elk gesprek op.

Tijdens de opname zie je een rode stip en de tijd op de robot. Klik erop om te pauzeren of te stoppen. De opname stopt vanzelf wanneer het gesprek eindigt of na 2 uur. Vertel de anderen in de meeting dat je opneemt.

Je Machine ontvangt het geluid in clips van 30 seconden, bewaart alleen de tekst en maakt notities en to-do's, net als bij een opname van je [horloge](wear-os.md). Zonder verbinding blijven de clips op je computer staan. Alleen jij kunt ze lezen en ze worden later verstuurd. Een opname gaat altijd alleen naar de Machine waarop je was ingelogd toen je die maakte.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen** en **Meldingen** op het dashboard. Bekijk [Meldingen](notifications.md).
