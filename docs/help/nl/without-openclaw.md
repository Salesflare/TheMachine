---
title: OpenClaw niet meer gebruiken op je eigen computer
area: getting-started
summary: Laat een Machine waarop je OpenClaw hebt geïnstalleerd zelfstandig werken, met het model en de sleutels die je al hebt.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Dit geldt voor een Machine op je eigen computer waarop OpenClaw is geïnstalleerd. Hij kan al zijn werk zelf doen en je hoeft niets opnieuw in te stellen. OpenClaw blijft van jou: de eigen AI, sleutels, tools, chats en bestanden blijven zoals ze zijn. Alleen de plugin van The Machine wordt daar uitgeschakeld. Er wordt een kleine plugin toegevoegd die voorkomt dat sleutels in opgeslagen chats terechtkomen, net als voorheen. Wil je dat niet? Voeg dan `--without-key-guard` toe bij stap 3.

## Als je OpenClaw gebruikt en wilt dat The Machine zonder OpenClaw werkt

1. Voer in een terminal `assistant openclaw unused` uit. Er verandert nog niets: je ziet wat wordt overgezet, wat niet en wat minder goed werkt.
2. Als je moet inloggen, voer dan `assistant openclaw sign-ins` uit en open de link. Voor een **ChatGPT-abonnement** moet je inloggen bij The Machine zelf, met **Ook voor werk dat hij zelf doet** ingeschakeld. Een **Claude-abonnement** koppel je op die computer via Claude Code.
3. Akkoord met de lijst? Voer `assistant openclaw unused --yes` uit. Je Machine stelt eerst voor elke sleutel en elk adres één korte vraag. Als er geen antwoord komt, blijft hij OpenClaw gebruiken en legt hij uit waarom.

Een model dat alleen wordt ingeschakeld als het hoofdmodel uitvalt en waarop je hier niet bent ingelogd, blijft achter. Het staat in de lijst.

Vanaf dan kies je de AI via **Instellingen**, **Model**. Wat je in OpenClaw aanpast, geldt niet meer voor The Machine.

Laat de OpenClaw-map staan, `~/.openclaw`. De notities en skills van je assistent, de regels voor tools en je toolservers blijven daar staan. Het OpenClaw-programma zelf kan stoppen. Als de map ontbreekt, laat het dashboard zien wat er mist.

Om terug te gaan, start je OpenClaw en voer je daarna `assistant openclaw back` uit. Daarmee schakel je de plugin van The Machine daar weer in. Als je Machine dan niet start, werkt hij zoals voorheen verder zonder OpenClaw. Anders gebruikt hij de instellingen van OpenClaw weer en verwijdert hij zijn eigen kopie van de sleutels, ook sleutels die je sindsdien in The Machine hebt toegevoegd.
