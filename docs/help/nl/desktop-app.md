---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je is. Het is een prototype.

## Downloaden

Elke link verwijst altijd naar de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of zonder de store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), de [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt de desktopapp ook op je dashboard. Op een computer vind je ze alle drie onder **Instellingen** en **Apps**. Bij de desktopapp die je al gebruikt, staat **Deze computer**. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer of open je de Linux-stappen hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. Deze opties verschijnen niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om WebView2 klaar te maken. Daarna start de app meteen. De app werkt zichzelf bij. In de instellingen zie je wanneer een nieuwe versie klaarstaat.

## Mac

Download de app uit de Mac App Store. Dat kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

De zip bevat dezelfde app voor macOS 13 of nieuwer. Pak het bestand uit, verplaats The Machine naar Apps en open de app daar. macOS vraagt eenmalig of je een app van het internet wilt openen. Kies **Openen**. De app is ondertekend en genotariseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell worden meegeleverd.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Het downloadt die versie, controleert of die overeenkomt met de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan, zonder eigen venster.

De AppImage werkt zichzelf bij als hij in een map van jou staat, zoals ~/Applications. In de instellingen zie je wanneer een nieuwe versie klaarstaat. De .deb en het Arch-pakket blijven bij apt en pacman. In de instellingen zie je wanneer er een nieuwere versie is, met **Downloaden** voor de .deb of PKGBUILD. Een AppImage die je naar een map hebt uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Een download controleren

Elk bestand heeft buildinformatie van GitHub. Die laat zien dat het is gebouwd vanuit de code van The Machine, met de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent het venster met de optie om in te loggen. Bij een gehoste Machine of een Machine op The Machine Network opent je account in je browser. Daarna keer je terug naar de app. Bij een zelf gehoste Machine voer je het adres ervan in. Dat kan vanaf een computer op je Tailscale-netwerk.

Een pagina op je Machine kan de app naar voren halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend op een computer waarop je de desktopapp gebruikt, vraagt de pagina **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De pagina in je browser blijft ook werken.

Wil je het dashboard liever als app in Chrome of Edge gebruiken? Zie [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster op de voorgrond staat, of wanneer je het appvenster minimaliseert of sluit. Gebruik je meer dan één monitor, dan staat de robot op de monitor waarop het appvenster staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Je zet de robot aan of uit via **Instellingen** (Ctrl+komma, of Command-komma op een Mac) en **De robot tonen**.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen** en **Meldingen** op het dashboard. Zie [Meldingen](notifications.md).
