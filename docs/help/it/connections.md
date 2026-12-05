---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: scopri come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## Come funzionano

La scheda **Connessioni** mostra le tue fonti divise per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Se un tipo include una fonte che richiede il tuo intervento, si apre per prima. Ogni fonte è una riga che mostra come funziona (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e cosa ha importato di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Gli errori di sincronizzazione risolti da una sincronizzazione successiva sono mostrati in grigio. Solo un errore che è ancora il più recente viene mostrato come problema, con l’orario del prossimo tentativo.

I conteggi mostrano tutto ciò che la fonte ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e gli elementi ancora da controllare. Per un calendario, il conteggio riguarda gli eventi.

Ogni fonte ha il nome del suo account, come indicato dal servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche un dettaglio che le distingue, come Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte descrive in una riga cosa importa e, se può anche agire, specifica che lo fa solo dopo che premi **Invia** o confermi con OK.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro** oppure sotto l’elenco, se non ne hai ancora connesse. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo offre solo le fonti pertinenti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. Alla fine di ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

Quando la tua Machine rileva un motivo per consigliarti una fonte, in cima a **Connessioni** trovi **Suggerito per te**, con una breve spiegazione: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già connessa non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe le opzioni usano lo stesso accesso Microsoft, quindi connettendone una si connette anche l’altra.

Se una fonte è già connessa, lo vedi nell’elenco insieme al suo account. Selezionala per aggiungerne un’altra accanto: il modulo lo indica e contiene un link a quella già connessa.

Inserisci le informazioni richieste, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari, la scelta viene chiesta solo se l’indirizzo non basta a determinarlo) e premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua da sola una volta effettuato l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal, invece, mostrano un codice QR da scansionare.

Premi **Annulla** per interrompere la procedura. Se l’hai chiusa prima di terminarla, riapri **Connessioni** da qualsiasi dispositivo: riprenderai dal passaggio in cui eri rimasto. Una volta connessa, la tua Machine inizia subito a leggerla e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, le fonti con una pagina di accesso dedicata si collegano da qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Torni al modulo, che mostra l’esito della procedura. Anche i codici di GitHub, WhatsApp, Codex, delle chat di Telegram e del tuo telefono Android vengono mostrati qui.

Sul tuo computer, le stesse fonti si collegano dopo che abbini la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, come un’app o una chiave personale.

Premi **Riconnetti** sulla fonte o in **Serve il tuo intervento** per aprire lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro (per un’azienda che indichi) o personale. Puoi modificarla in **Dettagli**. **Stimato** indica che la tua Machine ha dedotto la categoria dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiara: un provider di posta come Gmail o Outlook.com indica Personale, mentre il dominio della tua azienda indica Lavoro. Altrimenti, la scelta viene chiesta subito dopo aver effettuato l’accesso. **Cambia** ti permette di impostarla manualmente. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare segnali (che diventano attività), svolgere operazioni per le tue attività (leggere un documento, inviare, rispondere o modificare qualcosa dopo la tua conferma) oppure fare entrambe le cose. Se fa entrambe le cose, in **Dettagli** trovi un interruttore per ciascuna funzionalità: **Raccoglie segnali** e **Può fare cose**. Una delle due deve restare attiva. Per disattivarle entrambe, disconnetti la fonte. Una chat, Todoist, Microsoft To Do, Google Tasks e Obsidian hanno solo **Può fare cose**.

Se disattivi **Raccoglie segnali**, la fonte non si sincronizza. Se disattivi **Può fare cose**, la tua Machine non legge, prepara bozze o modifica nulla tramite quella fonte. Per Obsidian, **Può fare cose** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smette di essere letta. I dati già importati restano disponibili. Su una Machine ospitata, per una fonte il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce), viene mostrato **Disconnetti ↗**: si apre la pagina di configurazione.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, insieme alla data. Finché il servizio non conferma la disconnessione, viene indicato lo stato In attesa e la Machine continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs avevano un accesso separato. Ogni account appare sotto il suo tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando effettui l’accesso. A quel punto, **Accessi** mostra il sito e, quando il sito disconnette la tua Machine, puoi accedere di nuovo con un solo tocco. Le password restano cifrate sulla tua Machine. Premi **Dimentica** per rimuovere un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** parte dal lato dell’attività, mentre **Altro nome…** ti permette di scegliere un nome. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede di scegliere e memorizza la scelta per quell’attività.

**Accessi** mostra ogni sito una sola volta, con gli account sotto: il nome utente e un menu con la categoria. Puoi modificarla in qualsiasi momento da lì. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria, un’attività che ha usato quell’accesso ti chiede di scegliere di nuovo.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando usi **Fallo** per un’attività. Accedi e la tua Machine prosegue con l’esportazione. Un messaggio ti indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link automaticamente quando l’email arriva in una casella connessa entro 10 minuti. Altrimenti, ti chiede di confermare e avviare di nuovo l’esportazione. Sul telefono, la pagina si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa da quella prevista, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine importa il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è connesso sulla tua Machine, importa i dati direttamente da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV esportato da 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web, lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i dati che legge e quelli che può inviare.
