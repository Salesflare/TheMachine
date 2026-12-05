---
title: Overdragen aan Claude Code of Codex
area: cards
summary: Stuur een programmeer-to-do naar Claude Code of Codex. Het resultaat verschijnt op de to-do.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## Een to-do overdragen

1. Open op de to-do **…**, kies **Overdragen…** en selecteer **Codex** of **Claude Code**. Alleen tools die je hebt ingesteld, worden getoond.
2. Controleer de samenvatting en wat de tool krijgt, voeg eventueel een notitie toe en klik op **Overdragen**. Met **Volledige taak bekijken** zie je de volledige briefing.

Op de to-do zie je eerst **Bezig…** en daarna het resultaat, met **Wat het deed** en **Wijzigingen tonen**. Met **Wijzigingen vragen** geef je door wat er moet veranderen. Met **Overdragen…** onder **…** begin je opnieuw. Met **Verbergen** verberg je het resultaat. Als je een vastgelopen to-do overdraagt, zie je **Bezig…** in plaats van **Vastgelopen** zolang de taak wordt uitgevoerd.

Een taak verstuurt nooit iets namens jou. Als de taak bij een publicatie- of implementatiestap op jou wacht, voert **Doe het** op de to-do die stap uit. Een antwoord dat de taak schrijft, blijft een concept dat je zelf verstuurt.

## In de Codex-app

- **Openen in Codex** opent de thread van de taak in de Codex-app zodra de taak klaar is.
- **Wijzigingen vragen** gaat verder in hetzelfde Codex-gesprek en de to-do wordt daarop bijgewerkt.
- Een taak stopt na 30 minuten zonder voortgang, of na in totaal 6 uur. Opnieuw starten stopt de taak niet.

## Instellen

Ga in **Instellingen** naar **Model**, onder **Codex en Claude Code**:

- **Codex**: waar de taak wordt uitgevoerd. Op je Machine of je computer hoef je hier niets anders in te stellen. Met **Wijzigen** open je je installatiepagina.
- **Codex cloud**: de omgevings-ID uit Codex en eventueel een **Branch** om vanaf te werken.
- **Claude Code**: de link naar een Claude Code-sessie.

Claude stuurt het resultaat terug via de The Machine-connector. Voeg die eenmalig toe in claude.ai via Settings, Connectors, Add custom connector, met het adres dat onder de sessie wordt getoond.

## Waar Codex wordt uitgevoerd

Kies dit op een gehoste Machine op je installatiepagina, onder **Altijd meer toevoegen**, **Codex**:

- **Op je Machine** (de standaard): klik op **Codex koppelen** en voer de code in die Codex bij OpenAI toont. Het gebruikt hetzelfde ChatGPT-abonnement als je model en taken worden op je Machine uitgevoerd. Je hebt geen terminal nodig. Als je met hetzelfde ChatGPT-account bent ingelogd, kan je Machine ook zien wanneer je gebruikslimiet wordt gereset en die informatie gebruiken.
- **Andere manieren**, **Op mijn computer**: de taak wordt uitgevoerd op je eigen computer, waar Codex is ingelogd. De taak wordt versleuteld verstuurd en is alleen voor die computer bestemd. Installeer The Machine daar, koppel hem op je Account-pagina, voer `codex login` uit en laat The Machine draaien. Het resultaat verschijnt op de to-do. Als de computer uitstaat, wachten taken.
- **Andere manieren**, **Codex cloud**: de taak wordt uitgevoerd in de cloud van OpenAI. Klik op **Codex koppelen**. Het gebruikt hetzelfde ChatGPT-abonnement als je model. OpenAI vraagt je daarna om nog een code, voor Codex. Voer vervolgens de Codex cloud-omgeving in bij Instellingen.

Je kunt ook inloggen via je dashboard: **Koppelingen**, **Code**, **Codex**, **Code ophalen**. Een zelfgehoste Machine voert diezelfde login zelf uit.

Op een gehoste Machine verschijnt **Codex en Claude Code** in Instellingen zodra GitHub of Codex is gekoppeld. Voor ontwikkelaars: de [handleiding voor agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
