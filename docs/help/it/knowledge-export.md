---
title: Conoscenze per un’altra IA
area: settings
summary: Porta ciò che la tua Machine ha imparato a qualsiasi altra IA, sotto forma di semplici file leggibili da qualsiasi IA.
covers: knowledge-export
code: machine/export/knowledge.py, machine/app/knowledge_export.py, cli.py
order: 6
translated: 9c09055d277692e6
---
Tutto ciò che la tua Machine impara è tuo. Puoi condividerlo con un’altra IA, come ChatGPT o Claude, oppure conservarlo.

## Esporta

1. In **Impostazioni** › **Generale** › **Esporta**, premi **Esporta** accanto a **Conoscenze per un’altra IA**.
2. **Testo dei messaggi** è disattivato per impostazione predefinita: vengono incluse solo la provenienza di ogni elemento e la data. Attivalo per aggiungere il testo.
3. Attiva **Privato e Prudente** solo per includere i progetti Solo tu, le conversazioni private e le Fleet prudenti.
4. Se vuoi, imposta una **Passphrase** (di almeno 10 caratteri) per crittografare il file.
5. Premi **Scarica**. Il file si può scaricare una sola volta.

La procedura è la stessa sia per una Machine ospitata sia per quella sul tuo computer.

## Cosa include

- Persone, organizzazioni e progetti: una pagina Markdown per ciascuno, con le relative relazioni.
- Fatti e preferenze: ciò che la tua Machine sa di te e di loro.
- Fatti passati: informazioni non più valide, perché concluse o sostituite, con l’indicazione di cosa le ha sostituite. I fatti che hai rimosso non vengono inclusi.
- Regole, il tuo stile di scrittura e firme: ciò che le tue bozze seguono.
- Skill: le tue guide, attive e non.
- Contesto: brief del team, righe di riepilogo, promesse e attività aperte.
- Cosa è successo: attività completate, proposte della tua Machine, modifiche e decisioni che hai preso, messaggi inviati e relativi esiti. Il testo dei messaggi viene incluso solo se lo attivi.
- Fonti: la provenienza di ogni elemento, con ID e data, e quando un messaggio è cambiato dopo essere stato letto. Se un messaggio viene eliminato dalla fonte, restano solo il suo ID e la data di eliminazione. I messaggi che hai escluso e le persone che hai eliminato non vengono inclusi.
- Come è stato creato: il modello di IA e la versione della tua Machine che hanno scritto ogni elemento, oltre alle istruzioni da cui sono partiti.

I contatti e le attività sono disponibili anche come fogli di calcolo (CSV). In cima trovi un README che spiega all’IA come leggere i contenuti. Carica il file zip nell’IA come file di conoscenze o progetto.

## Cosa non include

Le password, le chiavi e i dati di accesso non vengono mai inclusi. Non vengono inclusi nemmeno i dati, le impostazioni e le foto dei tuoi compagni di team. Per spostare tutta la tua Machine, consulta [Trasferire su un altro computer](moving.md).

Per gli sviluppatori: [il formato dei file](https://github.com/Salesflare/TheMachine/blob/main/docs/knowledge-export.md).
