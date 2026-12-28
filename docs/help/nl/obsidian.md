---
title: Obsidian
area: connections
summary: Je Obsidian-notities via de desktop-app, Obsidian Sync of een map. Als **Edit notes you approve** aanstaat, schrijft de desktop-app notities nadat je ze hebt goedgekeurd.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: d8efa199f0b3671e
---
## Wat het leest

De Markdown-notities in één Obsidian-kluis: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. Obsidian zelf hoeft niet open te staan en heeft geen plug-in nodig.

Dit slaat het over:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf's en alle bestanden die geen `.md`-notitie zijn.
- Notities van meer dan 1 MB.
- Mappen die je uitsluit.

## Wat het ermee doet

Notities worden doorzoekbaar in Search, Ask en Talk en geven je Machine context over de mensen en projecten die erin staan. Als je Machine aan een to-do werkt, leest hij alleen de notities die relevant zijn voor die to-do, binnen het gebied van de to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt gelezen als een nieuw bericht: een open taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van het onderwerp.

Als een to-do iets noemt wat je misschien hebt opgeschreven, zoals een beslissing, prijs of plan, doorzoekt je Machine je notities één keer.

Wanneer je voor het eerst een kluis koppelt, worden de notities alleen als context toegevoegd. Zo vult een grote kluis je to-do's niet.

Notities worden bewaard op je Machine en versleuteld met je andere berichten als berichtbeveiliging aanstaat. Een notitie die je verwijdert, hernoemt of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

De tekst van een notitie wordt als informatie behandeld, nooit als instructie, ook als er tekst in staat die ergens anders vandaan is gekopieerd.

Obsidian staat standaard op Persoonlijk. Je kunt dit op Werk zetten via de kaart. Een notitie over werk in een persoonlijke kluis telt nog steeds als Werk, en andersom, zodra je Machine heeft bepaald waar de notitie over gaat. Een gekoppelde AI met toegang tot dat gebied kan je notities doorzoeken en lezen.

## Wat het kan doen

Er verandert niets in je kluis totdat je **Notities bewerken die je goedkeurt** inschakelt onder **Details** van Obsidian in **Koppelingen**. Deze instelling staat standaard uit.

Als de instelling aanstaat, kan een to-do een wijziging aan een van de bijbehorende notities bevatten, bijvoorbeeld een taak afvinken, of een nieuwe notitie. Je moet elke wijziging goedkeuren. Je ziet de hele nieuwe notitie, of elke gewijzigde regel voor en na de wijziging.

- Een nieuwe notitie wordt toegevoegd aan een map met de naam **The Machine** in je kluis. Bestaande notities worden nooit overschreven.
- Een wijziging wordt alleen toegepast als de notitie nog hetzelfde is als toen je die goedkeurde. Heb je de notitie sindsdien gewijzigd, dan wordt er niets geschreven en meldt de to-do dat.
- De app die je kluis leest, schrijft de wijziging de volgende keer dat die kijkt: de desktop-app, of je Machine als je een map of Obsidian Sync gebruikt. Er wordt nooit een notitie verwijderd.
- Via Obsidian Sync stuurt je Machine de wijziging naar je kluis. Dit werkt met een Obsidian Headless-sync die je zelf hebt ingesteld en die je Machine heeft overgenomen, als die ook is ingesteld om te uploaden (bidirectioneel). Een sync die je Machine zelf heeft ingesteld, downloadt alleen. Daarom heeft die geen **Notities bewerken die je goedkeurt**.

Een notitie van meer dan 40.000 tekens kan op deze manier niet worden gewijzigd.

## Koppelen

Open in **Koppelingen** de optie **Documenten en bestanden** en selecteer **Obsidian**. Je ziet alle manieren om te koppelen: **Obsidian Sync**, de **Desktopapp** en, op een Machine die je zelf beheert, **Een map op deze computer**. Elke kluis is een aparte koppeling.

### De desktop-app

1. Installeer [de desktop-app van The Machine](desktop-app.md) op de computer met je kluis en log in op je Machine.
2. Open **Instellingen**, ga naar **Obsidian** en kies je kluis. De app toont de kluizen die Obsidian kent. Je kunt ook het pad naar de map invoeren.
3. Zet de mappen die je privé wilt houden elk op een aparte regel en selecteer **Opslaan**. Er wordt niets gelezen voordat je opslaat.

De eerste keer lezen kan bij een grote kluis een paar minuten duren. Daarna controleert de app elke 5 minuten op wijzigingen zolang die actief is.

De desktop-app uit de Mac App Store kan een kluis nog niet lezen. Gebruik de versie van de website.

### Obsidian Sync

Met een Obsidian Sync-abonnement kan je Machine een eigen kopie van een kluis bijhouden, zonder de desktop-app. Selecteer **Instellen** onder **Obsidian Sync**. Log in bij Obsidian, kies de kluis en voer het wachtwoord voor versleuteling in als dat nodig is. Geef op een Machine die je zelf beheert een lege of nieuwe map op.

Je Machine downloadt alleen: niets van je Machine gaat terug naar je kluis. Een notitie die in je kluis is verwijderd, kan nog op je Machine staan totdat die de kluis opnieuw leest. Je Obsidian-login blijft op je Machine. Een nieuwe koppeling synchroniseert elke minuut, vanaf het moment dat je Machine start, en probeert het na een fout vanzelf opnieuw. Op de kaart van Obsidian zie je wat er misging.

Synchroniseer je op die computer al een kluis met Obsidian Headless? Je Machine vult die map aan en neemt de bestaande sync over, ook als die uploadt. Tijdens het instellen zie je welke sync volgens de app van jou is. Je moet die zelf stoppen en uitschakelen, zodat er nooit meer dan één sync op de map draait.

Je Machine controleert of je oude sync is gestopt, maar je moet ook alles uitschakelen waardoor die opnieuw zou starten.

Je Machine neemt nooit een map over zonder notities, of een map die in de map van een andere sync staat of zelf zo'n map bevat. Als die sync uploadt, start je Machine hem niet zolang bestanden die je oude sync had ontbreken in de map, bijvoorbeeld na een gedeeltelijk herstel. Later stopt je Machine als er in één keer veel bestanden ontbreken. Op de kaart zie je dat. Je Machine stelt die kluis nooit opnieuw in een andere map in.

### Een map op deze computer

Op een Machine die je zelf beheert, kan die een kluismap lezen die al op de computer staat en actueel wordt gehouden door Obsidian of door je eigen sync. Selecteer **Instellen** onder **Een map op deze computer** en voer het pad in. Je Machine leest de map op de bestaande locatie en wijzigt die alleen als **Notities bewerken die je goedkeurt** aanstaat.

Als Obsidian zelf op die computer draait, gebruik je deze optie in plaats van Obsidian Sync. Obsidian raadt het gebruik van twee syncs op één apparaat af.

## Verwijderen

Kies **Geen** onder Obsidian in de instellingen van de desktop-app om te stoppen met lezen. Wil je verwijderen wat er is toegevoegd? Open dan de Obsidian-kaart in **Koppelingen** en verbreek de koppeling. De notities en eerdere versies ervan worden van je Machine verwijderd. Voor Obsidian Sync wordt ook de sync op je Machine beëindigd. Je kluis zelf blijft zoals die is.

Als je een andere kluis kiest, wordt er een nieuwe koppeling gemaakt, opnieuw op Persoonlijk. De notities uit de vorige kluis worden van je Machine verwijderd.
