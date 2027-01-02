---
title: De desktopapp
area: getting-started
summary: The Machine op Windows, Mac en Linux: je dashboard in een eigen venster en een robot in een hoek van je scherm.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
De desktopapp opent je dashboard in een eigen venster. In een hoek van je scherm staat een kleine robot. Klik erop om een to-do toe te voegen, iets te vragen over je berichten of te zien wat er voor je is. Het is een prototype.

## Downloaden

Elke link bevat altijd de nieuwste versie:

- Windows 10 of 11, 64-bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac met macOS 14 of nieuwer: de [Mac App Store](https://apps.apple.com/app/id6829875215). Voor macOS 13 of als je de App Store niet gebruikt: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-bit: de [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), het [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) voor Ubuntu en Debian, of de [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) voor Arch en Omarchy

Je dashboard bevat ook de downloadlinks. Op een computer vind je ze alle drie onder **Instellingen**, **Apps**. Bij de computer die je gebruikt staat **Deze computer**. Op een Mac opent de link de Mac App Store. In de to-do **Haal meer uit The Machine** staat **Download de desktopapp**. Die downloadt de versie voor je computer of opent de Linux-instructies hieronder. De to-do verdwijnt zodra je in de app bent ingelogd op je Machine. De links verschijnen niet op een telefoon of in de desktopapp.

## Windows

Open het installatieprogramma. Het wordt alleen voor jou geïnstalleerd, zonder beheerdersrechten, en is ondertekend door Salesflare. Op een computer waarop WebView2 nog niet eerder is gebruikt, duurt de installatie een paar seconden langer. Daarna start de app meteen. De app werkt zichzelf bij (zie Updates hieronder).

## Mac

Download de app in de Mac App Store. Deze is beschikbaar voor macOS 14 of nieuwer, met Apple silicon of Intel. De App Store houdt de app up-to-date.

Het zipbestand bevat dezelfde app voor macOS 13 of nieuwer. Pak het uit, verplaats The Machine naar Applications en open de app daar. macOS vraagt één keer of je een app van internet wilt openen. Kies Open. De app is ondertekend en gewaarmerkt, en werkt zichzelf bij.

## Linux

- Elke distributie: maak de AppImage uitvoerbaar met `chmod +x` en start hem. Als er staat dat FUSE ontbreekt, installeer je `fuse3`.
- Ubuntu 22.04, Debian 12 of nieuwer: `sudo apt install ./the-machine-desktop-amd64.deb`. Dit pakket bevat WebKitGTK en gtk-layer-shell.
- Arch en Omarchy: zet de PKGBUILD in een lege map en voer daar `makepkg -si` uit. Dit downloadt die versie, controleert hem aan de hand van de checksum in het bestand en installeert hem. Op Hyprland, zoals bij Omarchy, blijft de robot boven andere vensters staan zonder een eigen venster.

De AppImage en de .deb zijn ondertekend. De AppImage werkt zichzelf bij als hij in een map van jou staat, zoals ~/Applications. De .deb en het Arch-pakket worden bijgewerkt met apt en pacman. In het menu van de robot staat Update ready… als er een nieuwere versie is. In Instellingen vind je Download voor de .deb of PKGBUILD. Een AppImage die je naar een map hebt uitgepakt, werkt zichzelf niet bij. Gebruik de AppImage zoals hij is.

## Updates

Op Windows, op een Mac buiten de App Store en als AppImage zoekt de app om de paar uur naar een nieuwe versie en downloadt die. De app installeert de update zodra dat niets onderbreekt: wanneer je de app afsluit, direct na het opstarten of zodra geen van de vensters een halfuur open is geweest. De app installeert nooit een update terwijl een van zijn vensters open is of terwijl hij een meeting opneemt. In dat geval wacht de update tot de opname klaar is.

Wil je de update meteen installeren, gebruik dan het pictogram van de app bij de klok of open de Instellingen. Na een update staat dat in de Instellingen.

## Een download controleren

Elk bestand bevat GitHub-buildprovenance. Daarmee kun je zien dat het bestand is gebouwd vanuit de code van The Machine, met de eigen workflow van The Machine. Met de [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Bij de Linux-AppImage en de .deb staat ook een handtekening (`.sig`) naast het bestand. Die is gemaakt met de sleutel waarmee de updates van de app worden gecontroleerd. In de [README van de desktopapp](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) lees je hoe je de handtekening met minisign controleert.

## Inloggen

De eerste keer verschijnt in het venster een login. Bij een gehoste Machine of een Machine op The Machine Network opent je account in de browser en keert de app daarna terug. Voor een zelfgehoste Machine moet je het adres invoeren vanaf een computer in je Tailscale-netwerk. Op de computer waarop je Machine zelf draait (Linux of macOS) logt de app automatisch in, zonder Tailscale.

Een pagina van je Machine kan de app naar de voorgrond halen via een eigen link, `computer.themachine.desktop://open`. De link opent alleen de app, een van je to-do's of een login die je aan het instellen was.

Als je in Todoist, Microsoft To Do of Google Tasks op een taak op **Open in The Machine** of **Chat** klikt en die opent in je browser, vraagt de pagina op een computer waarop je de desktopapp gebruikt: **Deze to-do openen in de desktopapp?** Klik op **Open** om de to-do daar te openen. De pagina in de browser blijft ook werken.

De link **Open in The Machine** in de tekst van een TickTick-kopie werkt op dezelfde manier.

Wil je het dashboard in Chrome of Edge als app gebruiken? Zie [De app installeren](phone-app.md).

## De robot

De robot verdwijnt zolang het venster van de app op de voorgrond staat en verschijnt weer als een ander venster op de voorgrond staat, of als je het venster minimaliseert of sluit. Met meerdere beeldschermen staat de robot op het scherm waarop het venster van de app staat, totdat je hem ergens anders naartoe sleept. Op Hyprland, Sway en KDE staat hij op het hoofdscherm. Zet de robot aan of uit via Instellingen (Ctrl+komma, of Command-komma op een Mac) en Robot weergeven.

In het vak van de robot staat wanneer je Machine opnieuw opstart of drie pogingen achter elkaar niet reageert. De melding verdwijnt zodra hij weer reageert.

Als werk waar je om hebt gevraagd klaarstaat, kan de robot zijn hand opsteken in plaats van een melding te tonen. Dit wordt getest: zie [Meldingen](notifications.md#the-robot-raises-its-hand).

## Een screenshot maken voor een to-do

Kies **Screenshot naar The Machine** in het menu van de app: via het pictogram bij de klok in Windows of in de menubalk op een Mac. Op elk systeem staat deze optie ook in het menu van de robot. Klik daarvoor met de rechtermuisknop op de robot. Kies een gebied of venster. **Nieuwe to-do** opent met de afbeelding erin. Druk op Escape en er wordt geen screenshot gemaakt. Er wordt niets toegevoegd totdat je dat zelf doet.

Of druk in een willekeurig programma op Ctrl+Shift+9 (Command-Shift-9 op een Mac). In Instellingen kun je deze toetsen uitschakelen. Op Linux met Wayland staan ze standaard uit. Schakel ze in via Instellingen. Je desktopomgeving vraagt dan eerst om toestemming. Als een ander programma dezelfde toetsen gebruikt, blijven ze aan dat programma toegewezen.

Op een Mac vraagt macOS één keer of The Machine het scherm mag opnemen. Als je dat hebt geweigerd, geef je toestemming via Systeeminstellingen, Privacy en beveiliging, Scherm- en systeemgeluidsopname. Met de app uit de Mac App Store kies je een venster of scherm en vraagt macOS niets. Windows vraagt niets. Op Linux vraagt je desktopomgeving mogelijk eerst toestemming. Sommige desktopomgevingen kunnen geen screenshot maken. In dat geval staat de optie niet in het menu.

## Een meeting opnemen

De app kan een gesprek opnemen zonder dat er een bot aan deelneemt. De opname bevat je microfoon en het geluid van je computer, op één spoor. Dit werkt op Linux en op Windows (64-bit) en Mac als je Machine de functie heeft ingeschakeld.

Neem een gesprek op door met de rechtermuisknop op de robot te klikken (of het vak te openen en op de drie puntjes te klikken) en Een meeting opnemen te kiezen. In Windows staat Een meeting opnemen ook in het menu van het app-pictogram bij de klok. Op een Mac vind je de optie in het menu van het app-pictogram in de menubalk.

Als er een Zoom-, Meet- of Teams-meeting uit je agenda bezig is, vraagt de robot of je die wilt opnemen. Zonder robot krijg je een melding. De app neemt nooit op voordat je Opnemen kiest. Meetings waarvan de notities al van Zoom, Meet of Teams komen, worden niet aangeboden. Een Zoom-meeting die iemand anders organiseert wel, omdat Zoom je alleen notities van je eigen meetings geeft.

Tijdens de opname zie je een rode stip en de tijd bij de robot. Klik erop om de opname te pauzeren of stoppen. De opname stopt automatisch als het gesprek eindigt, of na 2 uur. Vertel de andere deelnemers dat je de meeting opneemt.

Je Machine ontvangt het geluid in fragmenten van 30 seconden, bewaart alleen de tekst en maakt notities en to-do's, net als bij een opname met je [horloge](wear-os.md). Zonder verbinding blijven de fragmenten op je computer staan. Alleen jij kunt ze lezen. Zodra er weer verbinding is, worden ze verstuurd. Een opname gaat altijd alleen naar de Machine waarop je was ingelogd toen je de opname maakte.

De meldingen van de app volgen de kolom **Computer** onder **Instellingen**, **Meldingen** in het dashboard. Zie [Meldingen](notifications.md).
