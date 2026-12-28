---
title: Stop OpenClaw op je eigen computer te gebruiken
area: getting-started
summary: Laat een Machine die je met OpenClaw hebt geïnstalleerd zelfstandig werken, met het model en de sleutels die je al hebt.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Voor een Machine op je eigen computer die met OpenClaw is geïnstalleerd. Hij kan al het werk zelf doen en je hoeft niets opnieuw in te stellen. OpenClaw blijft van jou: de eigen AI, sleutels, tools, chats en bestanden blijven zoals ze zijn. Alleen de plugin van The Machine wordt daar uitgeschakeld en er wordt een kleine plugin geïnstalleerd die sleutels uit opgeslagen chats houdt, net als voorheen. Wil je dat niet? Voeg dan `--without-key-guard` toe in stap 3.

## Als je OpenClaw gebruikt en wilt dat The Machine zonder OpenClaw werkt

1. Voer in een terminal `assistant openclaw unused` uit. Er verandert nog niets: je ziet wat er wel en niet meegaat en wat minder goed werkt.
2. Als je wordt gevraagd om in te loggen, voer dan `assistant openclaw sign-ins` uit en open de link. Voor een **ChatGPT-abonnement** moet je voor The Machine zelf inloggen en **Ook voor werk dat hij zelf doet** inschakelen. Een **Claude-abonnement** wordt op die computer geactiveerd via Claude Code.
3. Akkoord met de lijst? Voer dan `assistant openclaw unused --yes` uit. Je Machine stelt eerst voor elke sleutel en elk adres één korte vraag. Krijgt hij geen antwoord, dan blijft hij OpenClaw gebruiken en legt hij uit waarom.

Een model dat alleen inspringt als het hoofdmodel uitvalt en hier niet is ingelogd, blijft op de achtergrond. In de lijst staat welk model dat is.

Vanaf dat moment kies je de AI via **Instellingen**, **Model**. Wat je in OpenClaw wijzigt, geldt niet meer voor The Machine.

Bewaar de OpenClaw-map, `~/.openclaw`. De notities en skills van je assistent, de regels voor zijn tools en je toolservers blijven daar staan. Het OpenClaw-programma zelf werkt mogelijk niet meer. Als de map ontbreekt, geeft het dashboard aan wat er mist.

## The Machine gebruiken vanuit OpenClaw

In je chats met OpenClaw zijn de plugintools van The Machine niet meer beschikbaar. Wil je The Machine daar weer gebruiken, koppel hem dan als AI: zie ‘Vanuit OpenClaw’ in [AI-koppelingen](ai-connections.md).

- Werkt weer: je to-do's, wat The Machine heeft geleerd, iets onthouden, routines en een concept aanpassen.
- Alleen op het dashboard: iets vergeten, een webpagina in de gaten houden en een bug melden.

## Teruggaan

Wil je terug, start dan OpenClaw en voer `assistant openclaw back` uit. Daarmee wordt de plugin van The Machine daar weer ingeschakeld. Start je Machine op die manier niet, dan werkt hij zoals voorheen zonder OpenClaw. Anders gebruikt hij weer de instellingen van OpenClaw en verwijdert hij zijn eigen kopie van de sleutels, dus ook sleutels die je sindsdien in The Machine hebt toegevoegd.
