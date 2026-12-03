---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanta parte dei limiti del tuo piano hai usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA fanno il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un unico modello fa tutto.

## IA inclusa o un tuo modello

Se il tuo account ospitato lo supporta, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare idea in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti del tuo piano. La barra mostra quanta parte dell’uso incluso di questo mese hai consumato e quando si azzera.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre La tua IA nel tuo account, dove puoi accedere. Finché non colleghi un modello tuo, l’IA inclusa continua a funzionare. Quando finisci l’uso incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, vedrai **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima, vedrai **Serve il tuo intervento** e riceverai un’email. Alla scadenza, riceverai una notifica e, se non è già stata inviata, anche l’email. Finché non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale di ChatGPT o Claude può usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma più risorse del tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma più risorse. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati usando molte meno risorse del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni per una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione delle Impostazioni per seguire le Impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto hai usato e quando si azzera ciascun limite. La lettura non consuma le risorse del tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il modello principale. Le tue chat mantengono il modello che hai scelto.

Prima di un controllo, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) esclude newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività vedrai una breve indicazione quando il lavoro in background rallenta: a circa il 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’indicazione fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino a quel momento, in Attività e Impostazioni vedrai **Attiva i ripristini**. Si apre la procedura di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard vedrai quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Se hai una Machine ospitata senza aver effettuato l’accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima della prima lettura, in Attività vedrai un’indicazione e la prima lettura si avvierà automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il provider: la prima lettura si avvierà automaticamente entro pochi minuti.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva con un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. Nella parte superiore della dashboard vedrai «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
