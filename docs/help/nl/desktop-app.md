---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets over je berichten te vragen of te zien wat er voor jou klaarstaat. Het is een prototype.

## Downloaden

Elke link verwijst altijd naar de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of zonder de store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), de [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je vindt ze ook op je dashboard. Op een computer staan ze alle drie in **Instellingen**, **Apps**. Bij die van jou staat **Deze computer**. Op de Mac opent die de Mac App Store. De to-do **Haal meer uit The Machine** bevat **Download de desktopapp**. Daarmee download je de versie voor je computer, of open je de Linux-stappen hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. Deze opties worden niet weergegeven op een telefoon of in de desktopapp.

## Windows

Open het installatiebestand. De app wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waar WebView2 nog niet eerder is gebruikt, duurt het een paar seconden langer om dat klaar te zetten. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app in de Mac App Store. Dat kan op macOS 14 of nieuwer, met Apple silicon of Intel. De store houdt de app up-to-date.

De zip bevat dezelfde app voor macOS 13 of nieuwer. Pak het bestand uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt één keer of je een app van internet wilt openen. Kies **Openen**. De app is ondertekend en genotariseerd, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als je de melding krijgt dat FUSE ontbreekt, installeer dan `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK en gtk-layer-shell worden meegeleverd.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. De opdracht downloadt die versie, controleert die aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder eigen venster.

De AppImage en de .deb zijn ondertekend. De AppImage werkt zichzelf bij als hij in een map van jou staat, zoals ~/Applications. De .deb en het Arch-pakket beheer je met apt en pacman. In het menu van de robot staat **Update beschikbaar…** zodra er een nieuwere versie is. In Instellingen staat **Downloaden** voor de .deb of PKGBUILD. Een AppImage die naar een map is uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals die is.

## Updates

Op Windows, op een Mac buiten de store en als AppImage controleert de app om de paar uur of er een nieuwe versie is en downloadt die. De app installeert de update zodra dat geen onderbreking oplevert: wanneer je de app afsluit, direct nadat die is gestart, of zodra geen van de vensters een halfuur open is geweest. De app installeert nooit een update terwijl een van zijn vensters openstaat.

Installeer de update meteen via het pictogram van de app naast de klok of via Instellingen. Na een update staat dat in Instellingen.

## Een download controleren

Elk bestand heeft build provenance van GitHub. Daarmee kun je zien dat het met de eigen workflow is gebouwd op basis van de code van The Machine. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Bij de Linux AppImage en .deb staat ook een handtekening (`.sig`) met dezelfde bestandsnaam. Die is gemaakt met de sleutel waarmee de updates van de app worden gecontroleerd. In de [README van de desktopapp](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) lees je hoe je die met minisign controleert.

## Inloggen

De eerste keer opent de app met het inlogscherm. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser. Daarna keer je terug naar de app. Bij een zelfgehoste Machine heb je het adres van die Machine nodig, vanaf een computer op je Tailscale-netwerk. Op de computer waarop je Machine zelf draait (Linux of macOS) logt de app automatisch in, zonder Tailscale.

Een pagina van je Machine kan de app naar de voorgrond halen met een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app of een van je to-do's daarin.

Als **Openen in The Machine** of **Chat** bij een taak in Todoist, Microsoft To Do of Google Tasks in je browser wordt geopend, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Met **Openen** open je de to-do in de app. De pagina in de browser blijft ook werken.

De link **Openen in The Machine** in de tekst van een TickTick-kopie werkt op dezelfde manier.

Wil je je dashboard liever als Chrome- of Edge-app gebruiken? Lees dan [De app installeren](phone-app.md).

## De robot

De robot verdwijnt wanneer het venster van de app op de voorgrond staat. Hij komt terug wanneer een ander venster op de voorgrond staat, of wanneer je het venster minimaliseert of sluit. Heb je meer dan één monitor, dan staat hij op de monitor waarop het venster van de app staat. Je kunt hem naar een andere monitor slepen. Op Hyprland, Sway en KDE staat hij op de hoofdmonitor. Schakel hem in of uit via Instellingen (Ctrl+comma, of Command-comma op een Mac) en **De robot weergeven**.

In het venster van de robot staat wanneer je Machine opnieuw wordt opgestart of drie keer achter elkaar niet reageert. De melding verdwijnt zodra hij weer reageert.

## Een meeting opnemen

De app kan een gesprek opnemen zonder dat er een bot aan deelneemt. Je microfoon en het geluid dat je computer afspeelt, worden op één spoor opgenomen. Dat kan op Linux, en op Windows (64-bit) en Mac als je Machine deze functie heeft ingeschakeld.

Je kunt elk gesprek opnemen door met rechts op de robot te klikken (of het venster te openen en op de drie puntjes te klikken) en **Een meeting opnemen** te kiezen. In Windows staat **Een meeting opnemen** ook in het menu van het app-pictogram naast de klok. Op een Mac staat het in het menu van het app-pictogram in de menubalk.

Als er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen. Zonder de robot krijg je een melding. De app neemt pas op als je **Opnemen** kiest. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Een Zoom-meeting die iemand anders organiseert wel, omdat Zoom je alleen notities van je eigen meetings geeft.

Tijdens de opname staat er een rode stip en de tijd op de robot. Klik erop om de opname te pauzeren of te stoppen. De opname stopt vanzelf wanneer het gesprek eindigt of na 2 uur. Vertel de mensen in de meeting dat je opneemt.

Je Machine ontvangt het geluid in clips van 30 seconden, bewaart alleen de tekst en maakt notities en to-do's, net als bij een opname van je [watch](wear-os.md). Zonder verbinding blijven de clips op je computer staan. Alleen jij kunt ze lezen. Zodra er weer verbinding is, worden ze verstuurd. Een opname wordt altijd alleen naar de Machine verstuurd waarop je was ingelogd toen je de opname maakte.

De meldingen van de app volgen de kolom **Computer** in **Instellingen**, **Meldingen** op het dashboard. Lees meer over [Meldingen](notifications.md).
