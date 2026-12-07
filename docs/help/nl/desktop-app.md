---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, vragen te stellen over je berichten of te zien wat er voor je is. Het is een prototype.

## Downloaden

Via elke link download je altijd de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of als je de store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie onder **Instellingen**, **Apps**. Bij die voor deze computer staat **Deze computer**. Op een Mac opent de Mac App Store. In de to-do **Haal meer uit The Machine** vind je **Download de desktopapp**. Die downloadt de versie voor je computer of opent de Linux-stappen hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. Je ziet dit allebei niet op een telefoon of in de desktopapp.

## Windows

Open het installatiebestand. De app wordt alleen voor jou geïnstalleerd, zonder administratorrechten, en is ondertekend door Salesflare. Als WebView2 nog niet eerder op de computer is gebruikt, duurt het een paar seconden langer om dat klaar te zetten. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app via de Mac App Store. Dat kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

Het zipbestand bevat dezelfde app voor macOS 13 of nieuwer. Pak het uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt eenmalig of je een app van internet wilt openen: kies Open. De app is ondertekend en genotariseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer dan `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Het bestand downloadt die versie, controleert die aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als hij in een map van jou staat, zoals ~/Applications. Het .deb-pakket en het Arch-pakket beheer je met apt en pacman. In Instellingen zie je wanneer er een nieuwere versie is, met Download voor het .deb-pakket of de PKGBUILD. Een AppImage die je naar een map hebt uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, direct na het opstarten of zodra er al een halfuur geen venster open is geweest. De app installeert nooit een update terwijl er een venster openstaat.

Gebruik het pictogram van de app naast de klok of open de Instellingen om de update meteen te installeren. Na een update zie je dat in de Instellingen.

## Een download controleren

Elk bestand heeft build provenance van GitHub. Daarmee kun je zien dat het met de eigen workflow is gebouwd op basis van de code van The Machine. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent de app een venster waarin je kunt inloggen. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna keer je terug naar de app. Voor een zelfgehoste Machine heb je het adres van die Machine nodig, vanaf een computer op je Tailscale-netwerk.

Een pagina van je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als je in Todoist, Microsoft To Do of Google Tasks op een taak **Openen in The Machine** of **Chat** kiest, wordt die geopend in je browser. Op een computer waarop je de desktopapp gebruikt, vraagt de pagina **Deze to-do openen in de desktopapp?** Kies **Openen** om de taak daar te openen. De pagina in je browser blijft ook werken.

Wil je het dashboard liever als Chrome- of Edge-app gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt wanneer het venster van de app op de voorgrond staat en verschijnt weer als een ander venster dat doet, of wanneer je het venster minimaliseert of sluit. Gebruik je meerdere beeldschermen, dan staat de robot op het scherm waarop het venster van de app staat, totdat je hem ergens anders naartoe sleept (op Hyprland, Sway en KDE staat hij op het hoofdscherm). Schakel de robot in of uit via Instellingen (Ctrl+comma, of Command-comma op een Mac) en **Robot weergeven**.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen**, **Meldingen** op je dashboard. Bekijk [Meldingen](notifications.md).
