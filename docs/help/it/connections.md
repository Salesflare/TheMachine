---
title: Connessioni
area: connections
summary: Le tue fonti in un unico posto: controlla come stanno, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## Come stanno

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** separati da una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga che mostra il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa è arrivato di recente. Tocca la fonte per aprire la scheda e i **Dettagli**.

Una sincronizzazione non riuscita, poi recuperata da quella successiva, è mostrata in grigio. Solo un errore ancora presente nell’ultima sincronizzazione è indicato come problema, insieme all’ora del prossimo tentativo.

I conteggi mostrano tutto ciò che la fonte ha importato, compresa la [cronologia](history.md), cosa è arrivato nelle ultime 24 ore e cosa non è ancora stato controllato. Per un calendario, il conteggio indica gli eventi.

Ogni fonte prende il nome dal suo account, così come lo chiama il servizio: il tuo indirizzo, un profilo X, uno spazio di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, oltre all’indirizzo o al nome utente se il nome non lo indica già. Se due fonti dello stesso tipo hanno lo stesso nome, viene aggiunto un dettaglio che le distingue, come Slack o X, oppure l’indirizzo dello spazio di lavoro.

Ogni fonte indica anche in una riga cosa importa e, se può agire, che lo farà solo dopo che avrai premuto **Invia** o dato l’OK.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server legge le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le fonti pertinenti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedi di aggiungerla.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

Se la tua Machine rileva un motivo per suggerire una fonte, in cima a **Connessioni** trovi **Suggerito per te**, con una breve spiegazione: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

L’elenco indica se hai già collegato una fonte e mostra il relativo account. Selezionala per aggiungerne un’altra: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda o **Personale**, poi premi **Collega**. Per email e calendari, la scelta viene chiesta solo se l’indirizzo non è sufficiente a stabilirla. Si apre nel browser della tua Machine la pagina di accesso di un sito come LinkedIn o X. Una volta effettuato l’accesso, la procedura prosegue da sola. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal mostrano un codice QR da scansionare.

Premi **Annulla** per interrompere l’aggiunta. Se hai chiuso prima di finire, riapri **Connessioni** da qualsiasi dispositivo: riprenderai dal passaggio in cui ti eri fermato. Una volta collegata la fonte, la tua Machine inizia subito a leggerla e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, le fonti con un proprio accesso ti permettono di accedere direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostra l’esito dell’accesso. Anche GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android mostrano qui il codice.

Sul tuo computer, puoi accedere alle stesse fonti dopo aver abbinato la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune fonti offrono anche un altro metodo, come la tua app o una chiave.

Premendo **Riconnetti** sulla fonte o in **Serve il tuo intervento** si apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da terminale.

## Lavoro o personale

Ogni fonte è classificata come di lavoro, per un’azienda che indichi, o personale. Puoi cambiare la classificazione in **Dettagli**. **Stimato** significa che la tua Machine l’ha dedotta dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la classificazione viene dedotta dall’indirizzo, se è chiaro: un servizio di posta come Gmail o Outlook.com è personale, il dominio del tuo team è di lavoro. Altrimenti ti viene chiesto una volta, subito dopo l’accesso. Con **Cambia** puoi scegliere tu. Se in seguito la posta indica l’altra opzione, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiare la classificazione.

## Funzioni

Una fonte può importare segnali, che diventano attività, svolgere azioni per le tue attività, come leggere un documento o inviare, rispondere o modificare qualcosa dopo la tua conferma, oppure fare entrambe le cose. Se fa entrambe le cose, in **Dettagli** trovi un interruttore per ciascuna funzione: **Raccoglie segnali** e **Può fare cose**. Una delle due deve restare attiva. Per disattivarle entrambe, disconnetti la fonte. Una chat, Todoist, Microsoft To Do e Google Tasks hanno solo **Può fare cose**.

Se **Raccoglie segnali** è disattivato, la fonte non si sincronizza. Se **Può fare cose** è disattivato, la tua Machine non legge, prepara bozze o modifica nulla tramite quella fonte.

## Rimuovere una fonte

Apri la fonte, vai in **Dettagli** e premi **Disconnetti**. La tua Machine smette di leggerla, ma i dati già importati restano. Su una Machine ospitata, per una fonte il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) trovi **Disconnetti ↗**, che apre quella pagina.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la rimozione, viene mostrato lo stato In attesa e la procedura continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni account è mostrato sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. L’account comparirà in **Accessi** e, se il sito disconnette la tua Machine, potrai accedere di nuovo con un tocco. Le password restano crittografate sulla tua Machine. Premi **Dimentica** per rimuovere un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** parte dall’ambito dell’attività; con **Altro nome…** puoi scegliere un nome personalizzato. L’attività accede con l’account adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede una volta quale scegliere e lo ricorda per quell’attività.

**Accessi** mostra ogni sito una sola volta, con i relativi account sotto: il nome utente e un menu con il relativo ambito. Puoi cambiarlo in qualsiasi momento da lì. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non scegli un’opzione. Se cambi l’ambito di un accesso usato da un’attività, l’attività chiederà di scegliere di nuovo.

Con **Importa** puoi importare gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine e viene mostrata direttamente nella finestra di dialogo, come quando esegui l’azione di un’attività con **Fallo**. Accedi lì: la tua Machine proseguirà fino all’esportazione. Una riga indica cosa devi ancora fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione. La tua Machine avvia la procedura una volta e apre il link automaticamente se l’email arriva in una casella collegata entro 10 minuti; altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la vista si ingrandisce sul punto in cui devi digitare. Se la pagina è diversa dal previsto, vengono mostrati i passaggi per completare l’operazione manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, i dati vengono letti direttamente da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Seleziona poi gli accessi da conservare. La tua Machine non accede mai al gestore di password per te, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: stesso sito, `https` e porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i dati che legge e quelli che può inviare.
