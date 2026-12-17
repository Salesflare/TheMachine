---
title: Modello
area: settings
summary: Quale modello di IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** o **Lettura, attività e bozze** se un solo modello si occupa di tutto.

Le IA con cui chatti, come Claude o ChatGPT collegate alla tua Machine, sono separate: aggiungerne una, passare a un’altra o rimuoverla non cambia nulla qui. Vedi [Passare a un’altra IA o aggiungerne una](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di passare dall’una all’altro in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra risulta piena quando ciò che resta del mese non basta per la richiesta successiva.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di consumare tutto il mese.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo» o «La tua IA ha raggiunto il limite di utilizzo». **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è andato a buon fine, lo segnala sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA e **Usa l’IA inclusa** permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più rapidamente di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT scade, **Serve il tuo intervento** te lo segnala. Durante l’orario di lavoro, la tua Machine te lo comunica anche una volta tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. **Accedi di nuovo** riprende il lavoro in background. Lo stesso avviso vale per l’accesso ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo e mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando scade, ricevi una notifica e, se non è già stata inviata, anche quell’email. Fino a quando non accedi di nuovo, il lavoro in background resta in pausa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del servizio e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello attualmente selezionato resta tale e un modello che rimuovi non viene aggiunto di nuovo. L’IA inclusa mantiene i suoi modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma di più del tuo piano. **Ragionamento ultra** usa assistenti per le domande più difficili e consuma di più. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per modificarli solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione di Impostazioni per seguire le Impostazioni.

Le verifiche, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come quelli di 5 ore e settimanali di un piano ChatGPT o Claude, vengono mostrati il consumo e il momento in cui ciascun limite si azzera. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. Le verifiche dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se GPT Astra è il tuo modello principale, il lavoro in background usa il modello Sol idoneo più recente dello stesso fornitore presente nell’elenco. Se non c’è un modello Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Fino ad allora, o se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come alternativa per il lavoro in background. Le tue chat mantengono il modello che hai scelto.

Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, quando possibile il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In quella versione, GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e consuma quindi di più del tuo piano.

Prima di una verifica, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono attenzione, così le verifiche consumano meno del tuo piano. Restano comunque ricercabili. I messaggi di una persona, una bolletta, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, Attività mostra brevemente un avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. Indica quanto hai consumato e quanti azzeramenti ti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde l’avviso fino al successivo azzeramento di quel limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre la sezione di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard viene indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Se su una Machine ospitata non hai effettuato l’accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare la prima occhiata, Attività te lo segnala e la prima occhiata si avvia automaticamente quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungili tramite il tuo fornitore: la prima occhiata si avvia automaticamente nel giro di pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il fornitore continua a rifiutarla: in questo caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera una breve prova, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attivata. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco.

Se il tuo fornitore di IA rifiuta la chiave API prima della prima occhiata, per esempio perché è stata eliminata, la prima occhiata resta in attesa. **Serve il tuo intervento** mostra «La tua chiave API non funziona più. Aggiungi una nuova chiave o usa un’altra IA». Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera una breve prova, la prima occhiata si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa chiede, quando raggiungi il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino del limite?». **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. Lo stesso messaggio compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino al ripristino del limite di ChatGPT alle 18:30». Dopo il ripristino, il tuo modello riprende automaticamente il suo posto. Una volta esaurito l’utilizzo incluso del mese, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il tuo modello principale e hai esaurito l’utilizzo del mese, il lavoro resta in attesa fino al mese successivo. Nella parte superiore della dashboard compare un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gen». Per continuare prima di allora, passa al tuo modello in Impostazioni, **Modello**.

## Con un modello alternativo

Se la tua Machine ha un modello alternativo con un altro piano o fornitore, subentra quando raggiungi un limite e il lavoro non resta in attesa. Nella parte superiore della dashboard compare «Limite di ChatGPT raggiunto, uso il tuo modello alternativo». Se il modello alternativo smette di funzionare, il lavoro viene nuovamente messo in pausa.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
