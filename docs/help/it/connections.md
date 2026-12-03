---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come funzionano, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## Come vanno

La scheda **Connessioni** mostra le tue fonti, suddivise per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga che mostra il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e i dati ricevuti di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Se una sincronizzazione non è riuscita ma una successiva ha recuperato i dati, l’errore appare in grigio. Viene indicato come problema solo l’ultimo tentativo non riuscito, insieme a quando verrà fatto il prossimo.

I conteggi mostrano tutto ciò che la fonte ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per un calendario, viene conteggiato il numero di eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche un dettaglio per distinguerle, come il nome di Slack o X oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche in una riga cosa importa e, se può eseguire azioni, che lo farà solo dopo che avrai premuto **Invia** o dato l’OK.

## Aggiungi una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e codice**, **Altro**) e scegli una fonte in **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi un’opzione generica: **Altra email** in Email, **Link del calendario (ICS)** e **Altro calendario** in Calendario. Exchange Server importa le riunioni, quindi si trova in Calendario.

Ogni tipo mostra solo le fonti pertinenti. Su una Machine ospitata, in **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, sono visibili solo il modulo e **Indietro**.

Quando la tua Machine rileva un motivo per aggiungere una fonte, in cima a **Connessioni** appare la sezione **Suggerito per te**, con una breve spiegazione: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi conteggi vengono calcolati sulla tua Machine e non vengono inviati altrove. Una fonte già connessa non viene mai suggerita.

Microsoft Teams appare in due punti: in **Chat** per le chat e in **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe le opzioni usano lo stesso accesso Microsoft, quindi se ne colleghi una, si collega anche l’altra.

L’elenco indica se una fonte è già collegata e mostra il suo account. Selezionala per aggiungerne un’altra: il modulo lo specifica e include un link a quella già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** e il nome dell’azienda oppure **Personale** (per email e calendari, la scelta viene chiesta solo se non è chiara dall’indirizzo), quindi premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; Telegram e Signal mostrano un codice QR da scansionare.

Premi **Annulla** per interrompere l’aggiunta. Se hai chiuso prima di completarla, riapri **Connessioni** da qualsiasi dispositivo: la procedura riprenderà dal passaggio in cui ti eri fermato. Una volta collegata, la tua Machine inizia subito a leggere la fonte e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, le fonti che richiedono un proprio accesso si collegano direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostrerà l’esito. Qui trovi anche i codici per GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android.

Sul tuo computer, queste stesse fonti permettono di accedere dopo che la tua Machine è stata abbinata al tuo account. La prima volta, premi **Abbina questa Machine**. Alcune fonti offrono anche un altro metodo, come un’app personale o una chiave.

Premendo **Riconnetti** sulla fonte o in **Serve il tuo intervento**, si apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavorativa, per un’azienda che indichi, o personale. Puoi modificarla in **Dettagli**. **Indovinato** indica che la tua Machine ha dedotto la categoria dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per email e calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiara: un provider di email come Gmail o Outlook.com indica un account personale, il dominio della tua azienda indica un account di lavoro. In caso contrario, ti viene chiesto una volta sola, subito dopo l’accesso. **Cambia** ti permette di impostare la categoria. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare segnali, che diventano attività, eseguire azioni per le tue attività (leggere un documento oppure inviare, rispondere o modificare qualcosa dopo la tua conferma) o fare entrambe le cose. Se fa entrambe le cose, in **Dettagli** trovi un interruttore per ciascuna: **Raccoglie segnali** e **Può fare cose**. Uno dei due deve restare attivo. Per disattivarli entrambi, disconnetti la fonte. Per una chat è disponibile solo **Può fare cose**.

Se disattivi **Raccoglie segnali**, la fonte non viene sincronizzata. Se disattivi **Può fare cose**, la tua Machine non legge, non crea bozze e non modifica nulla usando quella fonte.

## Rimuovi una fonte

Apri la fonte, seleziona **Dettagli**, poi **Disconnetti**. La fonte smette di essere letta. I dati già importati restano. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) appare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la disconnessione, viene mostrato lo stato In attesa e la procedura continua a riprovare. Un account Google appare una sola volta, anche se Google Meet o Docs avevano un accesso separato. Ogni account appare nel proprio gruppo: un account Google o Microsoft in **Email**, Slack in **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** al momento dell’accesso. L’elenco **Accessi** mostrerà il sito e, se il sito disconnette la tua Machine, potrai accedere di nuovo con un tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** seleziona inizialmente la categoria dell’attività; con **Altro nome…** puoi scegliere un nome personalizzato. Un’attività accede con l’account corrispondente. Se non è chiaro quale usare, la finestra di dialogo te lo chiede una volta e ricorda la scelta per quell’attività.

**Accessi** mostra ogni sito una sola volta, con i relativi account elencati sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento dal menu. Gli accessi salvati prima che fossero disponibili più account mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria di un accesso, un’attività che lo usava effettuerà di nuovo la scelta.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando avvii **Fallo** per un’attività. Accedi alla pagina e la tua Machine procederà con l’esportazione. Una riga indica cosa resta da fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link automaticamente se l’email arriva in una casella collegata entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la schermata si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa da quella prevista, vengono mostrati i passaggi per completare l’operazione manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è già connesso alla tua Machine, gli accessi vengono importati da lì (vale anche per `lpass` di LastPass).
- **Da un file esportato**: importa un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password per te, non inserisce né legge mai la password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e i risultati di ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha una pagina dedicata in questa sezione, con informazioni su cosa legge e cosa può inviare.
