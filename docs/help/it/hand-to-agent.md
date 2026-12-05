---
title: Passa a Claude Code o Codex
area: cards
summary: Invia un’attività di programmazione a Claude Code o Codex. Il risultato torna nell’attività.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## Passa un’attività

1. Nell’attività, apri **…**, poi **Passa…** e scegli **Codex** o **Claude Code**. Vengono mostrati solo gli strumenti che hai configurato.
2. Controlla il riepilogo e cosa riceverà, aggiungi una nota se vuoi e premi **Passa**. **Vedi il lavoro completo** mostra tutte le istruzioni.

L’attività indica che è in corso, poi mostra il risultato con **Cosa ha fatto** e **Mostra modifiche**. **Chiedi modifiche** gli indica cosa cambiare. **Passa…** in **…** ricomincia da capo. **Nascondi** nasconde il risultato. Se passi un’attività bloccata, mostra **In corso…** invece di **Bloccata** mentre il lavoro è in esecuzione.

Un lavoro non invia mai nulla al posto tuo. Se ti lascia un passaggio di pubblicazione o distribuzione da fare, **Fallo** nell’attività esegue quel passaggio. Una risposta scritta resta una bozza che invii tu.

## Nell’app Codex

- **Apri in Codex** apre la conversazione del lavoro nell’app Codex, una volta terminato.
- **Chiedi modifiche** continua nella stessa conversazione di Codex e l’attività la segue.
- Un lavoro si interrompe dopo 30 minuti senza progressi o dopo 6 ore in totale. Un riavvio non lo interrompe.

## Configurazione

In **Impostazioni**, **Modello**, sotto **Codex e Claude Code**:

- **Codex**: dove viene eseguito. Sulla tua Machine o sul tuo computer non serve altro qui. **Cambia** apre la pagina di configurazione.
- **Codex cloud**: il suo ID ambiente, fornito da Codex, e facoltativamente un **Branch** da cui partire.
- **Claude Code**: il link a una sessione di Claude Code.

Claude invia il risultato tramite il connettore The Machine. Aggiungilo una volta su claude.ai, in Impostazioni, Connettori, Aggiungi connettore personalizzato, usando l’indirizzo mostrato sotto la sessione.

## Dove viene eseguito Codex

Su una Machine ospitata, selezionala nella pagina di configurazione, sotto **Aggiungi altro in qualsiasi momento**, **Codex**:

- **Sulla tua Machine** (l’opzione predefinita): premi **Connetti Codex** e inserisci il codice che mostra OpenAI. Usa lo stesso piano ChatGPT del tuo modello e i lavori vengono eseguiti sulla tua Machine. Non serve un terminale. Se hai effettuato l’accesso allo stesso account ChatGPT, consente anche alla tua Machine di vedere e usare i ripristini del limite di utilizzo.
- **Altri metodi**, **Sul mio computer**: il lavoro viene eseguito sul tuo computer, dove hai effettuato l’accesso a Codex. La connessione è crittografata ed è riservata a quel computer. Installa The Machine lì, abbinala dalla pagina Account, esegui `codex login` e lascia The Machine in esecuzione. Il risultato torna nell’attività. Quando il computer è spento, i lavori restano in attesa.
- **Altri metodi**, **Codex cloud**: il lavoro viene eseguito nel cloud di OpenAI. Premi **Connetti Codex**. Usa lo stesso piano ChatGPT del tuo modello e OpenAI ti chiederà un altro codice, per Codex. Poi inserisci l’ambiente Codex cloud in Impostazioni.

Puoi anche accedere dalla dashboard: **Connessioni**, **Codice**, **Codex**, **Ricevi un codice**. Una Machine self-hosted esegue direttamente la stessa procedura di accesso.

Su una Machine ospitata, **Codex e Claude Code** compare in Impostazioni una volta collegato GitHub o Codex. Per gli sviluppatori: la [guida per gli agenti](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
