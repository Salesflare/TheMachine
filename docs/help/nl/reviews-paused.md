---
title: Geen nieuwe to-do's
area: troubleshooting
summary: Checks staan uit, wachten of zijn gestopt vanwege de gebruikslimiet van je model. Lees hoe je dat ziet en wat je kunt doen.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
To-do's komen van checks: je Machine bekijkt wat er in ongeveer 15 minuten is binnengekomen.

## Net aangemeld

Op een nieuwe gehoste Machine starten checks vanzelf zodra je AI en mail zijn gekoppeld. To-do's toont tijdens de eerste controle een voortgangsbalk, zonder aantal totdat het lezen begint. Zodra de timing bekend is, zie je ongeveer hoelang het duurt: "De eerste to-do's over ongeveer 2 min." Als er een stap ontbreekt, geeft **Wacht op jou** aan welke stap dat is, bijvoorbeeld **Mail koppelen**, met een link naar die stap.

Tijdens het lezen zie je in To-do's hoever de Machine is ("20 van de 132 berichten gelezen. De volgende 40 worden gelezen…"), een paar mensen en organisaties die hij is tegengekomen, en je eerste to-do zodra die klaar is. Het aantal geeft aan hoeveel berichten hij helemaal heeft gelezen; de balk blijft bewegen terwijl hij de volgende berichten leest. De namen komen uit je eigen mail en zijn alleen voor jou zichtbaar.

Als de eerste controle niets voor je oplevert, zie je wat er is gelezen en krijg je suggesties voor vervolgstappen, zoals een dienst koppelen waarvan je vaak mail krijgt of vragen wat er deze week is veranderd.

## Checks staan uit

Bovenaan To-do's staat "Checks staan uit, dus er komen nog geen to-do's binnen." Druk op een gehoste Machine op **Checks aanzetten**. Voer op je eigen computer `./install.sh --activate` uit.

## De limiet van je model

Om ruimte over te houden voor je eigen chats, pauzeren checks bij ongeveer 65% van de limiet van 5 uur van je AI-abonnement en bij 90% van de weeklimiet. Met een back-upmodel op een ander abonnement wachten checks niet. Bekijk [Model](model.md).

Terwijl checks wachten, staat bovenaan het dashboard tot wanneer, bijvoorbeeld "Checks wachten tot 07:15 om je ChatGPT-week te sparen." Met **Nu checken** start je toch een check. Je limieten vind je onder **Instellingen**, **Model**.

Er gaat niets verloren: zodra het kan, worden binnengekomen berichten gecontroleerd. Na lang wachten krijgen recente berichten van mensen voorrang, en bij elke check wordt ook een deel van de oudste berichten verwerkt.

Totdat alles is ingehaald, komen er nieuwe to-do's binnen zonder concept, zodat je abonnement eerst wordt gebruikt voor je berichten. De concepten volgen later, en dringende to-do's hoeven daar niet op te wachten. Druk op **Doe het** om er meteen een te maken.

## 's Nachts

Van 00:00 tot 06:30 staan checks stil en wachten nieuwe berichten. Om 06:30 worden ze samen gecontroleerd, vóór je ochtendoverzicht. Bij **Checks** staat "Gepauzeerd voor de nacht, haalt de achterstand in om 06:30". Gebruik de app, schrijf in de chat of tik op een to-do. Dan worden checks weer uitgevoerd totdat je een uur weg bent geweest. Met **Nu checken** controleer je meteen.

## Een run is mislukt

Bij **Koppelingen**, **Checks** zie je onder **Recente runs** elke run. Een mislukte run wordt vanzelf opnieuw geprobeerd. Als je AI niet meer reageert, bijvoorbeeld omdat je login is verlopen, log je opnieuw in bij **Instellingen**, **Model**. Checks starten dan meteen weer.

Bij een run die is gestopt vanwege de gebruikslimiet van je AI-abonnement staat **De gebruikslimiet van de AI is bereikt.** en wanneer de limiet wordt opgeheven. Dat is een pauze, geen fout: de berichten wachten en worden na de reset gecontroleerd. Er wordt niets naar [foutrapporten](error-reports.md) gestuurd.

## Opzijgezet

Als een check een bericht twee keer overslaat, wordt het opzijgezet. Bij **Koppelingen**, **Checks** zie je hoeveel berichten dat zijn. Onder **Opzijgezet** vind je ze.

Een bericht dat elke check laat mislukken terwijl je AI wel werkt, wordt op dezelfde manier opzijgezet, zodat de rest gecontroleerd kan worden.

Een bericht van iemand die je schrijft, iemand die je kent of een klant wordt ongeveer 3 dagen nadat het is binnengekomen nog een keer bekeken. Die controle maakt er een to-do van of sluit het bericht. Wat je hebt afgewezen of gesnoozed, blijft zo.
