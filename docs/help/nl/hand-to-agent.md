---
title: Overdragen aan Claude Code of Codex
area: cards
summary: Stuur een to-do voor code naar Claude Code of Codex. Het resultaat verschijnt op de to-do.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 578238fcc780c161
---
## Een to-do overdragen

1. Open op de to-do **…**, kies **Overdragen…** en selecteer **Codex** of **Claude Code**. Alleen de tools die je hebt ingesteld, worden getoond.
2. Bekijk de samenvatting en wat de tool meekrijgt. Voeg eventueel een notitie toe en klik op **Overdragen**. Met **Volledige taak bekijken** zie je de hele opdracht.

Op de to-do zie je eerst **Bezig…** en daarna het resultaat, met **Wat het deed** en **Wijzigingen tonen**. Met **Wijzigingen vragen** geef je door wat er moet veranderen. Met **Overdragen…** onder **…** begin je opnieuw. Met **Verbergen** verberg je het resultaat. Een vastgelopen to-do die je overdraagt, toont **Bezig…** in plaats van **Vastgelopen** zolang de taak wordt uitgevoerd.

Een taak verstuurt nooit iets voor je. Als je zelf nog iets moet publiceren of deployen, voert **Doe het** op de to-do die stap uit. Een antwoord dat de tool schrijft, blijft een concept dat je zelf verstuurt.

## In de Codex-app

- **Openen in Codex** opent de thread van de taak in de Codex-app zodra de taak klaar is.
- Met **Wijzigingen vragen** ga je verder in hetzelfde Codex-gesprek. De to-do wordt bijgewerkt.
- Als de agent een concept herschrijft, kan hij ook een beschrijving bijwerken die niet meer klopt. Je leest en verstuurt het concept nog steeds zelf.
- Een taak stopt als er 30 minuten geen voortgang is, of na in totaal 6 uur. Opnieuw starten stopt de taak niet.

## Instellen

Ga in **Instellingen** naar **Model**, onder **Codex en Claude Code**:

- **Codex**: waar de taak wordt uitgevoerd. Op je Machine of je computer hoef je hier niets meer in te stellen. Met **Wijzigen** open je je installatiepagina.
- **Codex cloud**: de omgevings-ID uit Codex en eventueel een **Branch** om mee te beginnen.
- **Claude Code**: de link naar een Claude Code-sessie.

Claude stuurt het resultaat terug via de connector van The Machine. Voeg die eenmalig toe in claude.ai via Settings, Connectors, Add custom connector, met het adres dat onder de sessie staat.

## Waar Codex wordt uitgevoerd

Gebruik je een gehoste Machine? Kies dan op je installatiepagina onder **Meer toevoegen wanneer je wilt** voor **Codex**:

- **Op je Machine** (de standaardoptie): klik op **Codex koppelen** en voer de code in die Codex bij OpenAI toont. Codex gebruikt hetzelfde ChatGPT-abonnement als je model en taken worden op je Machine uitgevoerd. Je hebt geen terminal nodig. Als je met hetzelfde ChatGPT-account bent ingelogd, kan je Machine ook zien wanneer je gebruikslimiet wordt gereset en die reset benutten.
- **Andere manieren**, **Op mijn computer**: de taak wordt uitgevoerd op je eigen computer, waar je bent ingelogd bij Codex. De taak wordt versleuteld verstuurd en is alleen voor die computer bestemd. Installeer The Machine daar, koppel hem op je accountpagina, voer `codex login` uit en laat The Machine draaien. Het resultaat verschijnt op de to-do. Als de computer uitstaat, wachten taken.
- **Andere manieren**, **Codex cloud**: de taak wordt uitgevoerd in de cloud van OpenAI. Klik op **Codex koppelen**. Codex gebruikt hetzelfde ChatGPT-abonnement als je model. OpenAI vraagt je daarna om nog een code voor Codex. Voer vervolgens de Codex cloud-omgeving in bij Instellingen.

Je kunt ook inloggen via je dashboard: **Koppelingen**, **Code**, **Codex**, **Code ophalen**. Een zelfgehoste Machine voert diezelfde login zelf uit.

Op een gehoste Machine verschijnt **Codex en Claude Code** in Instellingen zodra GitHub of Codex is gekoppeld. Voor ontwikkelaars: de [handleiding voor agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
