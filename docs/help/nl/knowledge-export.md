---
title: Kennis voor een andere AI
area: settings
summary: Neem mee wat je Machine heeft geleerd naar een andere AI, als gewone bestanden die elke AI kan lezen.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Alles wat je Machine leert, is van jou. Geef die kennis aan een andere AI, zoals ChatGPT of Claude, of bewaar die zelf.

## Exporteren

1. Ga naar **Instellingen** › **Algemeen** › **Exporteren** en druk naast **Kennis voor een andere AI** op **Exporteren**.
2. **Tekst van berichten** staat standaard uit. Je ziet alleen waar elk gegeven vandaan komt en wanneer het is toegevoegd. Zet deze optie aan om ook de tekst toe te voegen.
3. Zet **Privé en Voorzichtig** alleen aan als je Alleen-jij-projecten, privéthreads en Voorzichtige Fleets wilt toevoegen.
4. Stel eventueel een **Wachtwoordzin** in (minstens 10 tekens) om het bestand te versleutelen.
5. Druk op **Downloaden**. Je kunt het bestand maar één keer downloaden.

Dit werkt hetzelfde op een gehoste Machine en op je eigen computer.

## Wat erin staat

- Mensen, organisaties en projecten: elk op een eigen Markdown-pagina, met hun onderlinge relaties.
- Feiten en voorkeuren: wat je Machine over jou en anderen weet.
- Eerdere feiten: informatie die niet meer klopt (omdat die is vervallen of vervangen), en waardoor die is vervangen. Verwijderde feiten blijven buiten het bestand.
- Regels, je schrijfstijl en handtekeningen: waar je concepten zich aan houden.
- Skills: je handleidingen, in- en uitgeschakeld.
- Context: teamoverzichten, samenvattingsregels, beloftes en open to-do's.
- Wat er is gebeurd: afgeronde to-do's, wat je Machine heeft voorgesteld, wat je hebt aangepast en besloten, wat er is verstuurd en wat daarvan terechtkwam. De tekst van berichten wordt alleen toegevoegd als je die optie aanzet.
- Bronnen: waar elk gegeven vandaan komt, met id en datum.

Contacten en to-do's worden ook als spreadsheets (CSV) meegeleverd. Bovenaan staat een README met uitleg over hoe de AI alles moet lezen. Upload het zipbestand naar de AI als kennisbestand of project.

## Wat er niet in staat

Wachtwoorden, sleutels en logins worden nooit opgenomen. Ook gegevens, instellingen en foto's van teamgenoten blijven buiten het bestand. Lees [Verplaatsen naar een andere computer](moving.md) als je je hele Machine wilt verplaatsen.

Voor ontwikkelaars: [de bestandsindeling](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
