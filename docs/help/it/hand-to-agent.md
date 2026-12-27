---
title: Passare a Claude Code o Codex
area: cards
summary: Invia un’attività di programmazione a Claude Code o Codex. Il risultato torna nell’attività.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Passa un’attività

1. Nell’attività, apri **…**, poi **Passa…** e scegli **Codex** o **Claude Code**. Vengono mostrati solo gli strumenti che hai configurato.
2. Controlla il riepilogo e cosa riceverà, aggiungi una nota se vuoi e premi **Passa**. **Vedi il lavoro completo** mostra tutte le istruzioni.

L’attività mostra che è in corso, poi il risultato con **Cosa ha fatto** e **Mostra modifiche**. **Chiedi modifiche** indica cosa cambiare. **Passa…** in **…** ricomincia da capo. **Nascondi** mette da parte il risultato. Se passi un’attività bloccata, durante il lavoro viene mostrato **In corso…** invece di **Bloccata**.

Un lavoro non invia mai nulla al posto tuo. Quando ti lascia un passaggio di pubblicazione o distribuzione, **Fallo** nell’attività esegue quel passaggio. Una risposta che ha scritto resta una bozza, da inviare personalmente.

## Nell’app Codex

- **Apri in Codex** apre la conversazione del lavoro nell’app Codex, una volta terminato.
- **Chiedi modifiche** continua nella stessa conversazione di Codex e l’attività la segue.
- Se l’assistente riscrive una bozza, può anche aggiornare una descrizione che non è più coerente. La bozza resta da leggere e inviare personalmente.
- Un lavoro si interrompe dopo 30 minuti senza progressi, o dopo 6 ore in totale. Un riavvio non lo interrompe.

## Configurazione

In **Impostazioni**, **Modello**, sotto **Codex e Claude Code**:

- **Codex**: dove viene eseguito. Sulla tua Machine o sul tuo computer non serve fare altro qui; **Cambia** apre la pagina di configurazione.
- **Codex cloud**: l’ID del suo ambiente, disponibile in Codex, e facoltativamente un **Branch** da cui partire.
- **Claude Code**: il link a una sessione di Claude Code.

Claude invia il risultato tramite il connettore The Machine. Aggiungilo una volta su claude.ai, in Settings, Connectors, Add custom connector, usando l’indirizzo mostrato sotto la sessione.

## Dove viene eseguito Codex

Su una Machine ospitata, scegli l’opzione nella pagina di configurazione, sotto **Aggiungi altre opzioni in qualsiasi momento**, **Codex**:

- **Sulla tua Machine** (predefinito): premi **Collega Codex** e inserisci il codice mostrato da OpenAI. Usa lo stesso piano ChatGPT del tuo modello e i lavori vengono eseguiti sulla tua Machine. Non serve un terminale. Se hai effettuato l’accesso allo stesso account ChatGPT, la tua Machine può anche vedere e usare i ripristini del tuo limite di utilizzo.
- **Altri modi**, **Sul mio computer**: il lavoro viene eseguito sul tuo computer, con Codex collegato lì. La connessione è crittografata ed è valida solo per quel computer. Installa The Machine lì, associala dalla pagina Account, esegui `codex login` e lascia The Machine in esecuzione. Il risultato torna nell’attività. Quando il computer è spento, i lavori restano in attesa.
- **Altri modi**, **Codex cloud**: il lavoro viene eseguito nel cloud di OpenAI. Premi **Collega Codex**. Usa lo stesso piano ChatGPT del tuo modello e OpenAI chiede un altro codice, per Codex. Poi inserisci l’ambiente Codex cloud nelle Impostazioni.

Oppure accedi dalla dashboard: **Connessioni**, **Codice**, **Codex**, poi **Copia il codice e apri OpenAI**. Una Machine ospitata in autonomia esegue direttamente la stessa procedura di accesso.

Su una Machine ospitata, **Codex e Claude Code** appare nelle Impostazioni quando GitHub o Codex è collegato. Per gli sviluppatori: la [guida agli agenti](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
