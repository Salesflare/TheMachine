---
title: Conoscenze per un’altra IA
area: settings
summary: Porta ciò che la tua Machine ha imparato a qualsiasi altra IA, in semplici file leggibili da tutte.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9d357fb0d01b20af
---
Tutto ciò che la tua Machine impara è tuo. Puoi condividerlo con un’altra IA, come ChatGPT o Claude, oppure conservarlo.

## Esportale

1. Vai in **Impostazioni** › **Generale** › **Esporta** e premi **Esporta** accanto a **Conoscenze per un’altra IA**.
2. **Testo dei messaggi** è disattivato per impostazione predefinita: vengono inclusi solo la provenienza e la data di ogni elemento. Attivalo per aggiungere il testo.
3. Attiva **Privato e Prudente** solo per includere i progetti solo tuoi, le chat private e le Fleet prudenti.
4. Se vuoi, imposta una **Passphrase** di almeno 10 caratteri per cifrare il file.
5. Premi **Scarica**. Puoi scaricare il file una sola volta.

Funziona allo stesso modo con una Machine ospitata e sul tuo computer.

## Cosa include

- Persone, organizzazioni e progetti: una pagina Markdown per ciascuno, con le relative connessioni.
- Fatti e preferenze: ciò che la tua Machine sa di te e degli altri.
- Fatti passati: ciò che non è più valido perché terminato o sostituito, e da cosa è stato sostituito. I fatti che hai rimosso non vengono inclusi.
- Regole, stile di scrittura e firme: ciò che seguono le tue bozze.
- Skill: le tue guide pratiche, attive e disattivate.
- Contesto: briefing del team, righe di riepilogo, promesse e attività aperte.
- Cosa è successo: attività completate, proposte della tua Machine, modifiche e decisioni, messaggi inviati e relativi esiti. Il testo dei messaggi viene incluso solo se lo attivi.
- Fonti: provenienza di ogni elemento, con ID e data.

I contatti e le attività sono disponibili anche in fogli di calcolo (CSV). Un README all’inizio spiega all’IA come leggere tutto. Carica il file zip sull’IA come file di conoscenza o progetto.

## Cosa non include

Le password, le chiavi e i dati di accesso non vengono mai inclusi. Anche i dati, le impostazioni e le foto dei colleghi restano esclusi. Per trasferire tutta la tua Machine, consulta [Passa a un altro computer](moving.md).

Per gli sviluppatori: [il formato del file](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
