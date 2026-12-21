---
title: Deelregels
area: fleet
summary: Per Fleet en per soort vraag bepaal je wat je Machine mag antwoorden: Vraag het me eerst, Altijd of Nooit, en of namen worden gedeeld.
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## Instellen

Bepaal wat je Machine met je Fleet deelt. Open **Delen** op het tabblad **Fleet**. Voor elke soort vraag geldt een regel:

- **Vraag het me eerst**: je ziet elke vraag en beslist.
- **Altijd**: je Machine antwoordt zelf.
- **Nooit**: je Machine weigert.
- **Namen**: bepaal of het antwoord namen mag noemen, zoals die van een gast, of namen weglaat.

Je Machine deelt nooit een volledige e-mail of waar je meetings over gaan. In je Familie zijn **Vragen** (zoals ‘Is er nieuws over het tapijt?’) ingesteld op Vraag het me eerst of Nooit. Voor één persoon tegelijk kun je **Altijd** instellen. Zie [Familie](family.md#always-for-one-person). Met **Anders voor iemand? Voeg een uitzondering toe** stel je een regel in voor één persoon.

Regels kun je alleen wijzigen in het dashboard, nooit via een bericht. Na een herstelbewerking die je hebt gekozen uit te voeren zonder een logboek dat je Machine kan vertrouwen, blijft een regel op **Vraag het me eerst** staan totdat je onder **Back-up** op **Houden** of **Terugzetten** klikt. Dit geldt ook in een Werk-Fleet.

## In een Werk-Fleet

In een Standaard-Werk-Fleet hebben regels voor wie iemand kent, de context van meetings en wie gedeelde e-mails afhandelt alleen de opties **Altijd** en **Nooit**. Met **Altijd** antwoordt je Machine alleen met informatie die de [Team-Graph](team-graph.md) al met je team deelt, en noemt hij alleen mensen die daarin worden gedeeld. Een regel die is ingesteld op **Vraag het me eerst** werkt als **Altijd**.

Zolang de Team-Graph niets deelt, blijven de regels voor wie iemand kent en de context van meetings ook op **Vraag het me eerst** staan. Dat geldt ook voor een Voorzichtige Fleet. Zie [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## De eerste keer dat iemand iets vraagt

Een vraag waarvoor je nodig bent, komt binnen als to-do, met de opties **Eén keer delen**, **Altijd delen**, **Weigeren** of **Nooit delen**.
