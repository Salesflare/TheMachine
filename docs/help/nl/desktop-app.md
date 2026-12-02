---
title: Desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, vragen te stellen over je berichten of te bekijken wat er voor je is. Het is een prototype.

## Downloaden

Elke link bevat altijd de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 13 of nieuwer: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie bij **Instellingen**, **Apps**. Op je eigen computer staat **Deze computer** erbij. In de to-do **Haal meer uit The Machine** staat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra de app is ingelogd op je Machine. Deze opties worden niet weergegeven op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om dat klaar te maken. Daarna start de app meteen. De app werkt zichzelf bij. In de instellingen zie je wanneer een nieuwe versie klaarstaat.

## Mac

Pak het zipbestand uit, verplaats The Machine naar Applications en open het daar. macOS vraagt één keer of je een app van het internet wilt openen. Kies **Open**. De app is ondertekend en genotariseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer dan `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell worden meegeleverd.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Hiermee wordt die versie gedownload, gecontroleerd aan de hand van de checksum in het bestand en geïnstalleerd. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als die in een map van jou staat, zoals ~/Applications. In de instellingen zie je wanneer een nieuwe versie klaarstaat. De .deb en het Arch-pakket worden beheerd met apt en pacman. In de instellingen zie je wanneer er een nieuwere versie is, met **Downloaden** voor de .deb of PKGBUILD. Een AppImage die in een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Een download controleren

Elk bestand heeft GitHub-buildherkomstgegevens. Die laten zien dat het bestand is gebouwd vanuit de code van The Machine door de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent het venster om in te loggen. Bij een gehoste Machine of een Machine op The Machine Network wordt je account geopend in je browser. Daarna keer je terug naar de app. Voor een zelfgehoste Machine heb je het adres nodig, vanaf een computer op je Tailscale-netwerk.

Een pagina op je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app en bevat verder niets.

Wil je het dashboard liever als Chrome- of Edge-app gebruiken? Bekijk dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt wanneer het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster op de voorgrond staat, of wanneer je het venster minimaliseert of sluit. Als je meer dan één monitor hebt, staat hij op de monitor waarop het venster van de app staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Je kunt hem in- of uitschakelen via **Instellingen** (Ctrl+komma, of Command-komma op een Mac) en **Robot weergeven**.

De meldingen van de app volgen de kolom **Computer** in **Instellingen**, **Meldingen** op het dashboard. Bekijk [Meldingen](notifications.md).
