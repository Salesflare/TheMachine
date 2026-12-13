---
title: Modello
area: settings
summary: Quale modello IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
In **Impostazioni**, **Modello** puoi vedere quali modelli IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica per cosa viene usato: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

## IA inclusa o il tuo modello

Se il tuo account ospitato lo consente, **IA** ti permette di scegliere tra **Inclusa** e **Il tuo modello**, e di passare da una all’altra quando vuoi. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti all’uso quotidiano: GPT-6.1 Terra per le bozze e GPT-6 Luna per tutto il resto. Il tuo modello usa i modelli più potenti del tuo piano. Mentre usi l’IA inclusa, una barra mostra quanto hai consumato questo mese e quando si azzera.

La barra appare piena quando quello che resta del mese non basta per la prossima richiesta.

Con l’IA inclusa vengono preparate in anticipo meno attività, a un ritmo che evita di esaurire il limite mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un modello, l’IA inclusa continua a funzionare. Quando esaurisci l’uso mensile incluso, trovi anche lì **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, puoi continuare a lavorare subito: i limiti del tuo piano non si applicano all’IA inclusa.

Il tuo modello viene usato solo dopo aver risposto a un messaggio di prova. Se non risponde, l’IA inclusa continua a funzionare e **IA** ti spiega il motivo, per esempio «La tua IA non ha risposto in tempo.» o «Hai raggiunto il limite di utilizzo della tua IA.» **Riprova** prova di nuovo a usare il tuo modello.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché l’accesso a ChatGPT o Claude non è stato completato, lo vedrai sotto **Serve il tuo intervento**: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** ti permette di riprendere il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: offre risposte più rapide di GPT-6.1 Sol allo stesso prezzo.

Se il tuo accesso a ChatGPT termina, te lo segnala **Serve il tuo intervento**. Durante l’orario di lavoro, la tua Machine ti avvisa anche una volta tramite notifica sul telefono, Telegram ed email, in base alle tue impostazioni. **Accedi di nuovo** per riprendere il lavoro in background. Lo stesso avviso si applica agli accessi ad altri modelli.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo e mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** te lo segnala e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche quell’email. Finché non accedi di nuovo, il lavoro in background è in pausa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per addestrare i modelli, per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento nelle chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e usa una parte maggiore del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma di più. Una nuova Machine usa **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per modificare l’impostazione in una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione Impostazioni per seguire le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello a parte.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto hai consumato e quando si azzera ciascun limite. Consultare i dati non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il tuo modello principale è GPT-6.2 Sol: in questo caso, GPT-6.2 non riutilizza le istruzioni memorizzate nella cache e consuma una parte maggiore del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il tuo modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo, GPT-6 Luna con ChatGPT o Haiku con Claude, mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano consultabili nella ricerca. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, Attività mostra un breve avviso quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. L’avviso indica quanto hai consumato e quanti azzeramenti ti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. Tocca × per nascondere l’avviso fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non appare nessun avviso.

Su una Machine ospitata, la tua Machine può vedere e usare gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio di Codex nella pagina di configurazione, dove puoi accedere con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard trovi il limite raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Se hai una Machine ospitata senza Codex collegato, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di consultare i dati per la prima volta, Attività te lo segnala e la prima consultazione si avvia da sola quando il limite si azzera. Se l’account associato a una chiave API non ha più crediti, aggiungine altri presso il provider; la prima consultazione partirà da sola entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in quel caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

I limiti delle chiavi gratuite sono troppo bassi per la tua Machine e aspettare non risolve il problema. Quando una chiave gratuita, o una chiave Gemini che non supera un breve test, raggiunge il limite, **Serve il tuo intervento** mostra «La tua chiave IA continua a raggiungere i limiti, come succede con le chiavi gratuite.» Usa una chiave con la fatturazione attiva. Su una Machine ospitata, **Scegli la tua IA** apre la sezione La tua IA e **Usa l’IA inclusa** ti permette di passare all’IA inclusa con un solo tocco.

Per gli altri limiti, una Machine ospitata che offre l’IA inclusa ti chiede cosa fare una volta raggiunto il limite: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?» **Usa l’IA inclusa** ti permette di continuare a lavorare subito. Lo stesso avviso appare nel passaggio IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo per il tempo in cui si applica il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Quando il limite si azzera, il tuo modello torna a essere usato automaticamente. Se esaurisci l’uso mensile incluso, il lavoro resta in attesa come prima.

Quando l’IA inclusa è il tuo modello principale e hai esaurito l’uso mensile, il lavoro resta in attesa fino al mese successivo. In cima alla dashboard trovi un avviso, per esempio «Limite di utilizzo dell’IA inclusa raggiunto. Si azzera il 1° gennaio.» Per continuare prima, passa al tuo modello in **Impostazioni**, **Modello**.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard trovi l’avviso «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro viene nuovamente messo in pausa.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, sotto La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
