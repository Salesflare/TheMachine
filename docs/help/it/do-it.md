---
title: Fallo e cosa viene inviato
area: cards
summary: Fallo prepara il lavoro. Non viene inviato, pagato o modificato nulla finché non approvi il passaggio.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: f0e9ce0406ead846
---
## Cosa fa Fallo

**Fallo** chiede alla tua Machine di preparare l’attività: scrivere una bozza di risposta, cercare informazioni o compilare un modulo. Usa i tuoi account e il suo browser, proprio come faresti tu.

Per un’attività che prevede un acquisto, **Fallo** può [cercare prodotti con Shop](shop.md). Scegli un articolo, poi controlla tutto e paga al momento del pagamento.

Il pulsante indica cosa scriverà: **Scrivi una risposta** per rispondere a un’email o a un messaggio in chat, **Scrivi un’email** o **Scrivi un messaggio** per scriverne uno nuovo e **Scrivi** per un documento. Per tutto il resto, come una prenotazione, un pagamento o un modulo, il pulsante è **Fallo**. In ogni caso, prepara soltanto una bozza: la controlli tu prima che venga inviata.

Nel browser il lavoro procede rapidamente: un modello veloce cerca, fa clic, legge le pagine e compila i moduli, poi la tua Machine controlla il risultato. Il modello non inserisce mai password o codici e si ferma prima di fare clic per inviare, pagare o eliminare.

Per aggiungere qualcosa mentre lavora, scrivilo nella chat dell’attività: lo terrà presente (vedi [Chat dell’attività](card-chat.md#add-something-while-it-works)).

Mentre lavora nel browser, l’attività e la relativa chat mostrano la pagina in tempo reale, anche tra un passaggio e l’altro, finché il lavoro non è terminato. Fai clic sull’immagine per aprire il browser. Nell’attività si apre più grande, con **Ferma**: basta premerlo una volta per interrompere subito l’esecuzione.

Nel browser, tu e la tua Machine vi alternate: mentre fai clic o scrivi, aspetta. Riprende circa 10 secondi dopo che hai smesso o quando chiudi la vista. Se ti chiede di fare clic nel punto in cui vuoi scrivere, fallo prima.

Prima di rispondere o passare il lavoro a qualcun altro, controlla se sono arrivate risposte più recenti, anche da un collega. Se l’attività è già stata gestita, te lo segnala. Se ha modificato un documento o una pagina, l’attività include un link.

Quando riesce a portare a termine un’attività complessa su un sito o in un flusso di lavoro, la tua Machine conserva i passaggi sotto forma di skill, senza i dati di nessuno. Le attività successive su quel sito usano la skill come guida, mai come autorizzazione: per inviare o pagare dovrai comunque dare il tuo consenso. Le skill sono visibili in **Apprendimento > Skill** con l’etichetta **Appreso da un compito**.

Se i passaggi di una skill non funzionano più per tre attività di fila, la tua Machine la disattiva. La riattiva solo se un’attività successiva mostra cosa funziona ora o se la riattivi tu.

## Non viene inviato nulla senza il tuo consenso

- Una risposta viene restituita come bozza. Con **Rivedi e invia** la apri, pronta per essere modificata; viene inviata solo quando premi **Invia ora** (o Ctrl+Enter, ⌘Enter su Mac).
- Durante il salvataggio delle modifiche e l’avvio dell’invio, il pulsante mostra **Invio…**. Se il salvataggio non riesce, il pulsante riappare e la finestra spiega il motivo.
- Se un’attività contiene due o più email, nella relativa chat trovi un unico pulsante per controllarle tutte. Le email vengono mostrate una alla volta con **Successivo**. Nell’ultimo passaggio puoi inviarle tutte. Ognuna risulta inviata solo dopo l’effettivo invio.
- Le email sono mostrate come appariranno, con grassetto, elenchi e link. I messaggi di Slack e le chat sono in testo semplice.
- Nella stessa finestra, scegli **Chiedi modifiche**, indica cosa vuoi cambiare e la tua Machine rifarà la bozza.
- Una risposta riguarda l’email più recente della conversazione. La fonte dell’attività apre quell’email.
- Un passaggio che conferma un’azione, come inviare un modulo, pagare o prenotare, resta in attesa della tua conferma o di una tua richiesta nella chat. Se confermi un passaggio, gli altri restano in attesa: l’attività si chiude solo quando sono stati completati tutti. Se il messaggio chiedeva anche altro o l’altra persona aspetta una tua risposta, l’attività resta aperta con la risposta pronta per l’invio.
- Prima che tu tocchi il pulsante, l’attività e la relativa chat mostrano cosa verrà inviato con quel passaggio. Un invito di calendario mostra il titolo, l’orario, gli invitati e se verrà aggiunto un link alla riunione.
- **Già fatto** sopra un passaggio rimanda a un’altra attività che ha già eseguito la stessa azione: pagato la stessa fattura, identificata dal numero, prenotato la stessa prenotazione o aggiunto lo stesso evento, problema, commento o documento. **Tentativo eseguito…, esito sconosciuto** significa che un tentativo precedente non è stato confermato: la tua Machine controlla prima di riprovare. Una somiglianza nel solo importo, beneficiario o testo non fa comparire questo avviso, che non viene mai mostrato per un’attività ricorrente. Puoi comunque confermare.
- Quando cerca un orario, tiene conto dei calendari collegati: prima di proporti degli orari, controlla le riunioni previste in quei giorni. Se un messaggio indica un giorno, come «venerdì alle 11» o «la settimana prossima», sa già cosa c’è in calendario per quel periodo.
- Nella chat di un’attività, una bozza non viene mai inviata nello stesso messaggio in cui è stata scritta.
- Finché non approvi, l’attività resta in **Per te** con lo stato **Preparata**. Nell’elenco viene indicato che nulla verrà inviato finché non la approvi. **Preparata** significa che c’è una bozza o un risultato pronto da approvare. Se il lavoro termina senza una bozza o un risultato perché serve il tuo intervento, per esempio una decisione, un’informazione mancante, l’accesso o una scelta, l’attività mostra **Serve il tuo intervento** e una riga spiega cosa occorre. Lo stesso vale se ha solo risposto o fornito una spiegazione («Risposto. Non è ancora stato fatto nulla.»), con **Fallo** come prima opzione. Lo stesso vale per le notifiche e il riepilogo del mattino. L’attività indica che una bozza è stata inviata solo dopo il suo effettivo invio.
- Anche una bozza non ancora utilizzabile, per esempio una proposta senza prezzo, mostra **Serve il tuo intervento**: la domanda appare nella riga e **Rispondi** ti guida al passaggio successivo. La bozza resta nell’attività. Trovi **Invia** sotto **⋯** oppure **Copia bozza** sopra i pulsanti. Aggiungi tu le informazioni mancanti per riportarla allo stato **Preparata**.
- Una risposta interlocutoria, che si limita a promettere un lavoro («Ti invierò il preventivo»), mostra **Serve il tuo intervento**: «Risposta interlocutoria pronta. Da fare: inviare il preventivo.» **Invia** resta la prima opzione e l’attività rimane aperta dopo l’invio.
- Una bozza che può essere inviata così com’è resta **Preparata**. Se c’è un punto che si potrebbe migliorare, una riga lo segnala: «La bozza è pronta. Una domanda: …».
- Di una bozza lunga vengono mostrate le prime 3 righe. Con **Mostra altro** o toccando il testo puoi aprire il resto. **Rivedi e invia** mostra sempre la bozza completa.

Se sono adatti due approcci, sotto la bozza trovi **Altro approccio** per leggere la seconda versione. **Usa questa bozza** sostituisce la prima. Puoi poi controllarla, modificarla o inviarla come al solito. La maggior parte delle bozze ha un solo approccio.

A volte, sotto il campo di **Chiedi modifiche**, trovi alcuni suggerimenti. Toccane uno per richiederlo subito, come se lo avessi scritto e salvato. Se vuoi chiedere qualcos’altro, scrivi le tue istruzioni. Nessuno dei due passaggi invia il messaggio.

A seconda della fonte, può inviare un’email, un messaggio diretto su Slack o un messaggio su WhatsApp, Telegram, LinkedIn o X. Nell’articolo di ogni connessione trovi i dettagli su cosa può inviare.

## Modificare un’email

- Usa i pulsanti sopra il testo oppure `Ctrl B` per il grassetto, `Ctrl I` per il corsivo e `Ctrl K` per un link (`⌘` su Mac). Ci sono anche i pulsanti per gli elenchi puntati e numerati.
- L’indirizzo di un link deve iniziare con https://. Il testo incollato viene inserito senza colori né immagini.
- Prima dell’invio viene rimosso tutto ciò che non è supportato nella formattazione dell’email. Il messaggio ti mostra come verrà inviato. Premi di nuovo **Invia ora** per inviarlo.
- L’email viene inviata esattamente come appare, insieme a una copia in testo semplice per le app di posta che non mostrano la formattazione.

## Quando non è possibile

- «Non puoi inviarlo da qui.» significa che devi copiare la bozza con **Copia bozza** e inviarla tu.
- Per una bozza destinata a una pagina web, come un modulo o un post, trovi **Fallo**: la tua Machine compila la pagina nel browser e la invia dopo che l’hai toccato.
- Se un’attività mostra **Serve il tuo intervento** e non c’è ancora nulla da inviare, aprire o leggere, la prima opzione è **Rispondi**: indica cosa serve e il lavoro continuerà. Se c’è un passaggio che puoi fare solo tu, come un pagamento tramite la tua banca, trovi **Segna come fatto**.
- **Serve il tuo aiuto** indica che c’è una domanda: scegli **Rispondi**. **Bloccata** indica che il lavoro si è fermato senza una domanda; l’attività spiega il motivo.
- Se ti è stato chiesto più di un dato, ogni domanda ha le sue opzioni o un breve campo, a volte già compilato con la risposta precedente. **Rispondi** invia tutte le risposte insieme.
- Se qualcuno ti ha chiesto informazioni o file, prepara una bozza di risposta con ciò che ha trovato e ti chiede solo il resto.
- Se manca qualcosa che solo tu puoi fornire, te lo chiede e prepara una bozza solo per ciò che può essere inviato senza, per esempio una risposta per confermare una data. Non prepara una risposta che si limiti a dire che arriverà.
- **Riprova** esegue di nuovo l’attività. **Chiedi modifiche** richiede qualcosa di diverso. Se l’attività è bloccata, la prima opzione è **Riprova**; con **Dettagli** puoi vedere cosa ha provato a fare.
- **L’operazione sta richiedendo più tempo del solito. Nuovo tentativo in corso.** significa che il primo tentativo ha esaurito il tempo. Il secondo riprende da ciò che ha trovato il primo. Se anche il secondo non va a buon fine, l’attività te lo segnala e resta in attesa.
- Se l’attività è bloccata perché l’esecuzione stessa non è riuscita, dopo l’aggiornamento la tua Machine riprova da sola una volta.
- La tua Machine riprova da sola un’esecuzione non riuscita al massimo due volte. Poi aspetta un nuovo elemento, per esempio un nuovo messaggio o una tua indicazione nella chat, oppure che tu scelga **Riprova**.
- Se il servizio di IA è sovraccarico o smette temporaneamente di rispondere, l’attività te lo segnala e prosegue con un modello alternativo funzionante che hai configurato. Se non ne hai configurato uno, riprova dopo pochi secondi, poi a intervalli più lunghi per un massimo di sei ore, senza usare i normali tentativi automatici. Se non riesce comunque a proseguire, scegli **Riprova**.
- Mentre prepara l’attività, compare una frase semplice che indica cosa sta facendo la tua Machine, per esempio «Sta leggendo l’email», «Sta leggendo il PDF», «Sta ragionando» o «Sta scrivendo la bozza». Il robot accanto all’attività fa lo stesso: legge, digita o ragiona. Quando serve qualcosa da parte tua, si mette accanto alla domanda con un punto esclamativo; se qualcosa non va, appare accanto al motivo con un’aria dispiaciuta. Resta fermo se il dispositivo richiede meno movimento. I passaggi dettagliati restano nella chat dell’attività.
- Mentre scrive un messaggio, puoi vedere la bozza prendere forma nell’attività e nella relativa chat. I pulsanti per inviarla compaiono dopo che è stata controllata e salvata. Il testo finale può differire leggermente da quello che hai visto.
- Un’attività con stato **In preparazione…** inizia entro pochi secondi. Se deve attendere, spiega il motivo e indica all’incirca quando inizierà, per esempio «Inizia al termine dell’attività in corso».
- Quando l’uso lo consente, la tua Machine tiene pronte le attività idonee più in alto nell’elenco **Per te**. Quando apri la dashboard, prepara altre bozze seguendo l’ordine dell’elenco. Le bozze restano in attesa mentre usi **Fallo** o chiedi qualcosa nella chat di un’attività. Non viene inviato nulla senza il tuo consenso.
- **Fallo** ha la precedenza sulle bozze preparate in background. Se raggiungi il limite di utilizzo del tuo piano IA, **Fallo** te lo segnala e avvia l’attività quando il limite si azzera o non appena può subentrare un’altra IA. Premi **Fallo** su un’attività oppure scrivi nella relativa chat: la tua Machine riprova subito, al massimo una volta al minuto.
- Se un sito ti chiede di accedere, premi **Accedi** oppure **Apri il browser** ed effettua l’accesso lì. La tua Machine riprenderà da sola. Se non lo fa, premi **Continua**: prima la tua Machine ricontrolla il browser e, se il sito mostra ancora la schermata di accesso, te lo segnala invece di ricominciare.
- Se si ferma perché è stato inviato un codice al telefono o manca un’autorizzazione, l’attività indica cosa serve e mostra **Continua** o **Riprova**. Se manca una connessione, per esempio a Slack, nell’attività trovi **Connetti Slack**. Una volta collegato Slack, il lavoro continua da solo.
