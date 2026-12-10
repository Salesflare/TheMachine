---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le attività e come hai effettuato l’accesso, per esempio con ChatGPT. Accanto a ogni modello trovi l’uso previsto: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello si occupa di tutto.

## IA inclusa o il tuo modello

Se il tuo account ospitato lo permette, **IA** ti consente di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa quelli più potenti del tuo piano. Quando è attiva l’IA inclusa, una barra mostra quanto hai usato questo mese e quando si azzera.

La barra risulta piena quando quello che resta del mese non basta per la prossima richiesta.

Con l’IA inclusa, vengono preparate in anticipo meno attività, così da non esaurire mai il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o a un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un modello tuo, l’IA inclusa continua a funzionare. Quando esaurisci l’uso incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello entra in funzione solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** invia un’altra richiesta al tuo modello.

Se su una Machine ospitata non funziona alcuna IA, per esempio perché non hai completato l’accesso a ChatGPT o Claude, sotto **Serve il tuo intervento** trovi le istruzioni. **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se The Machine mantiene attivo il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, te lo segnala **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima della scadenza, te lo segnala **Serve il tuo intervento** e ricevi un’email. Alla scadenza ricevi una notifica e, se non è ancora arrivata, anche l’email. Finché non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema con un solo passaggio e il lavoro riprende subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita. **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat sulle attività e per l’assistenza. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Un ragionamento più approfondito aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** usa assistenti per affrontare le domande più difficili e consuma di più. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati usando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione delle Impostazioni per usare le relative impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano prevede limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto ne hai usato e quando si azzera ciascun limite. Consultare le informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non si mette mai in pausa.

Il lavoro in background non viene mai eseguito su GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano consultabili. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve messaggio quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% di quello settimanale. Il messaggio indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde il messaggio fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino a quel momento, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre la procedura di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard trovi il limite raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Se la Machine ospitata non ha Codex connesso, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di controllare per la prima volta, Attività te lo segnala e il primo controllo parte da solo quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungine altri tramite il provider. Il primo controllo partirà da solo entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, per esempio una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla. In tal caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

Se la Machine ospitata offre l’IA inclusa, quando raggiungi il limite ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di continuare subito. Lo stesso messaggio compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando esaurisci l’uso mensile dell’IA inclusa, il lavoro resta in attesa come prima.

Se l’IA inclusa è il tuo modello principale e hai esaurito l’uso mensile, il lavoro resta in attesa fino al mese successivo. La parte superiore della dashboard lo segnala, per esempio con «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gennaio». Per continuare prima, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva su un altro piano o provider, subentra quando raggiungi un limite e il lavoro non si ferma. Nella parte superiore della dashboard compare «Limite di ChatGPT raggiunto. Uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a mettersi in pausa.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
