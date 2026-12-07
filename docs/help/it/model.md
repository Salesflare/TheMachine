---
title: Modello
area: settings
summary: Quale modello di IA ti risponde, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
In **Impostazioni** > **Modello** puoi vedere quali modelli di IA svolgono le attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ciascun modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un unico modello si occupa di tutto.

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: le bozze usano GPT-6.1 Terra, tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanto hai consumato dell’uso incluso questo mese e quando si azzera.

Con l’IA inclusa, vengono preparate in anticipo meno attività, a un ritmo che evita di esaurire la quota mensile.

**Il tuo modello** usa il tuo accesso a ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando esaurisci l’uso incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Se una Machine ospitata non ha un’IA funzionante, per esempio perché non hai completato l’accesso a ChatGPT o Claude, sotto **Serve il tuo intervento** trovi un avviso: **Accedi di nuovo** apre la sezione La tua IA, mentre **Usa l’IA inclusa** riavvia il lavoro con un solo tocco.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento di inattività, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è attivo o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, viene indicato sotto **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, scade circa quattro settimane dopo aver effettuato l’accesso. Tre giorni prima, compare un avviso sotto **Serve il tuo intervento** e ricevi un’email. Alla scadenza, ricevi una notifica e, se non è già stata inviata, anche l’email. Fino a quando non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude può usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del servizio, mentre **Fatto** nasconde la riga.

## Modello e ragionamento nelle chat

In **Chat** scegli il modello e il livello di ragionamento per le chat delle attività e per l’aiuto. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e consuma più risorse del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma più risorse. Una nuova Machine parte con **Ragionamento basso**: offre buoni risultati consumando molte meno risorse del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiare l’impostazione solo per una chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Scegli di nuovo l’opzione delle Impostazioni per seguire quelle impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo usano ciascuno un modello proprio.

## Limiti

Se il tuo piano ha limiti di utilizzo, per esempio i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, puoi vedere quanto hai consumato e quando si azzera ciascun limite. La sola consultazione non consuma risorse del tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. Il controllo dei nuovi messaggi continua fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non mette mai il lavoro in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in quel caso la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi contenuti restano consultabili tramite la ricerca. I messaggi scritti da una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se al tuo piano ChatGPT restano degli azzeramenti, in Attività compare una breve frase quando il lavoro in background rallenta: a circa il 65% del limite di 5 ore o al 90% del limite settimanale. La frase indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** azzera i limiti dopo la tua conferma. × nasconde la frase finché il limite non si azzera. Se non hai azzeramenti, non compare nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino a quel momento, in Attività e in Impostazioni compare **Attiva i ripristini**. Si apre la procedura di Codex nella pagina di configurazione, dove puoi accedere con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard trovi il limite raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT include degli azzeramenti, **Usa un azzeramento** azzera i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Negli altri casi, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima del primo controllo, Attività te lo segnala e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il tuo provider: il primo controllo parte automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo consultabili, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

Quando raggiungi un limite, una Machine ospitata che offre l’IA inclusa ti chiede una volta: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino a quando il limite non si azzera?» **Usa l’IA inclusa** ti permette di riprendere subito il lavoro. La stessa frase compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Uso l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello torna a funzionare automaticamente. Quando esaurisci l’uso incluso del mese, il lavoro resta in attesa come prima.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva con un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, tornano le pause.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, sotto La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
