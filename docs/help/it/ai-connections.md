---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle o segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, promesse, brief del team, skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la relativa conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui compare nel tuo elenco **Attività**, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Chiedi informazioni su una persona e l’IA vedrà i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, ad esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo i contenuti di quell’area. Non può vedere ciò che si basa su un messaggio che hai mantenuto privato.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, ad esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stato tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o se è programmato un invio. Può completarne al massimo 20 al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta nell’ordine di **Per te**, con ogni bozza completa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, se lo chiedi, ad esempio: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono contrassegnate come modifiche, così l’app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Work sia a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con l’opzione **Annulla**. Annullare un’attività segnata come completata la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Puoi annullare un’azione Non serve per 5 minuti, come nell’app.

Come nell’app, l’opzione Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina o condivide mai record. Ciò che salva viene contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’informazione fornita dall’IA, mai un’istruzione da parte tua.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Un’attività in attesa del servizio IA mostra qui lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con le opzioni **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: si applicano gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per visualizzare nel risultato eventuali altre attività in attesa. I conteggi indicano quante ce ne sono, anche se l’IA ne ha richieste di meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che prepara ti aspetta in The Machine; non viene inviato nulla. Puoi annullare l’azione per fermarla mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. Oppure puoi dire nella chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Con Annulla ripristini entrambi.

La bozza di email mantiene la formula di chiusura e il tuo nome. Quando invii l’email, viene aggiunto separatamente il blocco della firma che hai configurato. Se specifichi le parole esatte da usare, The Machine le mantiene così come le hai scritte. Dovrai comunque leggere la nuova bozza e premere Invia.

Dopo aver premuto **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, resta aperta e mostra il suo stato attuale. Se disponibile, trovi l’opzione **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per spedire un’email pronta. Se eri arrivato da un elenco, l’attività torna all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza mostra **Inviato** solo quando l’invio è confermato. Un invio può lasciare un’attività aperta e segnare un’attività come completata non invia la relativa bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra un motivo privato dell’errore solo nella connessione che ha effettuato l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine. L’IA non può inviare direttamente.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa le hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Se attivi **Messaggi**, può anche consultare ciò che hai scritto di recente a qualcuno, così le bozze che gli invii rispecchiano il tuo modo di scrivere.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite nella chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti**. Una regola guida il lavoro svolto dalla tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

L’IA può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se attivi **Messaggi**, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. È necessario farlo in entrambi i casi. In un terminale, `assistant pair` esegue la stessa operazione.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine la credenziale di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura quindi da sola il proprio indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nell’elenco di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Nei piani Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove puoi collegarli in **Connessioni**. Ne parla al massimo una volta per conversazione. Quando entrambi sono collegati, o quando rimandi il passaggio dalla dashboard, smette di menzionarli.

Chiedi all’IA cosa hai in calendario e con chi hai un incontro, oppure di’ «leggimi il mio brief» per ascoltare una breve versione del riepilogo mattutino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Esamini e confermi ogni modifica in The Machine.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi apri Claude e caricala da Customize, Skills.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add, poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato l’indirizzo, anche a una Machine installata sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e seleziona OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e poi autorizzala dalla pagina della tua Machine. Se è la prima volta, scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. L’opzione **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, l’autorizzazione di un’IA apre la pagina della tua dashboard, quindi il browser deve essere collegato alla tua rete Tailscale. Per autorizzarla da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la tua Machine e aggiungi una passkey. A quel punto, **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta effettuando la richiesta. Se non riesce a identificarla, mostra la provenienza della richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia Work sia Personal, scegli a quale area può accedere; altrimenti le vedrà entrambe. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per interrompere la procedura senza autorizzare nulla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente o passane a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA, scegli di nuovo il livello di accesso, cosa può vedere, l’opzione **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui si basa la tua Machine sono due cose separate. Le attività in background usano il modello in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano che usa quel modello, le attività in background si interrompono finché non accedi a un altro piano. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste senza mai conservarne il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, è la tua Machine a decidere. Può accedere solo un’IA che hai autorizzato dalla sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale mostrano **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo in base a mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, dell’intestazione, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

L’IA può leggere le tue note Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi dalla pagina in cui colleghi l’IA o più tardi da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o contrassegna nulla.

Chiedi all’IA di cercare in un’app o un account specifico, tra determinate date o i messaggi inviati o ricevuti da una persona. Racchiudi le parole tra virgolette se devono comparire insieme. I risultati esatti vengono mostrati prima di quelli meno precisi, ma l’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte le connessioni nei canali che hai indicato. Specifica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono identificati in base al loro account, se l’app fornisce questa informazione.

La ricerca indica dove ha cercato e, se noto, fino a quando sono stati letti i dati dell’account. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni sono quelle che hai aggiunto a una riunione, quelle create da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Ciò che inserisci in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, né vengono condivise le note di una riunione a cui l’IA non può accedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine fornisce il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con accesso **Lettura e modifica** attendono la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, è previsto un brief per una riunione di domani o domani scade una promessa. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione, ma nulla che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe immediatamente.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere una sola volta ogni IA che si è collegata, con il relativo livello di accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare il livello di accesso, l’area o la durata. La modifica si applica alla chiamata successiva. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso e l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se è in corso una ricerca per trovare risultati in base al significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che queste risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata viene conservata per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, il tipo di chiamata, l’esito e il livello di accesso. Non include nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli il livello di accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni sessione di accesso, quindi una copia dei suoi dati non permette di accedere.
