---
title: Modello
area: settings
summary: Quale modello IA ti risponde, quanto ragiona e quanta parte dei limiti del tuo piano ha già usato.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
In **Impostazioni**, **Modello** puoi vedere quali modelli IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. Sotto ogni modello trovi le attività per cui viene usato: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se si occupa di tutto.

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando usi l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando la parte di mese rimanente non basta per la richiesta successiva.

Con l’IA inclusa vengono preparate in anticipo meno attività, con una frequenza tale da non esaurire mai il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’uso incluso del mese, vedrai anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** invia un’altra richiesta al tuo modello.

Se una Machine ospitata non ha un modello IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è andato a buon fine, lo vedrai sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere a lavorare con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se termina la sessione di ChatGPT, lo vedrai sotto **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine te lo segnala anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso vale anche per l’accesso ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, vedrai **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso continua a funzionare e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima della scadenza, lo vedrai sotto **Serve il tuo intervento** e riceverai un’email. Alla scadenza riceverai una notifica e, se non è già stata inviata, anche quell’email. Il lavoro in background si ferma finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude può usare per impostazione predefinita le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Un livello di ragionamento più alto aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma una parte maggiore del tuo piano. **Ragionamento ultra** usa modelli ausiliari per le domande più difficili e consuma più risorse. Una nuova Machine usa inizialmente **Ragionamento basso**, che offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello dedicato.

## Limiti

Se il tuo piano ha limiti di utilizzo, come quelli di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto ne hai usato e quando ciascun limite si azzera. Consultare i contenuti non usa il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, per esempio con una chiave API, non viene mai messo in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Se hai effettuato l’accesso a ChatGPT e usi una versione di OpenClaw precedente alla 2026.11.10, il lavoro in background usa GPT-6.1 Sol, anche se il tuo modello principale è GPT-6.2 Sol: in quel caso, la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e quindi consuma più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il tuo modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se nel tuo piano ChatGPT hai ancora degli azzeramenti disponibili, Attività mostra un breve avviso quando il lavoro in background rallenta: a circa il 65% del limite di 5 ore o al 90% del limite settimanale. L’avviso indica quanto hai usato e quanti azzeramenti ti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’avviso finché il limite non si azzera. Se non hai azzeramenti disponibili, non appare nessun avviso.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti una volta effettuato l’accesso a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio Codex della pagina di configurazione, dove puoi accedere con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard trovi quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se nel tuo piano ChatGPT hai degli azzeramenti, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare la prima occhiata, Attività te lo segnala e la prima occhiata si avvia automaticamente quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungine altri tramite il provider: la prima occhiata si avvierà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso, il lavoro riprova ogni mezz’ora.

Quando raggiungi il limite, una Machine ospitata che offre l’IA inclusa chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di continuare subito a lavorare. Lo stesso avviso appare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Stai usando l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello torna in funzione automaticamente. Quando esaurisci l’uso incluso del mese, il lavoro resta in attesa come prima.

Se l’IA inclusa è il tuo modello principale e hai esaurito il limite mensile, il lavoro resta in attesa fino al mese nuovo. La parte superiore della dashboard lo segnala, per esempio con «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gen.». Per continuare prima, cambia modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non si ferma. Nella parte superiore della dashboard appare «Limite di ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a fermarsi.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo dalla pagina di configurazione, nella sezione La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
