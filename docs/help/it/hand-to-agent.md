---
title: Passa a Claude Code o Codex
area: cards
summary: Invia un’attività di programmazione a Claude Code o Codex. Il risultato torna sull’attività.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Passa un’attività

1. Nell’attività, apri **…**, poi **Passa…** e scegli **Codex** o **Claude Code**. Vengono mostrati solo gli strumenti che hai configurato.
2. Controlla il riepilogo e cosa riceverà, aggiungi una nota se vuoi e premi **Passa**. **Vedi il lavoro completo** mostra il brief completo.

L’attività mostra che è in corso, poi il risultato con **Cosa ha fatto** e **Mostra modifiche**. **Chiedi modifiche** gli invia le modifiche da fare. **Passa…** in **…** avvia di nuovo il lavoro. **Nascondi** mette da parte il risultato. Se passi un’attività bloccata, durante il lavoro mostra **In corso…** invece di **Bloccata**.

Un lavoro non invia mai nulla per conto tuo. Se ti lascia un passaggio di pubblicazione o distribuzione da fare, **Fallo** nell’attività esegue quel passaggio. Una risposta che ha scritto resta una bozza che invii tu.

## Nell’app Codex

- **Apri in Codex** apre la conversazione del lavoro nell’app Codex, una volta terminato.
- **Chiedi modifiche** continua nella stessa conversazione di Codex e l’attività segue la conversazione.
- Se l’agente riscrive una bozza, può anche aggiornare una descrizione che non corrisponde più. La bozza la leggi e la invii comunque tu.
- Il lavoro si interrompe dopo 30 minuti senza progressi o dopo 6 ore in totale. Un riavvio non lo interrompe.

## Configurazione

In **Impostazioni**, **Modello**, sotto **Codex e Claude Code**:

- **Codex**: dove viene eseguito. Sulla tua Machine o sul tuo computer non serve fare altro qui; **Cambia** apre la pagina di configurazione.
- **Codex cloud**: il suo ID ambiente, da Codex, e, facoltativamente, un **Branch** da cui partire.
- **Claude Code**: il link a una sessione di Claude Code.

Claude invia il risultato tramite il connettore di The Machine. Aggiungilo una sola volta su claude.ai, in Impostazioni, Connettori, Aggiungi connettore personalizzato, usando l’indirizzo mostrato sotto la sessione.

## Dove viene eseguito Codex

Su una Machine ospitata, scegli l’opzione nella pagina di configurazione, sotto **Aggiungi altre opzioni quando vuoi**, **Codex**:

- **Sulla tua Machine** (impostazione predefinita): premi **Collega Codex** e inserisci il codice mostrato da OpenAI. Usa lo stesso piano ChatGPT del tuo modello e i lavori vengono eseguiti sulla tua Machine. Non serve un terminale. Se hai effettuato l’accesso con lo stesso account ChatGPT, consente anche alla tua Machine di vedere e usare i ripristini del limite di utilizzo.
- **Altre modalità**, **Sul mio computer**: il lavoro viene eseguito sul tuo computer, dove hai effettuato l’accesso a Codex. La connessione è cifrata ed è valida solo per quel computer. Installa The Machine lì, abbinala dalla pagina Account, esegui `codex login` e tieni The Machine in esecuzione. Il risultato torna sull’attività. Quando il computer è spento, i lavori restano in attesa.
- **Altre modalità**, **Codex cloud**: il lavoro viene eseguito nel cloud di OpenAI. Premi **Collega Codex**. Usa lo stesso piano ChatGPT del tuo modello e OpenAI chiede un altro codice, per Codex. Poi inserisci l’ambiente Codex cloud in Impostazioni.

Puoi anche accedere dalla dashboard: **Connessioni**, **Codice**, **Codex**, poi **Copia il codice e apri OpenAI**. Una Machine self-hosted esegue direttamente la stessa procedura di accesso.

Su una Machine ospitata, **Codex e Claude Code** compare in Impostazioni quando GitHub o Codex è collegato. Per gli sviluppatori: la [guida agli agenti](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
