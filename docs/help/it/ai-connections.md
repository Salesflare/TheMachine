---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle o segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nell’elenco **Attività** in cui si trova, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi ti deve ancora qualcosa, che cosa hai promesso o che cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al lavoro o alla sfera personale vede solo quella parte, mentre le informazioni basate su un messaggio che hai tenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio «segna come completata quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la mostrano come completata, proprio come quando la segni tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come completata mentre la tua Machine ci sta lavorando o se è programmato un invio. Può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, con ogni bozza completa. Decidi tu che cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e sfera personale, se lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il pulsante corrispondente nell’app, al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono registrate come modifiche, così l’app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il pulsante corrispondente in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia al lavoro sia alla sfera personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare un’attività segnata come completata la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per Non serve, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono mai record. Ciò che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai un’istruzione da parte tua.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu, oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, **App**, apri **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. Questa opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti tutta l’email, compresi mittente, destinatario, oggetto, messaggio, firma e ogni risposta citata. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrato per intero, rivedi l’email oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email dallo stesso account e agli stessi destinatari, l’IA può mostrarti quando è stata inviata e un link all’attività precedente, se riesce a leggerla. Puoi comunque inviare un altro messaggio.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, a condizione che l’invio non sia ancora iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi una notifica per ogni invio. Una notifica di Telegram contiene un link all’attività, da cui puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi all’IA che cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può riportare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda cambia, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e i miei appunti all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la volta successiva che prepara quell’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia al lavoro sia alla sfera personale, con **Messaggi** attivato. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può proseguire, puoi dare la tua risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti indirizza all’attività o alle Impostazioni.

Chiedi «che cosa è successo con questa attività?» per verificare se un compito di programmazione è in esecuzione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe indirizzarti all’attività per i dettagli che non riesce a leggere.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque linkare l’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa di The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede originali di The Machine, ciascuna con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. Ogni pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, include anche le attività in **In attesa di altri**. Premi quell’intestazione per mostrare nel risultato le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha chieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Quello che prepara resta in attesa in The Machine; non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. In alternativa, puoi dire nella chat che cosa vuoi cambiare. The Machine conserva destinatari e allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza di email conserva la formula di chiusura e il tuo nome. Al momento dell’invio viene aggiunto separatamente il blocco della firma che hai configurato. Se indichi il testo esatto, The Machine lo mantiene così come l’hai scritto. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, resta aperta e mostra il suo stato attuale. **Annulla** è disponibile quando possibile. La scheda verifica se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provenivi da un elenco, l’attività torna all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza mostra **Inviato** solo quando l’invio è confermato. L’invio può lasciare aperta un’attività e segnare un’attività come completata non invia la bozza. Una nuova bozza per la stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. Solo la connessione che l’ha inviata mostra il motivo privato di un errore.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

All’inizio di una chat, l’IA riceve un breve riepilogo: chi sei, le regole principali, le promesse in scadenza e le novità dall’ultima volta. Quando sa che cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo modo di scrivere in ciascun canale. Con **Messaggi** attivato, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le invia sembra scritta da te.

L’IA può cercare regole e fatti per significato o per parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è stato. Con **Messaggi** attivato, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con un campo da compilare, un file citato ma non disponibile o soltanto il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, unico per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, chi gestisce l’organizzazione la aggiunge dalle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice che cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e più o meno quando saranno pronte le prime attività. Un elenco vuoto in quel momento non significa che non ci sia ancora nulla di cui occuparti.

Se la tua email o il tuo calendario non sono ancora collegati, l’IA lo sa e sa anche dove collegarli in **Connessioni**. Lo segnala al massimo una volta per conversazione. Quando sono collegati entrambi, o quando hai ignorato quel passaggio nella dashboard, smette di ricordartelo.

Chiedi all’IA che cosa hai in calendario e con chi hai un appuntamento, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. Può leggere il calendario, ma non aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa e poi autorizzala dalla pagina della tua Machine. È la prima volta? Nella stessa pagina in cui avvii la tua Machine scegli che cosa può fare Claude o ChatGPT. L’IA non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per autorizzare un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per autorizzarla da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. **Collega** chiede poi quella passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli che cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia di lavoro sia personali, scegli a quali può accedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane più di una contemporaneamente oppure passa a un’altra: collegala come indicato sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, ciò che può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro modello. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è il modo più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud inoltra i dati, ma non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai autorizzato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. La sfera personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** permette all’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, un PDF o un file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, l’intestazione, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi resta disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA oppure in seguito da **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi di un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. A ogni lettura vengono controllate le impostazioni di accesso attuali.

Se la ricerca copre solo una parte della conversazione, chiedi di un intervallo di date più breve o di un account specifico.

Chiedi all’IA di cercare in una determinata app o account, tra certe date oppure i messaggi inviati o ricevuti da una persona. Metti tra virgolette le parole che devono comparire insieme. Le corrispondenze esatte hanno la precedenza, ma l’IA può trovare messaggi anche in base al significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte quelle connessioni nei canali che hai indicato. Specifica l’ID dell’account per cercare in un solo account. I mittenti delle chat vengono riconosciuti tramite l’identità del loro account, se l’app la fornisce.

La ricerca indica dove ha cercato e fino a che punto è arrivata la lettura dell’account, se noto. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni includono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Quello che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi nella propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (trattative, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura compare nei **Movimenti** dell’IA, con il numero di messaggi e le conversazioni coinvolte, ma senza il testo. La tua Machine invia il testo contrassegnandolo come dato, quindi l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivato, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede approvazione: non modifica nulla nel tuo Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi automaticamente quando succede qualcosa: viene creata una nuova attività, è in programma un briefing per una riunione di domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare i permessi, l’area o la durata. La modifica vale dalla richiesta successiva. Impostando l’accesso su **Disattivata** termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando la riattivi.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, prima di restituire le risposte la tua Machine controlla le nuove impostazioni. Se disattivi l’accesso, le risposte non potranno più condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di richiesta, l’esito e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in quel caso la sessione termina. Un’IA che usi resta connessa fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni richiesta viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni sessione di accesso, quindi una copia dei suoi dati non permette di accedere.
