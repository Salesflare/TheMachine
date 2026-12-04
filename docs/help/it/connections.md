---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## Come funzionano

La scheda **Connessioni** mostra le tue fonti divise per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Se una fonte richiede il tuo intervento, il relativo tipo si apre per primo. Ogni fonte è una riga che mostra come funziona (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa è arrivato di recente. Tocca una fonte per aprire la relativa scheda e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, viene mostrata in grigio. Solo l’ultimo tentativo non riuscito viene segnalato come problema, con l’indicazione di quando verrà riprovato.

I conteggi mostrano tutto ciò che la fonte ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per i calendari, viene contato il numero di eventi.

Ogni fonte prende il nome dal suo account, secondo il nome usato dal servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene aggiunto un dettaglio per distinguerle, come Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte spiega in una riga cosa importa e, se può agire, specifica che lo farà solo dopo che avrai premuto **Invia** o dato l’autorizzazione.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora connesse. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le proprie fonti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per aggiungere una fonte. Il motivo viene indicato in una riga: email da Stripe, riunioni Zoom sul calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. La tua Machine conteggia questi elementi al suo interno, senza inviare nulla all’esterno. Una fonte connessa non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi connettendone una si connette anche l’altra.

Se una fonte è già connessa, nell’elenco viene indicato l’account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella che hai già.

Inserisci le informazioni richieste, come una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari ti verrà chiesto solo se l’indirizzo non è indicativo) e premi **Collega**. Per siti come LinkedIn o X, si apre la schermata di accesso nel browser della tua Machine e la procedura continua automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; le chat di Telegram e Signal mostrano un codice QR da scansionare.

Premi **Annulla** per interrompere l’aggiunta. Se hai chiuso prima di finire, riapri **Connessioni** da qualsiasi dispositivo: riprenderai dallo stesso passaggio. Una volta connessa, la tua Machine inizia subito a leggere la fonte e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, puoi accedere direttamente qui alle fonti che richiedono un accesso: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, dove vedrai l’esito. Anche GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android mostrano qui il codice.

Sul tuo computer, puoi accedere alle stesse fonti dopo aver abbinato la tua Machine al tuo account: la prima volta, premi **Abbina questa Machine**. Alcune fonti offrono anche un altro metodo, come la tua app o una chiave.

Premendo **Riconnetti** su una fonte o in **Serve il tuo intervento** si apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro, per un’azienda che indichi, o personale. Puoi cambiare la classificazione in **Dettagli**. **Stimato** significa che la tua Machine l’ha dedotta dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la classificazione viene dedotta dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com è personale, mentre il dominio del tuo team indica lavoro. Altrimenti, ti viene chiesto una volta subito dopo l’accesso. **Cambia** ti permette di impostarla manualmente. Se in seguito le email indicano una classificazione diversa, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare segnali (che diventano attività), svolgere azioni per le tue attività (leggere un documento, inviare o rispondere a un messaggio o modificare qualcosa dopo la tua autorizzazione) oppure fare entrambe le cose. Se fa entrambe le cose, in **Dettagli** trovi un interruttore per ciascuna: **Raccoglie segnali** e **Può fare cose**. Uno dei due deve restare attivo. Per disattivarli entrambi, disconnetti la fonte. Chat, Todoist e Microsoft To Do offrono solo **Può fare cose**.

Se disattivi **Raccoglie segnali**, la fonte non si sincronizza. Se disattivi **Può fare cose**, la tua Machine non leggerà, preparerà bozze o modificherà nulla tramite quella fonte.

## Rimuovere una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smetterà di essere letta. Quello che ha già importato resta. Su una Machine ospitata, per le fonti il cui accesso viene gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni e quando li hai rimossi. Finché il servizio non conferma la disconnessione, viene mostrato lo stato In attesa e la procedura continua a essere ripetuta. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Gli account compaiono in **Accessi** e, quando un sito disconnette la tua Machine, puoi accedere di nuovo con un tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** usa come opzione iniziale la categoria dell’attività; **Altro nome…** ti permette di scegliere un nome personalizzato. Un’attività usa l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo te lo chiederà una volta e ricorderà la scelta per quell’attività.

In **Accessi**, ogni sito compare una volta con i relativi account sotto: il nome utente e un menu con la categoria. Puoi cambiarla dal menu in qualsiasi momento. Gli accessi salvati prima dell’introduzione delle categorie mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria, dovrai scegliere di nuovo l’accesso per le attività che lo usavano.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine e viene mostrata direttamente nella finestra di dialogo, come quando scegli **Fallo** per un’attività. Accedi e la tua Machine procede con l’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta, apre il link quando arriva in una casella email connessa, entro 10 minuti. In caso contrario, ti chiede di confermare ed esportare di nuovo. Sul telefono, la schermata si ingrandisce sul campo da compilare. Se la pagina è diversa da quanto previsto, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine importa il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è connesso sulla tua Machine, gli accessi vengono importati da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo una volta terminata l’operazione.

Seleziona poi gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password per conto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: stesso sito, `https` e porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti in arrivo: i controlli recenti e cosa ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

In questa sezione trovi un articolo per ogni connessione, con informazioni su cosa legge e cosa può inviare.
