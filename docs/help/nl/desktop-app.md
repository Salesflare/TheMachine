---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je klaarstaat. Het is een prototype.

## Downloaden

Elke link bevat altijd de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13, of als je de store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), de [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie bij **Instellingen** onder **Apps**. Bij die van jou staat **Deze computer**. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra de app is ingelogd op je Machine. Dit alles is niet te zien op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. De app wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het klaarzetten ervan een paar seconden langer. Daarna start de app meteen. De app werkt zichzelf bij. In de instellingen zie je wanneer een nieuwe versie klaarstaat.

## Mac

Download de app in de Mac App Store. Dat kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

De zip bevat dezelfde app voor macOS 13 of nieuwer. Pak de zip uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt eenmalig of je een app van internet wilt openen. Kies **Open**. De app is ondertekend en gelegaliseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell zijn inbegrepen.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Hiermee wordt die versie gedownload, gecontroleerd aan de hand van de checksum in het bestand en geïnstalleerd. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als die in een map van jou staat, zoals ~/Applications. In de instellingen zie je wanneer een nieuwe versie klaarstaat. De .deb en het Arch-pakket worden beheerd met apt en pacman. In de instellingen zie je wanneer er een nieuwere versie is, met Download voor de .deb of PKGBUILD. Een AppImage die naar een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Een download controleren

Elk bestand heeft buildprovenance van GitHub. Daarmee kun je zien dat het is gebouwd vanuit de code van The Machine, met de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent het venster met de login. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna keer je terug naar de app. Bij een zelfgehoste Machine vul je het eigen adres in, vanaf een computer op je Tailscale-netwerk.

Een pagina van je Machine kan de app naar voren halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app en bevat verder niets.

Wil je je dashboard liever als Chrome- of Edge-app gebruiken? Lees [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat. Hij verschijnt weer als een ander venster op de voorgrond staat, of als je het appvenster minimaliseert of sluit. Met meerdere monitors staat hij op de monitor waarop het appvenster staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Zet hem aan of uit via Instellingen (Ctrl+komma, of Command-komma op een Mac) en **Toon de robot**.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen** en **Meldingen** op je dashboard. Lees meer over [Meldingen](notifications.md).
