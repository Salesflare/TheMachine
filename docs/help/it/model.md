---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto hai usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerle, cambiarle o rimuoverle non cambia nulla qui. Scopri come [cambiare o aggiungere un’IA](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti alle attività di tutti i giorni: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando è in uso l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando la quantità rimasta per il resto del mese non basta per la prossima richiesta.

Con l’IA inclusa vengono preparate in anticipo meno attività, con una frequenza calibrata per non esaurire mai il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre La tua IA nel tuo account, dove puoi accedere. Fino a quando non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando hai esaurito l’uso incluso per il mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e in **IA** trovi il motivo, per esempio «La tua IA non ha risposto in tempo» oppure «Hai raggiunto il limite di utilizzo della tua IA». **Riprova** chiede di nuovo una risposta al tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché non hai completato l’accesso a ChatGPT o Claude, sotto **Serve il tuo intervento** trovi un avviso: **Accedi di nuovo** apre La tua IA, mentre **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se termini la sessione di accesso a ChatGPT, trovi un avviso sotto **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. **Accedi di nuovo** fa ripartire il lavoro in background. Lo stesso avviso vale per gli accessi ad altri modelli.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, nella riga trovi **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, trovi un avviso sotto **Serve il tuo intervento** e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non l’hai già ricevuta, anche quell’email. Fino a quando non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riprende subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento nelle chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Quando esce una versione più recente di un modello già presente nell’elenco, la tua Machine può aggiungerla al selettore. Controlla ogni giorno e dopo un aggiornamento o un nuovo accesso. Il modello selezionato resta invariato e un modello che rimuovi non viene aggiunto di nuovo. L’IA inclusa mantiene i propri modelli.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e usa più risorse del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma di più. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati usando molte meno risorse del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare il modello o il livello di ragionamento solo per una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Per seguire le impostazioni, seleziona di nuovo l’opzione Impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vengono mostrati i consumi e quando si azzera ciascun limite. La consultazione non usa risorse del tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; per le altre attività viene usato circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Se il modello principale è GPT Astra, il lavoro in background usa il modello Sol idoneo più recente del tuo elenco, fornito dallo stesso provider. Se l’elenco non contiene modelli Sol, la tua Machine ne aggiunge uno quando ne trova uno idoneo. Nel frattempo, o se rimuovi l’unico modello Sol, il lavoro in background continua a usare il modello principale. Astra non viene usato come modello di riserva per il lavoro in background. Le tue chat mantengono il modello che hai scelto.

Se usi ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, quando possibile il lavoro in background usa GPT-6.1 Sol al posto di GPT-6.2 Sol. In questa versione GPT-6.2 Sol non riutilizza le istruzioni memorizzate nella cache e consuma quindi più risorse del tuo piano.

Prima di un controllo, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve nota quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. La nota indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la nota fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni trovi **Attiva i ripristini**. Apre la procedura di Codex nella pagina di configurazione, dove accedi con un codice, come per ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard trovi il limite raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza Codex collegato, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima della tua prima consultazione, trovi un avviso in Attività e la prima consultazione inizia da sola quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine dal provider: la prima consultazione inizia da sola nel giro di pochi minuti. Una chiave API senza limiti di utilizzo consultabili, per esempio una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in questo caso il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, trovi sotto **Serve il tuo intervento** l’avviso «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco.

Se il provider IA rifiuta la tua chiave API prima della prima consultazione, per esempio perché è stata eliminata, la prima consultazione resta in attesa. Sotto **Serve il tuo intervento** trovi l’avviso «La tua chiave API non funziona più. Aggiungi una nuova chiave o usa un’altra IA». Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi incollare una nuova chiave, mentre **Usa l’IA inclusa** permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave supera un breve test, la prima consultazione inizia da sola.

Per gli altri limiti, se la Machine ospitata offre l’IA inclusa, al raggiungimento del limite compare una richiesta: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al suo azzeramento?». **Usa l’IA inclusa** permette al lavoro di riprendere subito. La stessa richiesta compare anche nella sezione IA della pagina di configurazione.

Il tuo modello resta il modello principale: l’IA inclusa lo sostituisce solo per la durata del limite e nella dashboard compare «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello torna a essere usato automaticamente. Quando esaurisci l’uso mensile dell’IA inclusa, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il modello principale e hai esaurito l’uso mensile, il lavoro resta in attesa fino al mese nuovo e nella parte superiore della dashboard trovi un avviso, per esempio «Hai raggiunto il limite di utilizzo dell’IA inclusa. Si azzera il 1° gennaio». Per continuare prima, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non si ferma. Nella parte superiore della dashboard trovi l’avviso «Hai raggiunto il limite di ChatGPT, sto usando il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a fermarsi.

Se il servizio IA di un’attività è sovraccarico o smette brevemente di rispondere, l’attività prosegue usando un modello di riserva funzionante che hai configurato, anche se ha già iniziato a usare gli strumenti. Se non c’è un modello di riserva funzionante, resta in attesa e riprova per un massimo di sei ore. Le nuove attività continuano a usare il modello abituale.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
