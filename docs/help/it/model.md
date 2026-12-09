---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto hai consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
In **Impostazioni**, **Modello** puoi vedere quali modelli di IA svolgono le tue attività e con quale account hai effettuato l’accesso, per esempio ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un solo modello si occupa di tutto.

## IA inclusa o il tuo modello

Se è disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e cambiare scelta in qualsiasi momento. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti alle attività di tutti i giorni: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. Quando usi l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

Con l’IA inclusa, il numero di attività preparate in anticipo è minore, così da non esaurire mai il limite mensile.

**Il tuo modello** usa l’accesso al tuo account ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’utilizzo mensile incluso, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi riprendere subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello subentra solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** prova a usare di nuovo il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo trovi indicato sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di riprendere a lavorare con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga indica **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT termina la tua sessione, te lo segnala **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, te lo segnala **Serve il tuo intervento** e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non ti è ancora arrivata, anche l’email. Finché non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un passaggio e le attività riprendono subito.

Un piano personale di ChatGPT o Claude potrebbe usare le tue chat per addestrare i modelli per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il servizio e **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’assistenza. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Un livello di ragionamento più alto aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma di più il tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e consuma più di tutti. Una nuova Machine usa **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Scegli di nuovo l’opzione di Impostazioni per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo mantengono il loro modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, puoi vedere quanto ne hai consumato e quando si azzera ogni limite. Consultare non consuma il tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si fermano quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Le attività in background non usano mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente a 2026.11.10, usano GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma di più del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, le attività in background tornano a usare il tuo modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano consultabili. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve messaggio quando il lavoro in background rallenta: quando raggiungi circa il 65% del limite di 5 ore o il 90% del limite settimanale. Il messaggio indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde il messaggio fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti non appena accedi a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre la procedura di Codex nella pagina di configurazione, dove accedi con un codice, come per il tuo account ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard trovi il limite raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano fermate. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare un’occhiata per la prima volta, Attività te lo segnala e la prima occhiata parte automaticamente quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungine presso il tuo fornitore: la prima occhiata partirà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il fornitore continua a rifiutarla: in quel caso, le attività attendono mezz’ora tra un tentativo e l’altro.

Quando raggiungi il limite, una Machine ospitata che offre l’IA inclusa ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di riprendere subito a lavorare. Lo stesso messaggio compare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard indica «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Una volta esaurito l’utilizzo mensile incluso, il limite torna a bloccare le attività come prima.

Se l’IA inclusa è il tuo modello principale e hai esaurito l’utilizzo mensile, le attività restano in attesa fino al mese successivo. In cima alla dashboard trovi un messaggio, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1 gen.». Per continuare prima di allora, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o fornitore, subentra quando raggiungi un limite e le attività non restano in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, cambialo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
