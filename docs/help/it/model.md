---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** quando un solo modello fa tutto.

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta quando vuoi. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando l’IA inclusa è attiva, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando il tempo che resta nel mese non basta per la richiesta successiva.

Con l’IA inclusa, vengono preparate in anticipo meno attività, distribuite in modo da non esaurire il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. L’IA inclusa continua a funzionare finché non colleghi un tuo modello. Quando esaurisci l’uso incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. In caso contrario, l’IA inclusa continua a funzionare e sotto **IA** viene indicato il motivo, per esempio «La tua IA non ha risposto in tempo.» oppure «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** richiede di nuovo una risposta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è andato a buon fine, lo indica sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere a lavorare con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se scade il tuo accesso a ChatGPT, **Serve il tuo intervento** te lo segnala. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, secondo le tue impostazioni. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso vale per gli accessi ad altri modelli.

Se The Machine rinnova il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando l’accesso scade, ricevi una notifica e l’email, se non è già stata inviata. Il lavoro in background resta in attesa finché non accedi di nuovo. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Per impostazione predefinita, un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat** scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma di più. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per modificare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il loro modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vengono mostrati il consumo e il momento in cui si azzera ciascun limite. Consultare le informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, per esempio con una chiave API, non comporta mai pause.

Il lavoro in background non viene mai svolto con GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usa GPT-6.1 Sol anche quando il tuo modello principale è GPT-6.2 Sol: in quel caso, GPT-6.2 non riutilizza le istruzioni memorizzate nella cache e consuma di più il tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il tuo modello principale. Le tue chat mantengono il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha ancora degli azzeramenti disponibili, in Attività compare una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. Indica quanto hai consumato e quanti azzeramenti ti restano. **Usa un azzeramento** reimposta i limiti dopo la tua conferma. × nasconde la notifica fino al ripristino di quel limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre la fase di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato il limite raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** reimposta i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo si avvia automaticamente quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungili tramite il tuo provider: il primo controllo si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata soggetta a limiti se il provider continua a rifiutarla: in tal caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti di una chiave gratuita sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non riesce a completare un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti di utilizzo, come succede con le chiavi gratuite.» Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA e **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Se il provider IA rifiuta la tua chiave API prima del primo controllo, per esempio perché è stata eliminata, il controllo resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API non funziona più. Aggiungi una nuova chiave o usa un’altra IA.» Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, quando li raggiungi una Machine ospitata che offre l’IA inclusa ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?» **Usa l’IA inclusa** ti permette di riprendere a lavorare subito. La stessa notifica compare nella fase IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino al ripristino del limite di ChatGPT alle 18:30.» Dopo il ripristino, il tuo modello torna a essere usato automaticamente. Quando esaurisci l’uso incluso del mese, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il modello principale e ne hai esaurito l’uso mensile, il lavoro resta in attesa fino al mese successivo. In cima alla dashboard compare un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gennaio.» Per continuare prima di allora, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva con un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il modello di riserva.» Se il modello di riserva smette di funzionare, il lavoro torna in pausa.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, sotto La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
