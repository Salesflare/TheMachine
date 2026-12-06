---
title: Modello
area: settings
summary: Quale modello di IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
In **Impostazioni**, **Modello** mostra quali modelli di IA svolgono le attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze**, se un solo modello fa tutto.

## IA inclusa o il tuo modello

Se disponibile per il tuo account ospitato, **IA** ti permette di scegliere **Inclusa** o **Il tuo modello** e di cambiare scelta in qualsiasi momento. Per usare l’IA inclusa non serve accedere e vengono usati modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanta parte dell’uso incluso di questo mese hai consumato e quando si azzera.

Con l’IA inclusa, vengono preparate in anticipo meno attività, con un ritmo che evita di esaurire l’uso mensile.

**Il tuo modello** usa l’accesso a ChatGPT, Claude o un’altra IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi accedere. L’IA inclusa continua a funzionare finché non colleghi un tuo modello. Quando esaurisci l’uso incluso del mese, compare anche **Collega il tuo modello**. Se passi all’IA inclusa dopo aver raggiunto il limite del tuo piano, il lavoro può riprendere subito: i limiti del tuo piano non si applicano all’IA inclusa.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Se The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è in funzione o continua a non riuscire, il tuo accesso funziona comunque e il team ne viene informato. Se ChatGPT ti disconnette, compare **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima della scadenza compare **Serve il tuo intervento** e ricevi un’email. Dopo la scadenza ricevi una notifica e, se non è già stata inviata, anche l’email. Finché non accedi di nuovo, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un passaggio e il lavoro riprende subito.

Un piano personale ChatGPT o Claude potrebbe usare per impostazione predefinita le tue chat per addestrare i modelli: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle attività e per l’assistenza. Vedi solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma richiede più tempo e consuma di più del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma più di ogni altro livello. Una nuova Machine parte da **Ragionamento basso**: offre buoni risultati consumando molto meno del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare il livello solo per una chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione di Impostazioni per seguire le impostazioni.

I controlli, il tuo profilo e le bozze preparate in anticipo usano ciascuno il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come quelli di 5 ore e settimanali dei piani ChatGPT o Claude, vengono mostrati il consumo e l’orario del ripristino di ciascun limite. Consultare i contenuti non consuma il tuo piano.

## Spazio per le tue chat

Il lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiunge circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non mette mai in pausa il lavoro.

Il lavoro in background non viene mai svolto con GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma di più del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il lavoro in background torna a usare il modello principale. Le tue chat mantengono il modello che hai scelto.

Prima di un controllo, un modello piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) separa newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così i controlli consumano meno del tuo piano. Questi messaggi restano ricercabili. I messaggi scritti da una persona, le fatture, gli avvisi di sicurezza e i codici di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha degli azzeramenti disponibili, Attività mostra una breve riga quando il lavoro in background rallenta: a circa il 65% del limite di 5 ore o al 90% di quello settimanale. La riga indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la riga fino al ripristino di quel limite. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti dopo che Codex sulla tua Machine ha effettuato l’accesso allo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre la sezione Codex della pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando raggiungi un limite

In cima alla dashboard viene mostrato quale limite hai raggiunto e quando si azzera. Il lavoro resta in attesa e poi riprende da dove si era fermato. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. Negli altri casi, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare una prima occhiata, Attività te lo segnala e il primo controllo parte automaticamente quando il limite si azzera. Se l’account associato a una chiave API ha esaurito i crediti, aggiungine tramite il provider: il primo controllo partirà automaticamente entro pochi minuti. Una chiave API senza limiti di utilizzo da consultare, come una chiave Gemini gratuita, viene considerata limitata se il provider continua a rifiutarla: in quel caso, il lavoro resta in attesa per mezz’ora tra un tentativo e l’altro.

Su una Machine ospitata che offre l’IA inclusa, quando raggiungi il limite compare una richiesta: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino al ripristino?» **Usa l’IA inclusa** permette al lavoro di riprendere subito. La stessa richiesta compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Stai usando l’IA inclusa fino al ripristino del limite di ChatGPT alle 18:30». Dopo il ripristino, il tuo modello torna a essere usato automaticamente. Quando esaurisci l’uso incluso del mese, il lavoro resta in attesa come prima.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e il lavoro non resta in attesa. In cima alla dashboard compare «Limite di ChatGPT raggiunto, in uso il modello di riserva». Se il modello di riserva smette di funzionare, il lavoro torna a essere messo in pausa.

## Cambiare il modello principale

Il modello principale è quello usato dal resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
