---
title: OpenClaw niet meer gebruiken op je eigen computer
area: getting-started
summary: Laat je Machine die je met OpenClaw hebt geïnstalleerd zelfstandig werken met het model en de sleutels die je al hebt.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
Dit geldt voor een Machine op je eigen computer die met OpenClaw is geïnstalleerd. Hij kan al zijn werk zelf doen, zonder dat je iets opnieuw hoeft in te stellen. OpenClaw blijft van jou: de eigen AI, sleutels, tools, chats en bestanden blijven zoals ze zijn. Alleen de plugin van The Machine wordt daar uitgeschakeld.

## Als je OpenClaw gebruikt en wilt dat The Machine zonder OpenClaw werkt

1. Voer in een terminal `assistant openclaw unused` uit. Dit verandert nog niets: je ziet wat er meegaat, wat niet meegaat en wat minder goed werkt.
2. Als er om een login wordt gevraagd, voer je `assistant openclaw sign-ins` uit en open je de link. Voor een **ChatGPT-abonnement** moet je inloggen bij The Machine zelf en **Ook voor werk dat hij zelf doet** inschakelen. Een **Claude-abonnement** gebruik je op die computer via Claude Code.
3. Klopt de lijst? Voer dan `assistant openclaw unused --yes` uit. Je Machine stelt eerst voor elke sleutel en elk adres één korte vraag. Als je een vraag onbeantwoord laat, blijft hij OpenClaw gebruiken en legt hij uit waarom.

Een model dat alleen wordt gebruikt als het hoofdmodel uitvalt en waarvoor je hier niet bent ingelogd, blijft achter. Het staat op de lijst.

Vanaf dan kies je de AI in **Instellingen**, bij **Model**. Wat je in OpenClaw verandert, geldt niet meer voor The Machine.

Bewaar de OpenClaw-map, `~/.openclaw`. De notities en skills van je assistent, de regels voor zijn tools en je toolservers staan daar nog. Het OpenClaw-programma zelf werkt misschien niet meer. Als de map ontbreekt, geeft het dashboard aan wat er ontbreekt.

Om terug te gaan, start je OpenClaw en voer je daarna `assistant openclaw back` uit. Daarmee wordt de plugin van The Machine daar weer ingeschakeld. Als je Machine zo niet start, werkt hij zoals voorheen verder zonder OpenClaw. Anders gebruikt hij de instellingen van OpenClaw weer en verwijdert hij zijn eigen kopie van de sleutels, dus ook de sleutels die je sindsdien in The Machine hebt toegevoegd.
