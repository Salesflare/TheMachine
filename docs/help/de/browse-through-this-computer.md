---
title: Über deine Desktop-App surfen
area: troubleshooting
summary: Lass den Browser deiner gehosteten Machine über den Computer ins Internet gehen, auf dem die Desktop-App läuft. So sehen Websites deine eigene Internetverbindung.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Manche Websites wie LinkedIn lehnen Anmeldungen über einen Browser in der Cloud ab. Wenn du in der [Desktop-App](desktop-app.md) angemeldet bist, kann der Browser deiner gehosteten Machine stattdessen über diesen Computer ins Internet gehen. Websites sehen dann deine Internetverbindung zu Hause oder im Büro, nicht die eines Rechenzentrums.

## Aktivieren

Diese Funktion kommt noch für gehostete Machines und ist dort noch nicht verfügbar. Sobald deine Machine sie unterstützt, ist sie standardmäßig aktiviert. In den Einstellungen der Desktop-App heißt der Schalter **Meine Machine über diesen Computer surfen lassen**. Deaktiviere ihn, und der Browser deiner Machine geht sofort wieder direkt ins Internet.

Während der Browser deiner Machine darüber surft, steht im Roboterkästchen und beim App-Symbol in der Menüleiste oder Taskleiste: **Deine Machine surft über diesen Computer**.

## Was darüber läuft

Nur der Browser deiner Machine greift darüber auf Websites zu: über die Ports 80 und 443 unter öffentlichen Internetadressen. Die App verbindet sich niemals direkt mit diesem Computer, deinem Heim- oder Büronetzwerk oder anderen privaten Adressen und öffnet keinen Port auf deinem Computer. Sie ist auf 4 MB/s im Download, 1 MB/s im Upload und 2 GB pro Tag begrenzt.

## Wenn der Computer ausgeschaltet ist

Der Browser deiner Machine greift direkt von deiner Machine aus auf das Internet zu. Sobald die App wieder läuft, läuft die Verbindung wieder über den Computer.
