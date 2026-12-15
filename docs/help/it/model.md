---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono il tuo lavoro e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

Le IA con cui chatti, come Claude o ChatGPT collegati alla tua Machine, sono separate: aggiungerne una, cambiarla o rimuoverla non modifica nulla qui. Vedi [Passare a un’altra IA o aggiungerne una](ai-connections.md#switch-or-add-an-ai).

## IA inclusa o il tuo modello

Se il tuo account ospitato lo prevede, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti alle attività di tutti i giorni: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra appare piena quando il credito rimasto per il mese non basta per la richiesta successiva.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire il credito del mese.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o a un’altra IA. **Collega il tuo modello** apre La tua IA nel tuo account, dove puoi accedere. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci il credito mensile incluso, compare anche **Collega il tuo modello**. Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo segnala sotto **Serve il tuo intervento**: **Accedi di nuovo** apre La tua IA, mentre **Usa l’IA inclusa** fa ripartire il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se la sessione di ChatGPT termina, **Serve il tuo intervento** te lo segnala. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta con una notifica sul telefono, su Telegram e via email, in base alle tue impostazioni. **Accedi di nuovo** riavvia il lavoro in background. Lo stesso avviso vale per gli accessi agli altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche quell’email. Fino a quando non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riparte subito.

Un piano personale ChatGPT o Claude può usare per impostazione predefinita le tue chat per addestrare i modelli: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’Aiuto. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento permette di rispondere meglio alle domande difficili, ma richiede più tempo e consuma una parte maggiore del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più complesse e consuma più risorse. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto ne hai consumato e quando si azzera ciascun limite. La sola consultazione non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Il lavoro in background non viene mai eseguito su GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma quindi più risorse del tuo piano. Dalla versione 2026.11.10 di OpenClaw in poi, il lavoro in background torna a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono attenzione, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare una breve indicazione quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde l’indicazione fino all’azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard viene indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo si avvia automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, acquistane altri presso il provider: il primo controllo si avvia automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in quel caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita o una chiave Gemini che non supera un breve test raggiunge il limite, **Serve il tuo intervento** indica «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite». Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Se il provider dell’IA rifiuta la tua chiave API prima del primo controllo, per esempio perché è stata eliminata, il primo controllo resta in attesa. **Serve il tuo intervento** indica «La tua chiave API ha smesso di funzionare. Aggiungi una nuova chiave o usa un’altra IA». Su una Machine ospitata, **Scegli la tua IA** apre La tua IA, dove puoi inserire una nuova chiave, mentre **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco. Quando la nuova chiave risponde a un breve test, il primo controllo si avvia automaticamente.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede se vuoi usarla una volta raggiunto il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al suo azzeramento?» **Usa l’IA inclusa** ti permette di continuare subito. La stessa indicazione compare anche nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard indica «Stai usando l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello torna a essere usato automaticamente. Quando esaurisci il credito mensile dell’IA inclusa, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il modello principale e hai esaurito il credito del mese, il lavoro resta in attesa fino al mese successivo e la parte superiore della dashboard te lo segnala, per esempio con «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gennaio». Per continuare prima di allora, passa al tuo modello da **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. Nella parte superiore della dashboard compare «Limite di ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a essere messo in pausa.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo dalla pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
