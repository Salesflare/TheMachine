---
title: Modello
area: settings
summary: Quale modello IA risponde per te, quanto ragiona e quanto ha consumato dei limiti del tuo piano.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
In **Impostazioni**, **Modello** puoi vedere quali modelli IA svolgono le tue attività e come hai effettuato l’accesso, per esempio con ChatGPT. La riga di ogni modello indica a cosa serve: **Lettura e attività**, **Bozze** oppure **Lettura, attività e bozze** se un solo modello fa tutto.

## IA inclusa o il tuo modello

Se il tuo account ospitato lo permette, **IA** ti consente di scegliere tra **Inclusa** e **Il tuo modello**, e di cambiare scelta in qualsiasi momento. L’IA inclusa non richiede l’accesso e usa modelli più piccoli, adatti all’uso quotidiano: per le bozze usa GPT-6.1 Terra, per tutto il resto GPT-6 Luna. Il tuo modello usa i modelli più potenti del tuo piano. La barra mostra quanto hai consumato dell’utilizzo incluso del mese e quando si azzera.

**Il tuo modello** usa il tuo account ChatGPT, Claude o un altro servizio di IA. **Collega il tuo modello** apre la sezione La tua IA del tuo account, dove puoi effettuare l’accesso. Finché non colleghi un tuo modello, l’IA inclusa continua a funzionare. Quando hai esaurito l’utilizzo incluso del mese, vedrai anche **Collega il tuo modello**. Passare all’IA inclusa dopo aver raggiunto il limite del tuo piano ti permette di continuare subito a lavorare: i limiti del tuo piano non si applicano all’IA inclusa.

Su una Machine ospitata con accesso a ChatGPT, il modello principale è GPT-6.2 Sol: risponde più velocemente di GPT-6.1 Sol allo stesso prezzo.

Quando The Machine rinnova automaticamente il tuo accesso a ChatGPT, la riga mostra **Accesso mantenuto da The Machine**. Il rinnovo avviene in anticipo, in un momento tranquillo, mai mentre è in corso un’attività. Se la riga indica che il rinnovo non è in corso o continua a non riuscire, puoi comunque usare il tuo account e il team ne viene informato. Se ChatGPT ti disconnette, vedrai **Serve il tuo intervento**.

Su una Machine ospitata, l’accesso a Claude dura circa un anno. Con `claude auth login`, termina circa quattro settimane dopo l’accesso. Tre giorni prima, vedrai **Serve il tuo intervento** e riceverai un’email. Alla scadenza, riceverai una notifica e, se non è già stata inviata, anche quell’email. Finché non effettui di nuovo l’accesso, le attività in background restano in attesa. **Accedi di nuovo** risolve il problema in un solo passaggio e le attività riprendono subito.

Un piano personale ChatGPT o Claude potrebbe usare le tue chat per addestrare i modelli per impostazione predefinita. **Disattiva l’addestramento con i tuoi dati** apre questa impostazione sul sito del provider, mentre **Fatto** nasconde la riga.

## Modello e ragionamento per le chat

In **Chat**, scegli il modello e il livello di ragionamento per le chat delle tue attività e per la sezione Aiuto. Vedrai solo i modelli e i livelli disponibili con il tuo accesso.

Più ragionamento aiuta a rispondere meglio alle domande difficili, ma è più lento e consuma più risorse del tuo piano. **Ragionamento ultra** usa modelli di supporto per le domande più difficili e consuma più risorse. Una nuova Machine usa **Ragionamento basso**: offre buoni risultati consumando molte meno risorse del tuo piano. Le modifiche si applicano dal messaggio successivo.

Per cambiare le impostazioni di una sola chat, tocca il modello o il livello di ragionamento sotto il campo del messaggio. Scegli di nuovo l’opzione di Impostazioni per usare le impostazioni generali.

I controlli, il tuo profilo e le bozze preparate in anticipo continuano a usare il proprio modello.

## Limiti

Se il tuo piano ha limiti di utilizzo, come i limiti di 5 ore e settimanali di un piano ChatGPT o Claude, vedrai quanto hai consumato e quando si azzera ciascun limite. La lettura non consuma risorse del tuo piano.

## Spazio per le tue chat

Le attività in background lasciano spazio alle tue chat. Si mettono in pausa quando hai consumato circa il 65% del limite di 5 ore. I controlli dei nuovi messaggi continuano fino a circa il 90% del limite settimanale; le altre attività consumano circa un settimo del limite settimanale al giorno. Un account senza limiti, come quello con una chiave API, non viene mai messo in pausa.

Le attività in background non usano mai GPT-6 Astra. Con un accesso a ChatGPT e una versione di OpenClaw precedente alla 2026.11.10, usano GPT-6.1 Sol anche se il tuo modello principale è GPT-6.2 Sol: in questo caso, la versione 6.2 non riutilizza le istruzioni memorizzate nella cache e consuma più risorse del tuo piano. Dalla versione 2026.11.10 di OpenClaw in poi, le attività in background tornano a usare il tuo modello principale. Le tue chat continuano a usare il modello che hai scelto.

Prima di un controllo, un modello più piccolo (GPT-6 Luna con ChatGPT, Haiku con Claude) mette da parte newsletter, promozioni e avvisi delle app che chiaramente non richiedono interventi, così i controlli consumano meno risorse del tuo piano. Questi messaggi restano disponibili nella ricerca. I messaggi di una persona, una bolletta, un avviso di sicurezza o un codice di accesso vengono sempre controllati.

## Prima di raggiungere un limite

Se il tuo piano ChatGPT ha azzeramenti disponibili, in Attività compare un breve messaggio quando le attività in background rallentano: quando hai consumato circa il 65% del limite di 5 ore o il 90% del limite settimanale. Il messaggio indica quanto hai consumato e quanti azzeramenti restano. **Usa un azzeramento** riavvia i limiti dopo la tua conferma. × nasconde il messaggio finché il limite non si azzera. Se non hai azzeramenti disponibili, non compare nulla.

Su una Machine ospitata, la tua Machine vede e usa gli azzeramenti una volta effettuato l’accesso a Codex sulla tua Machine con lo stesso account ChatGPT. Fino ad allora, in Attività e in Impostazioni vedrai **Attiva i ripristini**. Questo apre la sezione Codex della pagina di configurazione, dove puoi accedere con un codice, come per ChatGPT.

## Quando raggiungi un limite

Nella parte superiore della dashboard vedrai quale limite hai raggiunto e quando si azzera. Le attività restano in attesa e poi riprendono da dove si erano interrotte. Non perdi nulla. Se il tuo piano ChatGPT ha azzeramenti disponibili, **Usa un azzeramento** riavvia i limiti. Su una Machine ospitata senza accesso a Codex, **Attiva i ripristini** apre la pagina di configurazione. Altrimenti, **Vedi gli azzeramenti in ChatGPT** apre la pagina di ChatGPT.

Se raggiungi il limite prima di dare la prima occhiata, in Attività vedrai un messaggio e la prima occhiata partirà da sola quando il limite si azzera. Se hai esaurito i crediti dell’account associato a una chiave API, aggiungi crediti tramite il provider. La prima occhiata partirà da sola entro pochi minuti.

Quando raggiungi il limite, una Machine ospitata che offre l’IA inclusa ti chiede: «Hai raggiunto il limite di ChatGPT. Vuoi continuare con l’IA inclusa fino all’azzeramento?». **Usa l’IA inclusa** ti permette di continuare subito a lavorare. Lo stesso messaggio compare nella sezione IA della pagina di configurazione.

Il tuo modello resta quello principale: l’IA inclusa lo sostituisce solo finché dura il limite e la dashboard mostra «Stai usando l’IA inclusa fino all’azzeramento del limite di ChatGPT alle 18:30». Dopo l’azzeramento, il tuo modello riprende automaticamente. Quando hai esaurito l’utilizzo incluso del mese, il limite torna a essere applicato come prima.

## Con un modello di riserva

Se la tua Machine ha un modello di riserva associato a un altro piano o provider, subentra quando raggiungi un limite e le attività non restano in attesa. Nella parte superiore della dashboard vedrai «Limite di ChatGPT raggiunto, sto usando il modello di riserva». Se il modello di riserva smette di funzionare, le pause riprendono.

## Cambiare il modello principale

Il modello principale è quello che usa il resto di The Machine. Su una Machine ospitata, puoi cambiarlo nella pagina di configurazione, in La tua IA, oppure con **Cambia metodo di accesso** sotto **IA**. Sul tuo computer, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) e la [guida ai modelli](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
