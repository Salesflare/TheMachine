---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
In **Impostazioni**, **Modello** mostra quale modello IA svolge il **Lavoro in background** e come hai effettuato l’accesso, per esempio con ChatGPT.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** ti avvisa e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche un’email. Fino a quando non accedi di nuovo, il lavoro in background resta in attesa. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre l’impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento nelle chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle attività e la sezione Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento permette di rispondere meglio alle domande difficili, ma è più lento e consuma una parte maggiore del tuo piano. **Ragionamento ultra** usa assistenti aggiuntivi per le domande più difficili e consuma più di tutti. Una nuova Machine usa **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiarlo solo in una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione di Impostazioni per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo usano un modello dedicato.

## Limiti

Se il tuo piano prevede limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, qui puoi vedere quanto hai consumato e quando si azzera ciascun limite. Consultare queste informazioni non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; gli altri lavori consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, per esempio con una chiave API, non si mette mai in pausa.

Il lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, GPT-6.2 non riutilizza le istruzioni memorizzate nella cache e consuma una parte maggiore del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il modello principale. Le tue chat mantengono il modello che hai scelto.

Prima di un controllo, un modello più leggero (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano consultabili tramite la ricerca. I messaggi scritti da una persona, le bollette, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se al tuo piano ChatGPT restano degli azzeramenti, la sezione Attività mostra una breve notifica quando il lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. Indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la notifica fino al ripristino del limite. Se non hai azzeramenti, non viene mostrato nulla.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre il passaggio di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene indicato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era fermato. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** riavvia i limiti. Se la Machine è ospitata e non hai effettuato l’accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva su un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a fermarsi.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
