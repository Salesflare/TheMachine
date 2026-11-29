---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanto ha usato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 1ea849d773157d19
---
In **Impostazioni** > **Modello** puoi vedere quale modello IA svolge il **Lavoro in background** e come hai effettuato l’accesso, per esempio con ChatGPT.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, **Serve il tuo intervento** ti avvisa e ricevi un’email. Quando l’accesso termina, ricevi una notifica e, se non è già stata inviata, anche l’email. Fino a quando non accedi di nuovo, le verifiche dei nuovi messaggi restano in attesa. **Accedi di nuovo** risolve il problema in un passaggio e le verifiche riprendono subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per l’addestramento per impostazione predefinita: **Disattiva l’addestramento con i tuoi dati** apre questa impostazione presso il provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per l’Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e usa una parte maggiore del tuo piano. **Ragionamento ultra** coinvolge assistenti per le domande più difficili e usa più risorse di tutti gli altri livelli. Una nuova Machine inizia con **Ragionamento basso**: offre buoni risultati usando molte meno risorse del tuo piano. La modifica si applica dal messaggio successivo.

Per cambiarlo in una sola chat, tocca il modello o il livello di ragionamento sotto la casella del messaggio. Seleziona di nuovo l’opzione di Impostazioni per seguire le Impostazioni.

Le verifiche, il tuo profilo e le bozze preparate in anticipo usano un modello dedicato.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali dei piani ChatGPT o Claude, puoi vedere quanto hai usato e quando si azzera ciascun limite. La sola visualizzazione non usa il tuo piano.

## Spazio per le tue chat

Il Lavoro in background lascia spazio alle tue chat. Si mette in pausa quando raggiungi circa il 65% del limite di 5 ore. Le verifiche dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività usano circa un settimo del limite settimanale al giorno. Un accesso senza limiti, come una chiave API, non viene mai messo in pausa.

Il Lavoro in background non usa mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usa GPT-6.1 Sol anche se il modello principale è GPT-6.2 Sol: in questo caso, 6.2 non riutilizza le istruzioni memorizzate nella cache e usa quindi più risorse del tuo piano. Dalla versione OpenClaw 2026.11.10 in poi, il Lavoro in background torna a usare il modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di una verifica, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e notifiche delle app che chiaramente non richiedono interventi, così le verifiche usano meno risorse del tuo piano. Questi messaggi restano ricercabili. I messaggi di una persona, una fattura, un avviso di sicurezza o un codice di accesso vengono sempre verificati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, Attività mostra una breve nota quando il Lavoro in background rallenta: intorno al 65% del limite di 5 ore o al 90% del limite settimanale. La nota indica quanto hai usato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde la nota fino al successivo azzeramento del limite. Se non hai azzeramenti disponibili, non appare nulla di nuovo.

Su una Machine ospitata, la tua Machine rileva e usa gli azzeramenti quando accedi a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, Attività e Impostazioni mostrano **Attiva i ripristini**. Si apre la fase di Codex nella pagina di configurazione, dove accedi con un codice, come per l’accesso a ChatGPT.

## Quando si raggiunge un limite

Nella parte superiore della dashboard viene indicato quale limite è stato raggiunto e quando si azzera. Il lavoro resta in attesa, poi riprende da dove si era interrotto. Non perdi nulla. Se il tuo piano ChatGPT include azzeramenti, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre invece la pagina di configurazione. In caso contrario, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando si raggiunge un limite e il lavoro non resta in attesa. Nella parte superiore della dashboard appare «Limite ChatGPT raggiunto, uso il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
