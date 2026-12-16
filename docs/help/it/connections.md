---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: scopri come va ciascuna, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## Come va

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** in fondo, dopo una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria che contiene una fonte che richiede il tuo intervento. Ogni fonte è una riga: mostra come va (Collegata, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo intervento) e cosa è arrivato di recente. Tocca la fonte per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, a cui una sincronizzazione successiva ha rimediato, viene mostrata in grigio. Solo un errore che è ancora il più recente viene mostrato come problema, con l’ora del prossimo tentativo.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più contenuti da importare, poi torna alla frequenza abituale se diverse letture non trovano nulla di nuovo.

I conteggi mostrano tutto ciò che ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Un calendario conta i suoi eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene indicato anche ciò che le distingue, per esempio Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche in una riga cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi un’opzione generica: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le sue fonti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Non trovi una fonte? Chiedila.** Quando è aperto il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per aggiungere una fonte. Il motivo viene indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte rimane anche nel suo gruppo, contrassegnata come **Suggerito**. Questi conteggi vengono calcolati sulla tua Machine e non ne esce nulla. Una fonte collegata non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegarne una collega anche l’altra.

Se hai già collegato una fonte, nell’elenco viene indicato insieme al relativo account. Selezionala per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, per esempio una chiave o un indirizzo, scegli **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari ti viene chiesto solo se l’indirizzo non lo specifica), poi premi **Collega**. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua da sola dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; le chat Telegram e Signal mostrano un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe l’aggiunta. Hai chiuso prima di finire? Riapri **Connessioni** da qualsiasi dispositivo e riprenderai dallo stesso passaggio. Una volta collegata, la tua Machine inizia subito a leggerla e mostra come procede la prima sincronizzazione.

Su una Machine ospitata, puoi accedere direttamente da qui alle fonti che hanno un accesso dedicato: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai a questo modulo, che mostra l’esito. Anche GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android mostrano qui il codice.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** da quel modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di completare o interrompere quella in attesa.

Sul tuo computer, le stesse fonti consentono l’accesso dopo aver abbinato la tua Machine al tuo account: premi **Abbina questa Machine** la prima volta. Alcune offrono anche un’altra modalità, per esempio tramite la tua app o una chiave.

**Riconnetti**, su una fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa nel terminale.

## Lavoro o personale

Ogni fonte è contrassegnata come lavoro, per un’azienda che indichi, oppure personale. Puoi cambiare l’impostazione in **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Indovinato** indica che la tua Machine ha dedotto l’impostazione dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la tua Machine deduce l’impostazione dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com indica Personale, il dominio del tuo team indica Lavoro. Altrimenti te lo chiede una volta, subito dopo l’accesso. **Cambia** ti permette di impostarla manualmente. Se in seguito le email indicano l’opposto, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Autorizzazioni

Una fonte può importare contenuti (che diventano attività), eseguire azioni per le tue attività (leggere un documento oppure inviare, rispondere o modificare qualcosa dopo la tua approvazione) o fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, con la descrizione specifica della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Un interruttore resta sempre attivo: per interrompere entrambe le attività, disconnetti la fonte. Chat, app per le attività e Obsidian hanno solo il secondo interruttore: importano sempre tutti i contenuti.

Quando il primo interruttore è disattivato, la fonte non si sincronizza. Quando è disattivato il secondo, la tua Machine non legge, prepara bozze o modifica nulla tramite quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, seleziona **Dettagli**, poi **Disconnetti**. Smetterà di leggere. I contenuti già importati restano. Su una Machine ospitata, per una fonte il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la disconnessione, compare lo stato In attesa e la procedura continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un accesso dedicato. Ogni account compare sotto il suo tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Da quel momento, **Accessi** li elenca e, se il sito disconnette la tua Machine, puoi accedere di nuovo con un tocco. Le password restano cifrate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** parte dal contesto dell’attività; con **Altro nome…** puoi assegnare un nome personalizzato. Un’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede di scegliere una volta e ricorda la scelta per quell’attività.

**Accessi** elenca una volta ogni sito, con i relativi account sotto: il nome utente e un menu con il contesto. Puoi cambiarlo in qualsiasi momento dal menu. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Dopo aver cambiato il contesto, un’attività che usava quell’accesso ti chiederà di scegliere di nuovo.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come succede con l’opzione Fallo di un’attività. Accedi lì e la tua Machine avvierà l’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine la avvia una volta e apre il link quando l’email arriva in una casella collegata, entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce sul punto in cui devi digitare. Se la pagina è diversa da quanto previsto, vengono mostrati i passaggi per completare l’operazione manualmente. La tua Machine importa il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password ha effettuato l’accesso sulla tua Machine, importa il file da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti in arrivo: i controlli recenti e ciò che ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i contenuti che legge e ciò che può inviare.
