---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster, met een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor je klaarstaat. De app is een prototype.

## Downloaden

Elke link bevat altijd de nieuwste versie:

- Windows 10 of 11, 64-bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of als je de store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bits: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), de [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer vind je alle drie onder **Instellingen** en **Apps**. Bij de computer die je gebruikt staat **Deze computer**. Op een Mac opent de link de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra de app is ingelogd op je Machine. Je ziet deze opties niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om dit klaar te zetten. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app uit de Mac App Store. Hiervoor heb je macOS 14 of nieuwer nodig, met Apple silicon of Intel. De store houdt de app up-to-date.

De zip bevat dezelfde app voor macOS 13 of nieuwer. Pak het bestand uit, verplaats The Machine naar Programma's en open de app daar. macOS vraagt één keer of je een app van het internet wilt openen: kies Open. De app is ondertekend en door Apple geautoriseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als er staat dat FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell worden meegeleverd.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Hiermee wordt die versie gedownload, gecontroleerd aan de hand van de checksum in het bestand en geïnstalleerd. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage werkt zichzelf bij als deze in een map van jou staat, zoals ~/Applications. De .deb en het Arch-pakket blijven bij apt en pacman: Instellingen laat zien wanneer er een nieuwere versie is, met Download voor de .deb of PKGBUILD. Een AppImage die naar een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, meteen nadat deze is gestart, of zodra er al een halfuur geen venster open is geweest. De app installeert nooit een update terwijl er een venster openstaat.

Gebruik het pictogram van de app bij de klok of de instellingen om de update meteen te installeren. Na een update staat dat in de instellingen.

## Een download controleren

Elk bestand bevat de buildprovenance van GitHub. Die laat zien dat het bestand is gebouwd vanuit de code van The Machine, met de eigen workflow. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Inloggen

De eerste keer opent de app het inlogscherm. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna keer je terug naar de app. Bij een zelfgehoste Machine heb je het eigen adres nodig, vanaf een computer op je Tailscale-netwerk.

Een pagina op je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De browserpagina blijft ook werken.

Wil je je dashboard liever als app in Chrome of Edge gebruiken? Zie [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat. Hij komt terug zodra een ander venster op de voorgrond staat, of wanneer je het venster minimaliseert of sluit. Als je meerdere beeldschermen hebt, staat de robot op het scherm met het venster van de app, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op het hoofdscherm. Je zet hem aan of uit via Instellingen (Ctrl+komma, of Command-komma op een Mac) en De robot weergeven.

In het vakje staat wanneer je Machine opnieuw opstart of drie keer achter elkaar niet antwoordt. De melding verdwijnt zodra hij antwoordt.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen** en **Meldingen** op het dashboard. Zie [Meldingen](notifications.md).
