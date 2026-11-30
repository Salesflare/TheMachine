---
title: Kennis voor een andere AI
area: settings
summary: Neem mee wat je Machine heeft geleerd naar een andere AI, als gewone bestanden die elke AI kan lezen.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Alles wat je Machine leert, is van jou. Geef het aan een andere AI, zoals ChatGPT of Claude, of bewaar het zelf.

## Exporteren

1. Ga naar **Instellingen** › **Algemeen** › **Exporteren** en druk naast **Kennis voor een andere AI** op **Exporteren**.
2. **Tekst van berichten** staat standaard uit. Je ziet alleen waar elk item vandaan komt en wanneer. Zet dit aan om ook de tekst toe te voegen.
3. Zet **Privé en Voorzichtig** alleen aan om projecten voor alleen jou, privéthreads en voorzichtige Fleet-instanties toe te voegen.
4. Stel eventueel een **Wachtwoordzin** in (minimaal 10 tekens) om het bestand te versleutelen.
5. Druk op **Downloaden**. Je kunt het bestand maar één keer downloaden.

Dit werkt hetzelfde op een gehoste Machine als op je eigen computer.

## Wat erin staat

- Mensen, organisaties en projecten: voor elk een Markdown-pagina met informatie over hoe ze met elkaar samenhangen.
- Feiten en voorkeuren: wat je Machine over jou en anderen weet.
- Eerdere feiten: wat niet meer geldt (beëindigd of vervangen), inclusief wat ervoor in de plaats kwam. Verwijderde feiten blijven buiten de export.
- Regels, je schrijfstijl en handtekeningen: waar je concepten zich aan houden.
- Skills: je handleidingen, in- en uitgeschakeld.
- Context: teamoverzichten, samenvattingsregels, beloftes en open to-do's.
- Wat er is gebeurd: afgehandelde to-do's, wat je Machine heeft voorgesteld, wat je hebt gewijzigd en besloten, wat er is verstuurd en wat daarvan het resultaat was. De tekst van berichten wordt alleen toegevoegd als je die optie aanzet.
- Bronnen: waar elk item vandaan komt, met id en datum, en wanneer een bericht is gewijzigd nadat het is gelezen. Van een bericht dat is verwijderd bij de bron blijven alleen het id en het verzendmoment bewaard. Uitgesloten berichten en verwijderde personen worden helemaal weggelaten.
- Hoe het is gemaakt: welk AI-model en welke versie van je Machine elk item hebben geschreven, en met welke instructies ze zijn begonnen.

Contacten en to-do's worden ook als spreadsheets (CSV) meegeleverd. Bovenaan staat een README met uitleg voor de AI over hoe alles te lezen. Upload het zipbestand naar de AI als kennisbestand of project.

## Wat er niet in staat

Wachtwoorden, sleutels en logins worden nooit meegenomen. Ook gegevens, instellingen en foto's van teamgenoten blijven buiten de export. Bekijk [Verplaatsen naar een andere computer](moving.md) als je je hele Machine wilt overzetten.

Voor ontwikkelaars: [de bestandsindeling](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
