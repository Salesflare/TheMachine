---
title: Connessioni
area: connections
summary: Tutte le tue fonti in un unico posto: controlla come vanno, aggiungine una o disconnettila.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## Il loro stato

La scheda **Connessioni** elenca le tue fonti per categoria, con **Accessi** e **Controlli** sotto una linea. Sul telefono, tocca una categoria per aprirla e **Connessioni** per tornare indietro. Si apre per prima la categoria che contiene una fonte che richiede il tuo intervento. Ogni fonte occupa una riga: mostra il suo stato (Connessa, In attesa della prima sincronizzazione, Riconnessione automatica o Serve il tuo aiuto) e cosa ha ricevuto di recente. Tocca la riga per aprire la scheda della fonte e **Dettagli**.

Una sincronizzazione non riuscita, a cui una successiva ha rimediato, viene mostrata in grigio. Solo un errore che è ancora il più recente viene segnalato come problema, con l’ora del prossimo tentativo.

Quando una fonte ti chiede di accedere di nuovo, la tua Machine ti avvisa una volta, durante il tuo orario di lavoro: «Gmail (sam@acme.com) richiede un nuovo accesso. Non arrivano nuove email da mar 22 dic alle 14:10». Aprilo per arrivare a **Riconnetti**. Se dopo 3 giorni è ancora in attesa, ricevi un promemoria. Gmail e Google Calendar condividono l’accesso, quindi ricevi un solo messaggio.

Se il problema non dipende da te, per esempio se un servizio non è disponibile o c’è un limite, la tua Machine riprova automaticamente. Dopo un giorno, te lo segnala con una riga in **Serve il tuo intervento**. Una fonte da cui non è arrivato nulla negli ultimi 60 giorni, o che hai messo in pausa, compare solo qui.

Un connettore creato dalla tua Machine aspetta almeno un minuto tra le normali letture. Può leggere più spesso se ha più contenuti da acquisire, poi torna al ritmo abituale se diverse letture non trovano nulla di nuovo. Se il codice smette di funzionare, per esempio dopo un aggiornamento, si ferma solo quel connettore. La sua scheda mostra **Il codice va aggiornato**: chiedi a The Machine in chat di sistemarlo e riprenderà a leggere automaticamente.

I conteggi mostrano tutto ciò che ha acquisito, compresa la [cronologia](history.md), cosa è arrivato nelle ultime 24 ore e cosa non è ancora stato controllato. Un calendario conta i suoi eventi.

Ogni fonte prende il nome del suo account, come lo chiama il servizio: il tuo indirizzo, un profilo X, un workspace Slack o la persona a cui appartiene l’account Signal o Telegram. Sotto il nome trovi prima **Lavoro** o **Personale**, poi l’indirizzo o il nome utente, se il nome non li include già. Se due fonti della stessa categoria hanno lo stesso nome, viene indicato anche cosa le distingue, per esempio Slack o X, oppure l’indirizzo del workspace.

Ogni fonte indica anche in una riga cosa acquisisce e, se può eseguire azioni, che lo farà solo dopo che premi **Invia** o dai l’approvazione.

## Aggiungere una fonte

Apri una categoria (**Email**, **Calendario**, **Chat**, **Riunioni**, **Documenti e file**, **Clienti**, **Progetti e attività**, **Codice**, **Statistiche**, **Altro**) e scegli una fonte sotto **Aggiungine un altro**, oppure sotto l’elenco se non ne hai ancora collegate. In fondo trovi le opzioni generiche: **Altra email** sotto Email, **Link del calendario (ICS)** e **Altro calendario** sotto Calendario. Exchange Server acquisisce le riunioni, quindi si trova sotto Calendario.

Ogni categoria mostra solo le fonti corrispondenti. Su una Machine ospitata, in **Email** trovi anche **Collega Google**, **Collega Microsoft** e **Collega un’altra email**. In fondo a ogni categoria trovi **Ti manca una fonte? Chiedila.** Quando il modulo di una fonte è aperto, vengono mostrati solo il modulo e **Indietro**.

**Suggerito per te** appare in cima a **Connessioni** quando la tua Machine rileva un motivo per consigliarti una fonte. Il motivo è indicato in una riga: email da Stripe, riunioni Zoom nel calendario, messaggi con link a Google Docs o una configurazione non completata. La fonte resta anche nel suo gruppo, contrassegnata come **Suggerito**. La tua Machine conteggia questi dati al suo interno, senza inviare nulla all’esterno. Una fonte già collegata non viene mai suggerita.

Microsoft Teams appare due volte: sotto **Chat** per le chat e sotto **Riunioni** come **Riunioni Teams** per gli appunti delle riunioni. Entrambe usano lo stesso accesso Microsoft, quindi collegandone una colleghi anche l’altra.

Nell’elenco, le fonti che hai già collegato sono indicate insieme al relativo account. Selezionane una per aggiungerne un’altra: il modulo lo specifica e include un link a quella che hai già.

Inserisci i dati richiesti, come una chiave o un indirizzo, seleziona **Lavoro** con il nome dell’azienda oppure **Personale** (per email e calendari, la scelta viene chiesta solo se non è chiara dall’indirizzo), poi premi **Collega**. Per siti come LinkedIn o X, si apre la schermata di accesso nel browser della tua Machine e la configurazione prosegue automaticamente dopo l’accesso. GitHub, WhatsApp e Codex mostrano un codice da inserire, mentre Telegram e Signal mostrano un codice QR da scansionare.

Se l’accesso a LinkedIn si blocca, scegli **Usa il browser della tua Machine** per riprendere da dove eri rimasto.

**Annulla** interrompe la procedura. Se l’hai chiusa prima di completarla, riapri **Connessioni** da qualsiasi dispositivo: riprenderai dallo stesso passaggio. Una volta collegata, la tua Machine inizia subito a leggerla e mostra lo stato della prima sincronizzazione.

Su una Machine ospitata, le fonti con un proprio accesso lo effettuano direttamente qui: Google, Microsoft (Outlook, OneDrive e Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce e Trello.

Premi il pulsante di accesso, per esempio **Accedi con Google**. L’indirizzo o il workspace con cui accedi determina se si tratta di **Lavoro** o **Personale**. Il modulo ti dice quale dei due, con **Cambia** accanto.

Se l’accesso non indica a chi appartiene, come per WhatsApp o GitHub, scegli **Lavoro**, con il nome della tua azienda, oppure **Personale**. WhatsApp parte da **Personale**. Se l’accesso non va a buon fine, **Riprova** mantiene la tua scelta e accede allo stesso account.

Dopo l’accesso, questo modulo ne mostra l’esito. Qui trovi anche il codice di GitHub, WhatsApp, Codex, delle chat di Telegram e del tuo telefono Android.

Se LinkedIn o X è ancora in attesa che tu acceda, l’altra connessione continua a mostrare il proprio codice o esito. Premi **Indietro** nel modulo per riprendere l’accesso in attesa. Se provi ad aggiungere un’altra fonte che esegue la configurazione sulla tua Machine, ti verrà chiesto di completare o interrompere quella in attesa.

Sul tuo computer, le stesse fonti consentono di accedere una volta associata la tua Machine al tuo account: la prima volta premi **Abbina questa Machine**. Alcune offrono anche un altro metodo, per esempio una tua app o una chiave.

**Riconnetti** sulla scheda di una fonte apre lo stesso modulo. Lo stesso vale per **Riconnetti** e **Completalo** in **Serve il tuo intervento**. Sul tuo computer, `assistant connect` permette di fare la stessa cosa dal terminale.

## Lavoro o personale

Ogni fonte è classificata come lavoro (per un’azienda che indichi) o personale. Puoi cambiare la categoria in **Dettagli**: il menu elenca le tue aziende, **Personale** e **Lavoro, un’altra azienda…**. **Indovinato** significa che la tua Machine ha scelto la categoria in base all’indirizzo. Le attività di lavoro aspettano i tuoi giorni lavorativi. In una Fleet di lavoro, il tuo team vede il [lavoro sui clienti che condividi](team-graph.md). Le attività personali restano tue.

Per le email e i calendari Google e Microsoft, la categoria viene ricavata dall’indirizzo quando è chiaro: un provider di posta come Gmail o Outlook.com indica **Personale**, il dominio del tuo team indica **Lavoro**. Un indirizzo che include il nome di un’azienda che hai già collegato per lavoro, come acme.io accanto ad acme.com, viene associato a quell’azienda.

Negli altri casi, la scelta ti viene chiesta una volta, subito dopo l’accesso. **Cambia** permette di impostarla manualmente. Se in seguito le email indicano l’altra categoria, l’attività **Sfrutta al meglio The Machine** ti chiede una volta se vuoi modificarla.

## Funzionalità

Una fonte può acquisire contenuti (che diventano attività), svolgere azioni per le tue attività (leggere un documento, inviare o rispondere a qualcosa, oppure modificarlo dopo la tua approvazione) o fare entrambe le cose. In **Dettagli** trovi un interruttore per ciascuna funzione, descritta con le parole della fonte:

- Email: **Leggere le email** e **Inviare email previa approvazione**.
- Google Calendar: **Leggere gli eventi** e **Aggiungere e modificare eventi previa approvazione**. La seconda opzione funziona solo se l’[accesso consente di apportare modifiche](google-calendar.md#what-it-can-do).
- Chat: **Inviare messaggi previa approvazione**. Intercom: **Inviare risposte previa approvazione**.
- Documenti e Notion: **Leggere commenti e condivisioni** (Notion: **Leggere pagine e commenti**) e **Aprire documenti e apportare modifiche previa approvazione** (Notion: **Aprire pagine e apportare modifiche previa approvazione**).
- Linear: **Leggere i ticket** e **Aggiungere e aggiornare ticket previa approvazione**.
- Todoist, TickTick, Microsoft To Do e Google Tasks: **Aggiungere e chiudere compiti**.
- Obsidian: **Modificare note previa approvazione**.

Uno degli interruttori è sempre attivo. Per interrompere entrambe le funzioni, disconnetti la fonte. Chat, app per le attività e Obsidian hanno solo il secondo interruttore: i contenuti che acquisiscono vengono sempre importati.

Se disattivi il primo interruttore, la fonte non si sincronizza. Se disattivi il secondo, la tua Machine non legge, prepara bozze o modifica mai nulla tramite quella fonte. In Obsidian, **Modificare note previa approvazione** è disattivato finché non lo attivi.

## Rimuovere una fonte

Apri la fonte, **Dettagli**, poi **Disconnetti**. La connessione smette di leggere, ma i dati già acquisiti restano. Ci sono due eccezioni, indicate anche nella finestra: le note di un vault Obsidian vengono eliminate dalla tua Machine, così come la copia delle tue chat di Telegram o Signal conservata dalla tua Machine.

Per eliminare anche quei dati, scegli **Disconnetti ed elimina i suoi dati** oppure, in seguito, **Elimina i dati** sotto **Disconnesso di recente**. Prima viene indicato quanti messaggi e quante attività verranno eliminate. Un’attività presente anche in un’altra connessione, o scritta da te, mantiene il titolo e i file che hai aggiunto. Il testo, la bozza e i risultati vengono eliminati; una bozza che hai modificato o approvato resta.

Le informazioni apprese restano se le hai indicate anche altrove: in un’altra attività, in una chat o in un messaggio che rimane. Se Google Docs è collegato tramite un account Gmail, la connessione si interrompe insieme a quell’account, ma i dati già acquisiti restano finché non scegli **Elimina i dati** anche per Google Docs.

L’account e i contenuti condivisi con una Fleet di lavoro non cambiano. Una copia di sicurezza resta sulla tua Machine per 7 giorni, poi viene eliminata.

I backup precedenti contengono ancora quei dati: se ne ripristini uno, i dati ricompaiono. Verranno rimossi di nuovo dopo il backup notturno successivo. Se colleghi di nuovo l’account, la tua Machine ne legge di nuovo gli ultimi giorni.

Se ci sono molti messaggi, l’operazione può richiedere un’ora. La tua Machine continua a lavorare e riprende dopo un riavvio.

Su una Machine ospitata, la disconnessione richiede uno o due minuti per Google Meet, Google Tasks, Slack, Zoom, Stripe e Salesforce. Per un account Google o Microsoft condiviso da più connessioni, viene mostrato **Disconnetti ↗**, che apre la pagina di configurazione. Per Google Docs, Microsoft OneDrive, Teams e To Do viene mostrato **Rimuovi ↗**, che apre la relativa riga nella pagina di configurazione.

**Disconnesso di recente** elenca le connessioni i cui dati sono ancora qui e gli account Google, Microsoft, Zoom, Slack, Stripe e Salesforce rimossi negli ultimi 30 giorni.

Finché il servizio non conferma, viene mostrato «In attesa» e la tua Machine continua a riprovare. Un account Google compare una sola volta, anche se Google Meet o Docs aveva un accesso separato. Ogni elemento compare nella categoria corrispondente: un account Google o Microsoft sotto **Email**, Slack sotto **Chat**.

## Accessi salvati

Per siti come LinkedIn o X, seleziona **Salva per la prossima volta** quando accedi. Gli account compaiono in **Accessi** e, quando un sito disconnette la tua Machine, basta un tocco per accedere di nuovo. Le password restano crittografate sulla tua Machine. **Dimentica** rimuove un account.

Un sito può avere più account, per esempio **Lavoro** e **Personale**. **Salva come** propone la categoria dell’attività; **Altro nome…** ti permette di usare un nome tuo. Un’attività accede con l’account adatto. Se non è chiaro quale usare, una finestra di dialogo ti chiede di scegliere una volta e ricorda la scelta per quell’attività.

**Accessi** mostra ogni sito una volta, con gli account elencati sotto: il nome utente e un menu con la relativa categoria. Puoi cambiarla in qualsiasi momento. Gli accessi salvati prima che fossero disponibili più account mostrano **Lavoro o personale?** finché non ne scegli una. Se cambi la categoria di un accesso usato da un’attività, l’attività ti chiede di nuovo quale usare.

**Importa** aggiunge gli accessi da un gestore di password. Scegline uno:

- **LastPass**, **Bitwarden** o **Google Password Manager**: la pagina di esportazione si apre nel browser della tua Machine, direttamente nella finestra di dialogo, come quando avvii l’attività con il pulsante Fallo. Accedi e la tua Machine proseguirà con l’esportazione. Una riga ti indica cosa devi fare, per esempio inserire la password principale. LastPass invia un link per confermare l’esportazione: la tua Machine avvia la procedura una volta e apre il link quando l’email arriva a una casella collegata, entro 10 minuti. Altrimenti ti chiede di confermare ed esportare di nuovo. Sul telefono, la schermata si ingrandisce fino al campo in cui devi scrivere. Se la pagina è diversa da quella prevista, vengono mostrate le istruzioni per completare la procedura manualmente. La tua Machine acquisisce il file, lo legge una volta e lo elimina.
- **1Password**: esporta un CSV dall’app 1Password su un computer, poi seleziona il file. Se `op` di 1Password è collegato alla tua Machine, i dati vengono letti direttamente da lì (anche `lpass` di LastPass).
- **Da un file esportato**: un CSV di 1Password, LastPass, Bitwarden o Chrome. Eliminalo quando hai finito.

Poi seleziona gli accessi da conservare. La tua Machine non accede mai al tuo gestore di password, non inserisce né legge la password principale e non mostra la pagina all’assistente: la password la inserisci tu nella pagina.

Un accesso salvato viene usato solo per il suo indirizzo web: lo stesso sito, `https` e la stessa porta. Non viene usato per un indirizzo simile né per un altro sottodominio.

## Controlli

**Controlli** mostra come la tua Machine legge i contenuti ricevuti: i controlli recenti e cosa ha trovato ciascuno. Consulta [Niente attività nuove](reviews-paused.md).

Ogni connessione ha un articolo dedicato in questa sezione, con i contenuti che legge e quelli che può inviare.
