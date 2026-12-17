---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica** possono aggiungere attività, posticiparle o segnarle come completate, oltre ad apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa lista **Attività** in cui la vedi tu, con lo stesso stato: quelle che sembrano completate sono insieme a quelle completate, non a quelle aperte.

Chiedi chi deve ancora qualcosa a te, cosa hai promesso o cosa si è risolto di recente. Chiedi informazioni su una persona e l’IA vedrà i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, l’IA vede anche quello che la tua Machine ha ricavato dai tuoi messaggi, ad esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo i contenuti di quell’area. Le informazioni basate su messaggi che hai tenuto privati non vengono mostrate.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono completata, proprio come quando la segni completata tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come completata mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può completarne al massimo 20 al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando lo chiedi: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, con un massimo di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** vengono contrassegnate come modifiche, così la tua app IA può chiederti di confermare prima.

L’IA può anche segnare una promessa come completata o come non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando una posticipazione, l’attività torna disponibile; annullando una rinomina, ripristini il titolo precedente; annullando uno spostamento, la riporti dov’era. Annullando una promessa, la riapri. Per **Non serve**, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non può cancellare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide record. Ciò che salva viene contrassegnato con **IA:** e il suo nome, e la tua Machine lo considera un’informazione fornita dall’IA, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai messaggi e non svolge mai al posto tuo il lavoro di un’attività.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, e **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

Nell’elenco breve, **Per te** viene prima. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per mostrare nel risultato le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha richieste di meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui della tua app di chat per tornare all’elenco breve. Se nel risultato non ci sono, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Quello che prepara ti aspetta in The Machine: non viene inviato nulla. **Annulla** interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altro) propone brevi modifiche, oppure puoi dire nella chat cosa vuoi cambiare. The Machine conserva i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza di email conserva la formula di chiusura e il tuo nome. Quando invii il messaggio, viene aggiunta a parte la firma configurata. Se indichi il testo esatto, The Machine lo mantiene così com’è. Dovrai comunque leggere la nuova bozza e premere Invia tu.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, resta aperta e mostra lo stato aggiornato. **Annulla** è disponibile quando possibile. La scheda verifica la presenza di modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per inviare un’email pronta. Se provieni da un elenco, l’attività torna all’elenco. **Annulla** appare quando The Machine conferma il periodo di attesa di 10 secondi. Se la risposta non arriva, l’attività verifica se c’è ancora tempo per annullare.

La bozza mostra **Inviato** solo quando l’invio è confermato. Un invio può lasciare aperta un’attività, e segnare un’attività come completata non invia la bozza. Una nuova bozza della stessa attività ha uno stato distinto. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato dell’errore solo nella connessione da cui è partito l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine. L’IA non può inviare il messaggio.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo dedicato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei vari canali. Con **Messaggi** attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara somiglia a come scrivi tu.

L’IA può cercare regole e fatti in base al significato o alle parole esatte, anche se si tratta di termini brevi o anni.

Con **Lettura e modifica**, può salvare ciò che decidete nella chat. Un fatto viene salvato subito, e in **Movimenti** compare **Annulla**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con campi ancora da compilare, un file citato ma mancante o solo il tuo indirizzo tra i destinatari viene rimandata all’IA per essere corretta. Se un’IA richiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Entrambi i metodi richiedono questo passaggio. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento tramite uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connect. Con i piani Team ed Enterprise, l’account owner deve aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante il primo controllo e quando dovrebbero comparire le prime attività. Se l’elenco è ancora vuoto, non significa che non ci sia già nulla di cui occuparti.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove puoi collegarli, in **Connessioni**. Te lo ricorda al massimo una volta per conversazione. Smette di farlo quando sono collegati entrambi oppure quando rimandi il passaggio dalla dashboard.

Chiedi all’IA cosa c’è nel tuo calendario e con chi hai un incontro, oppure di’ «leggimi il riepilogo» per ascoltare una breve versione del riepilogo del mattino. Può leggere il calendario, ma non aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine dice a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Dai alla connessione il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Dai al server il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella giusta e approva la connessione sulla pagina dedicata della tua Machine. È la prima volta che usi l’app? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare anche l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, approvare un’IA apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è installata la tua Machine e aggiungi una passkey. **Collega** richiederà poi la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Lavoro e Personale, scegli cosa può vedere; altrimenti potrà vedere entrambi. Poi scegli la durata: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta senza concedere l’accesso.

## Cambia o aggiungi un’IA

Puoi cambiare IA. La tua Machine resta la stessa. Puoi usare più IA contemporaneamente o passare a un’altra: collegala seguendo la procedura qui sopra e potrà lavorare con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo il livello di accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il primo riepilogo include gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui funziona la tua Machine sono due cose distinte. Le attività in background usano il modello in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano del modello in uso, le attività in background si interrompono finché non accedi a un altro modello. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti, e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato sulla sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team nella tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, le note delle riunioni e i documenti che conserva la tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o delle slide da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L’IA può leggere le tue note Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. Può solo leggere: non invia, elimina o contrassegna nulla.

L’IA può trovare un messaggio in base al significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle provenienti da Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso, le conversazioni collegate a una bacheca o a un progetto **Solo tu**, le conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), quelle che hai tenuto private e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura appare nei **Movimenti** della connessione con il numero di messaggi e le conversazioni coinvolte, mai con il loro testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel Graph e puoi annullare con **Annulla**.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione del giorno dopo o una promessa scade il giorno dopo. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’attivazione.

L’IA non può comunque inviare nulla e le modifiche appaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’attività si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** da lì. Premi **Cambia** per modificare l’accesso, l’area o la durata. La chiamata successiva userà le nuove impostazioni. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando la riattiverai. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se è in attesa una ricerca per significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci a quelle risposte di condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, il risultato e il livello di accesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se eri già collegato a quell’IA, resta collegata con il nuovo accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in questi casi la sessione di accesso termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo l’impronta digitale di ogni accesso: una copia dei suoi dati non basta per accedere.
