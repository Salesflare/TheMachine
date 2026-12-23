---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: scopri come vanno, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Come vanno

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga: indica come va (connessa, in attesa della prima sincronizzazione, riconnessione automatica o serve il tuo intervento) e cosa è arrivato di recente. Toccala per aprire la scheda e **Dettagli**.

Una sincronizzazione non riuscita, a cui è rimediata una successiva, viene mostrata in grigio. Solo un errore che è ancora il più recente viene segnalato come problema, con l’orario del prossimo tentativo.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso quando ha più dati da importare, poi torna al ritmo abituale se diverse letture non portano niente di nuovo. Se il suo codice smette di funzionare, per esempio dopo un aggiornamento, si blocca solo quel connettore. Nella sua scheda compare **Il codice va aggiornato**: chiedi a The Machine in chat di correggerlo e riprenderà a leggere da solo.

I conteggi mostrano tutto ciò che ha importato, compresa la [cronologia](history.md), ciò che è arrivato nelle ultime 24 ore e ciò che non è ancora stato controllato. Per un calendario viene conteggiato il numero di eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un’area di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome compare prima **Lavoro** o **Personale**, oltre all’indirizzo o al nome utente se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene mostrato anche l’elemento che le distingue, per esempio Slack o X, oppure l’indirizzo dell’area di lavoro.

Ogni fonte indica anche in una riga cosa importa e, se può eseguire azioni, specifica che lo fa solo dopo che premi **Invia** o approvi l’azione.

## Aggiungi una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server importa le riunioni, quindi lo trovi sotto Calendario.

Ogni tipo mostra solo le fonti pertinenti. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**, e in fondo a ogni tipo trovi **Manca una fonte? Chiedila.** Quando è aperto il modulo di una fonte, sono visibili solo il modulo e **Indietro**.

**Suggerito per te** compare in cima a **Connessioni** quando la tua Machine rileva un motivo per aggiungere una fonte. Il motivo viene indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo ed è contrassegnata come **Suggerito**. La tua Machine verifica questi elementi al suo interno: non esce nulla. Una fonte già connessa non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambi usano lo stesso accesso Microsoft, quindi collegandone uno colleghi anche l’altro.

Nell’elenco, le fonti già collegate sono indicate insieme al relativo account. Selezionale per aggiungerne un’altra accanto: il modulo lo specifica e include un link a quella già collegata.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** con l’azienda oppure **Personale** (per email e calendari viene chiesto solo se l’indirizzo non lo indica già) e premi **Collega**. Un sito come LinkedIn o X apre la schermata di accesso nel browser della tua Machine e prosegue da solo dopo che hai effettuato l’accesso. Per GitHub, WhatsApp e Codex viene mostrato un codice da inserire; per le chat Telegram e Signal, un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove ti eri fermato.

**Annulla** interrompe la procedura. Hai chiuso prima di completarla? Riapri **Connessioni** da qualsiasi dispositivo e riprenderai dal passaggio in cui eri rimasto. Una volta collegata, la tua Machine inizia subito a leggerla e mostra l’andamento della prima sincronizzazione.

Su una Machine ospitata, le fonti che richiedono un accesso proprio permettono di accedere qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai al modulo, che mostrerà l’esito. Anche per GitHub, WhatsApp, Codex, le chat Telegram e il tuo telefono Android il codice viene mostrato qui.

Se LinkedIn o X è ancora in attesa del tuo accesso, l’altra connessione continua a mostrare il proprio codice o risultato. Premi **Indietro** da quel modulo per riprendere l’accesso in sospeso. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di completare o interrompere quella in sospeso.

Sul tuo computer, le stesse fonti permettono di accedere dopo che la tua Machine è stata associata al tuo account: premi **Abbina questa Machine** la prima volta. Alcune offrono anche un altro metodo, come la tua app o una chiave.

**Riconnetti** su una fonte apre lo stesso modulo, così come **Riconnetti** e **Completalo** in **Serve il tuo intervento**. Sul tuo computer, `assistant connect` fa lo stesso da un terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro (per un’azienda che indichi) o personale. Puoi modificarla in **Dettagli**: il menu elenca tutte le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotta** significa che la tua Machine l’ha determinata dall’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per email e calendari Google e Microsoft, la categoria viene dedotta dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com indica Personale, il dominio della tua azienda indica Lavoro. Un indirizzo con il nome di un’azienda che hai già collegato per lavoro, come acme.io accanto ad acme.com, viene associato a quell’azienda.

Altrimenti ti viene chiesto una volta, subito dopo aver effettuato l’accesso. **Cambia** ti permette di impostare la categoria. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi cambiarla.

## Autorizzazioni

Una fonte può importare dati, che diventano attività, eseguire azioni per le tue attività (leggere un documento o inviare, rispondere o modificare qualcosa dopo la tua approvazione) oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna autorizzazione, descritto con le parole specifiche della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Una delle autorizzazioni resta sempre attiva: per disattivarle entrambe, disconnetti la fonte. Chat, app di attività e Obsidian hanno solo il secondo interruttore: tutto ciò che importano viene sempre acquisito.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non leggerà, creerà bozze né modificherà nulla al suo interno. In Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovi una fonte

Apri la fonte, poi **Dettagli** e **Disconnetti**. La fonte smette di essere letta. I dati già importati restano. Su una Machine ospitata, la disconnessione di Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce richiede uno o due minuti. Per un account Google o Microsoft condiviso da più connessioni, compare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** elenca gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce che hai rimosso negli ultimi 30 giorni, con la data. Finché il servizio non conferma la disconnessione, compare lo stato In attesa e la procedura continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per accedere a siti come LinkedIn o X, seleziona **Salva per la prossima volta**. Li troverai in **Accessi** e, se un sito disconnette la tua Machine, potrai effettuare di nuovo l’accesso con un tocco. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un accesso.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** parte dalla categoria dell’attività; **Altro nome…** ti permette di assegnargli un nome personalizzato. L’attività accede con l’account più adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede di scegliere una volta e ricorda la scelta per quell’attività.

**Accessi** mostra ogni sito una volta, con i relativi account elencati sotto: il nome utente e un menu con la categoria. Puoi cambiarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Dopo aver cambiato categoria, l’attività che usava un accesso te lo chiederà di nuovo.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: si apre la pagina di esportazione nel browser della tua Machine, direttamente nella finestra di dialogo, come con l’opzione **Fallo** di un’attività. Accedi alla pagina e la tua Machine avvierà l’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link di conferma dell’esportazione via email: la tua Machine avvia l’esportazione una volta e apre il link automaticamente se l’email arriva a una casella collegata entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa da quella prevista, vengono mostrati i passaggi per completare l’operazione manualmente. La tua Machine importa il file, lo legge una volta e lo elimina.
- **1Password**: esporta un file CSV dall’app 1Password su un computer, poi seleziona quel file. Se `op` di 1Password ha già effettuato l’accesso sulla tua Machine, importa i dati direttamente da lì (vale anche per `lpass` di LastPass).
- **Da un file esportato**: un file CSV da 1Password, LastPass, Bitwarden o Chrome. Eliminalo una volta terminata l’operazione.

Seleziona poi gli accessi da conservare. La tua Machine non accede mai al gestore di password al posto tuo, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i dati in arrivo: i controlli recenti e cosa ha rilevato ciascuno. Vedi [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, che spiega cosa legge e cosa può inviare.
