---
title: Geen nieuwe to-do's
area: troubleshooting
summary: Checks staan uit, wachten of zijn gestopt vanwege de gebruikslimiet van je model. Zo zie je wat er aan de hand is en wat je kunt doen.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
To-do's komen van checks: je Machine bekijkt wat er in ongeveer 15 minuten is binnengekomen.

## Net aangemeld

Op een nieuwe gehoste Machine starten checks vanzelf zodra je AI en mail zijn gekoppeld. To-do's toont een voortgangsbalk voor de eerste controle, zonder aantal totdat het lezen begint. Zodra bekend is hoe lang het duurt, zie je ongeveer hoelang: „De eerste to-do's over ongeveer 2 min.” Als er een stap ontbreekt, geeft **Wacht op jou** aan welke stap dat is, bijvoorbeeld **Mail koppelen**, met een link naar die stap.

Terwijl je Machine leest, zie je in To-do's hoever hij is („20 van de 132 berichten gelezen. De volgende 40 worden gelezen…”), een paar mensen en organisaties die hij is tegengekomen, en de eerste to-do zodra die klaar is. Het aantal telt de berichten die hij helemaal heeft gelezen. De balk loopt door terwijl hij de volgende berichten leest. De namen komen uit je eigen mail en zijn alleen voor jou zichtbaar.

Als de eerste controle niets voor je oplevert, zie je wat er is gelezen en krijg je vervolgstappen, zoals een dienst koppelen die je vaak mailt of vragen wat er deze week is veranderd. Dit blijft staan tot je eerste to-do verschijnt, maximaal een week, met het aantal berichten dat tot dan toe is gelezen.

Als er in de afgelopen week minder dan drie to-do's zijn bijgekomen, gaat de eerste controle meteen verder met je mail van de afgelopen maand. Dat gebeurt één keer. Er worden maximaal 40 van die e-mails gelezen: vragen die je nooit hebt beantwoord en rekeningen en reserveringen met een datum die nog moet komen. To-do's laat tijdens de controle weten dat dit gebeurt. Een to-do daaruit vermeldt hoe lang geleden de e-mail is geschreven. Als je [Geschiedenis](history.md) voor een mailbox hebt uitgeschakeld, wordt die mailbox overgeslagen.

## Checks staan uit

Bovenaan To-do's staat: „Checks staan uit, dus er komen nog geen to-do's binnen.” Op een gehoste Machine kies je **Checks aanzetten**. Op je eigen computer voer je `./install.sh --activate` uit.

## De limiet van je model

Om ruimte over te houden voor je eigen chats, pauzeren checks zodra je ongeveer 65% van de limiet van 5 uur en 90% van de weeklimiet van je AI-abonnement hebt gebruikt. Heb je een back-upmodel op een ander abonnement, dan hoeven checks niet te wachten. Bekijk [Model](model.md).

Terwijl checks wachten, staat bovenaan het dashboard tot wanneer, bijvoorbeeld: „Checks wachten tot 07:15 om je ChatGPT-week te sparen.” Met **Nu checken** start je toch een check. Onder **Instellingen**, **Model** zie je je limieten.

Er gaat niets verloren: zodra het kan, worden binnengekomen berichten gecontroleerd. Na lang wachten krijgen recente berichten van mensen voorrang en verwerkt elke check ook een deel van de oudste berichten.

Tot alles is ingehaald, komen nieuwe to-do's binnen zonder concept, zodat je AI-abonnement eerst ruimte heeft voor je berichten. De concepten volgen later en urgente to-do's hoeven daar niet op te wachten. Kies **Doe het** om er nu een te maken.

## 's Nachts

Van 00:00 tot 06:30 pauzeren checks en wachten nieuwe berichten. Om 06:30 worden ze samen gecontroleerd, vóór je ochtendoverzicht. Onder **Checks** staat: „'s Nachts gepauzeerd, haalt de achterstand om 06:30 in.” Gebruik de app, schrijf in de chat of tik op een to-do. Daarna draaien checks weer door totdat je een uur inactief bent. Met **Nu checken** controleer je meteen.

## Een run is mislukt

Onder **Koppelingen**, **Checks** toont **Recente runs** elke run. Een mislukte run wordt vanzelf opnieuw geprobeerd. Stopt je AI met antwoorden, bijvoorbeeld omdat je login is verlopen, log dan opnieuw in via **Instellingen**, **Model**. Checks starten meteen weer.

Bij een run die is gestopt vanwege de gebruikslimiet van je AI-abonnement staat **De gebruikslimiet van je AI is bereikt.** en wanneer de limiet wordt opgeheven. Dit is een pauze, geen fout: de berichten wachten en worden na de reset gecontroleerd. Er wordt niets toegevoegd aan [foutrapporten](error-reports.md).

## Opzijgezet

Als een check een bericht twee keer uitstelt, wordt het opzijgezet. Onder **Koppelingen**, **Checks** zie je hoeveel berichten er zijn. **Opzijgezet** toont ze.

Een bericht waardoor elke check mislukt terwijl je AI wel werkt, wordt op dezelfde manier opzijgezet, zodat de rest kan worden gecontroleerd.

Een bericht van iemand die je een bericht stuurt, iemand die je kent of een klant wordt ongeveer 3 dagen na binnenkomst nog één keer gecontroleerd. Die controle maakt er een to-do van of sluit het bericht af. Wat je hebt afgewezen of gesnoozed, blijft zo.
