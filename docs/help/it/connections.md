---
title: Connessioni
area: connections
summary: Le tue fonti in un unico posto: controlla come funzionano, aggiungine una o scollegala.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## Come funzionano

La scheda **Connessioni** elenca le tue fonti per tipo, con **Accessi** e **Controlli** in fondo. Sul telefono, tocca un tipo per aprirlo e **Connessioni** per tornare indietro. Si apre per prima la categoria con una fonte che richiede il tuo intervento. Ogni fonte è una riga che mostra come funziona (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa è arrivato di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Una sincronizzazione non riuscita, recuperata da quella successiva, appare in grigio. Viene segnalato come problema solo l’ultimo tentativo, se non è riuscito, insieme all’orario del prossimo tentativo.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra una lettura normale e l’altra. Può leggere più spesso quando ha più contenuti da importare, poi torna al ritmo abituale se diverse letture non trovano niente di nuovo.

I conteggi mostrano tutto quello che ha importato, compresa la [cronologia](history.md), cosa è arrivato nelle ultime 24 ore e cosa non è ancora stato controllato. Per un calendario si contano gli eventi.

Ogni fonte prende il nome dal suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, uno spazio di lavoro Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome compare prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se non è già indicato nel nome. Se due fonti dello stesso tipo hanno lo stesso nome, viene indicato anche ciò che le distingue, per esempio Slack o X, oppure l’indirizzo dello spazio di lavoro.

Ogni fonte spiega inoltre in una riga cosa importa e, se può eseguire azioni, che lo farà solo dopo che avrai premuto **Invia** o dato l’approvazione.

## Aggiungere una fonte

Apri un tipo (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Altro**) e scegli una fonte in **Aggiungine un altro**, oppure sotto l’elenco se non hai ancora collegato nessuna fonte. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server legge le riunioni, quindi si trova sotto Calendario.

Ogni tipo mostra solo le fonti che gli appartengono. Su una Machine ospitata, **Email** include anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni tipo trovi **Ti manca una fonte? Chiedila.** Quando apri il modulo di una fonte, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** appare in cima a **Connessioni** quando la tua Machine rileva un motivo per suggerire una fonte. Il motivo è indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. Questi dati vengono conteggiati sulla tua Machine e non escono da lì. Una fonte già connessa non viene mai suggerita.

Microsoft Teams compare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per le note delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegarne una collega anche l’altra.

Se hai già collegato una fonte, nell’elenco trovi il suo account. Selezionala per aggiungerne un’altra: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, scegli **Lavoro** e la relativa azienda oppure **Personale**, poi premi **Collega**. Per email e calendari la scelta viene richiesta solo se l’indirizzo non la rende chiara. Per siti come LinkedIn o X, si apre la pagina di accesso nel browser della tua Machine e la procedura continua automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire; per le chat di Telegram e Signal, invece, un codice QR da scansionare.

**Annulla** interrompe l’aggiunta. Se hai chiuso prima di completarla, riapri **Connessioni** da qualsiasi dispositivo: la procedura riprenderà dallo stesso passaggio. Una volta connessa, la tua Machine inizierà subito a leggerla e mostrerà come procede la prima sincronizzazione.

Su una Machine ospitata, gli accessi necessari per le fonti vengono effettuati direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Scegli **Lavoro** o **Personale** e premi il pulsante di accesso, per esempio **Accedi con Google**. Tornerai al modulo, che mostrerà l’esito. Anche per GitHub, WhatsApp, Codex, le chat di Telegram e il tuo telefono Android, il codice viene mostrato qui.

Sul tuo computer, le stesse fonti richiedono l’accesso dopo che la tua Machine è stata abbinata al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, per esempio la tua app o una chiave.

**Riconnetti**, sulla fonte o in **Serve il tuo intervento**, apre lo stesso modulo. Sul tuo computer, `assistant connect` fa la stessa cosa da un terminale.

## Lavoro o personale

Ogni fonte è di lavoro, per un’azienda che indichi, oppure personale. Puoi cambiare questa impostazione in **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Dedotto** indica che la tua Machine ha fatto una scelta in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi.

Per le email e i calendari Google e Microsoft, la scelta dipende dall’indirizzo quando è chiaro: un servizio di posta come Gmail o Outlook.com è Personale, il dominio della tua azienda è Lavoro. Altrimenti ti viene chiesto una volta, subito dopo l’accesso. **Cambia** ti permette di scegliere. Se in seguito le email indicano l’altra opzione, l’attività **Sfrutta al meglio The Machine** ti chiederà una volta se vuoi cambiarla.

## Funzionalità

Una fonte può importare contenuti, che diventano attività, eseguire azioni per le tue attività, come leggere un documento o inviare, rispondere o modificare qualcosa dopo la tua approvazione, oppure fare entrambe le cose. In **Dettagli** trovi un interruttore per ogni funzionalità, con le parole specifiche della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**.
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggi pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere le segnalazioni** e **Aggiungere e aggiornare segnalazioni previa approvazione**.
- Todoist, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Uno degli interruttori è sempre attivo: per interrompere entrambe le funzionalità, scollega la fonte. Chat, app per attività e Obsidian hanno solo il secondo interruttore: i contenuti che importano vengono sempre importati.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, prepara bozze o modifica mai nulla usando quella fonte. Per Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, seleziona **Dettagli**, poi **Disconnetti**. La fonte smette di essere letta, ma i contenuti già importati restano. Su una Machine ospitata, per le fonti il cui accesso è gestito dalla pagina di configurazione (Google, Microsoft, Google Meet, Slack, Zoom, Stripe e Salesforce) appare **Disconnetti ↗**, che apre la pagina di configurazione.

**Disconnesso di recente** mostra gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni, con la data. Finché il servizio non conferma la rimozione, viene indicato come In sospeso e la richiesta continua a essere inviata. Un account Google appare una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni account compare sotto il proprio tipo: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. L’account comparirà in **Accessi** e, se il sito disconnette la tua Machine, potrai accedere di nuovo con un tocco. Le password restano cifrate sulla tua Machine. **Dimentica** rimuove un account.

Un sito può avere diversi account, per esempio **Lavoro** e **Personale**. **Salva come** propone il tipo di attività, mentre **Altro nome…** ti permette di scegliere un nome. Un’attività usa l’account più adatto. Se non è chiaro quale scegliere, una finestra di dialogo te lo chiede una volta e ricorda la scelta per quell’attività.

**Accessi** mostra ogni sito una sola volta, con gli account elencati sotto: il nome utente e un menu che ne indica il tipo. Puoi cambiarlo quando vuoi. Gli accessi salvati prima che fossero disponibili gli account mostrano **Lavoro o personale?** finché non ne scegli uno. Se cambi il tipo, l’attività che usava quell’accesso ti chiederà di sceglierlo di nuovo.

**Importa** importa gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come succede con **Fallo** per un’attività. Accedi alla pagina e la tua Machine continua con l’esportazione. Una riga indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link automaticamente quando l’email arriva a una casella collegata entro 10 minuti. In caso contrario, ti chiede di confermare ed esportare di nuovo. Sul telefono, la visualizzazione si ingrandisce nel punto in cui devi digitare. Se la pagina è diversa da quella prevista, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine recupera il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password ha già effettuato l’accesso sulla tua Machine, importa i dati direttamente da lì (lo stesso vale per `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al gestore di password per te, non digita né legge la password principale e non mostra la pagina all’assistente: inserisci tu la password direttamente nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile o per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti importati: i controlli recenti e cosa ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo in questa sezione, con informazioni su cosa legge e cosa può inviare.
