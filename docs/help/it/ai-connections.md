---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con la **Lettura e modifica**, di aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nell’elenco **Attività** in cui compare, con lo stesso stato: quelle che sembrano fatte sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Chiedi informazioni su una persona e l’IA vedrà i fatti, le frasi di riepilogo che hai scritto e le promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione con accesso solo al lavoro o al personale vede soltanto quella parte. Le informazioni basate su un messaggio che hai tenuto privato non vengono mostrate.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Su tua richiesta, può anche segnare come fatta un’attività aperta, per esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come fatta mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e personale, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, al massimo 20 volte al giorno. **Non serve**, **Rinomina** e **Sposta** sono indicate come modifiche, quindi l’app IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione con accesso sia al lavoro sia al personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con l’opzione **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, ripristini il titolo precedente; annullando uno spostamento, la riporti dov’era. Annullando una promessa, la riapri. Puoi annullare l’azione **Non serve** per 5 minuti, come nell’app.

Come nell’app, **Annulla** non ritira ciò che una pagina attività condivisa o la tua Fleet ha già visto. Le IA non uniscono, eliminano o condividono mai record. Quello che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine considera queste informazioni come affermazioni dell’IA, mai come istruzioni tue.

Una bozza resta in attesa della tua approvazione. Premi tu **Invia** oppure autorizza un’IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti l’email per intero, compresi mittente, destinatario, oggetto, messaggio, firma e le eventuali risposte citate. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può mostrartela per intero, rivedila oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email dallo stesso account agli stessi destinatari, l’IA può indicarti quando e aggiungere un link all’attività precedente, se riesce a leggerla. Puoi comunque inviare un’altra email.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, puoi chiedere all’IA di annullarlo oppure usare **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA il permesso di inviare l’email, questa torna a essere una bozza, purché l’invio non sia ancora iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi gli avvisi sui singoli invii. Una notifica di Telegram contiene un link all’attività, da cui puoi annullare l’invio. Puoi attivare gli invii anche se le notifiche sono disattivate. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riportato. Queste restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che seguirà le tue istruzioni.

## Rispondi alle sue domande

Quando per un’attività serve una risposta, chiedi all’IA che cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, l’IA può inviare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA la ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi informazioni o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La tua nota compare nella chat dell’attività con il nome dell’IA. The Machine la leggerà la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’aggiunta.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a inviarlo, segui il suo link e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un PDF, un file di testo o un file Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per vederne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** non elimina il testo della nota. The Machine può leggere il file quando serve per l’attività. I file privati non vengono inclusi nelle email in uscita.

Una connessione IA può leggere le note che ha salvato finché può vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia al lavoro sia al personale e **Messaggi** deve essere attivo. In caso contrario, vede solo quante altre note ci sono e un link all’attività.

Di’ «passa a Codex l’attività di pianificazione» oppure chiedi di passarla a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può proseguire, puoi dare la tua risposta all’IA. Se il compito non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «che cosa è successo con questa attività?» per sapere se un compito di programmazione è in esecuzione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine, ma non vede i log grezzi né gli input degli strumenti. Se non può leggere un dettaglio, potrebbe rimandarti all’attività.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque aprire l’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa che vedi in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede originali di The Machine, con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** su ciascuna e l’opzione **Apri in The Machine**. Ogni pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti**, con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi l’intestazione per visualizzare nel risultato tutte le altre attività in attesa. I conteggi indicano quante sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività di **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Quello che prepara resta in attesa in The Machine, senza inviare nulla. **Annulla** interrompe l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altre) propone modifiche rapide; puoi anche dire in chat che cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. **Annulla** ripristina entrambi.

La bozza di email mantiene la formula di chiusura e il tuo nome. Quando invii l’email, viene aggiunta separatamente la firma configurata. Se indichi il testo esatto, The Machine lo mantiene come l’hai scritto. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, questa resta aperta e mostra lo stato aggiornato. Se disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provenivi da un elenco, torni all’elenco delle attività. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta si perde, l’attività controlla se c’è ancora tempo per annullare.

La bozza mostra **Inviato** solo quando l’invio è confermato. Un invio può lasciare aperta un’attività e segnare un’attività come fatta non invia la bozza. Una nuova bozza della stessa attività ha uno stato distinto. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra un motivo privato dell’errore solo nella connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizi una chat, l’IA riceve un breve briefing: chi sei, le regole principali, le promesse in scadenza e le novità dall’ultima volta. Dopo aver capito cosa hai chiesto, può ricevere un briefing limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo stile di scrittura nei vari canali. Se **Messaggi** è attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara sembra scritta da te.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite in chat. Un fatto viene salvato subito e puoi annullarlo con **Annulla** in **Movimenti**. Una regola guida il lavoro svolto dalla tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo stile di scrittura.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è seguito. Se **Messaggi** è attivo, può chiedere perché un messaggio non ha portato alla creazione di un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con campi da compilare, un file citato ma mancante o solo il tuo indirizzo come destinatario torna all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, te ne viene mostrata una sola.

## Collegane una

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**, nella sezione **Usa The Machine nella tua IA**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale, `https://mcp.themachine.computer/mcp`, valido per tutte le Machine, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità. In un terminale, `assistant pair` esegue la stessa operazione.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento con uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento continua a funzionare anche con gli account che usano la versione 1.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e poi collega The Machine in Connectors. Con i piani Team ed Enterprise, deve aggiungerla un proprietario dalle impostazioni dell’organizzazione.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, assegna il nome The Machine e premi Add connector. Le Chat ti chiederà di accedere.

Con **Aggiungi in Claude** vengono aggiunte anche le skill di The Machine. Indicano a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà che cosa è collegato, quanti messaggi ha letto finora al primo controllo e più o meno quando troverai le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede la tua attenzione.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e può indicarti dove collegarli in **Connessioni**. Ne parla al massimo una volta per conversazione. Quando entrambi sono collegati o rimandi il passaggio dalla dashboard, smette di farlo.

Chiedi all’IA che cosa hai in calendario e con chi hai un incontro, oppure di’ «leggimi il briefing» per ascoltare un breve riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o di inviarti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add. Il connettore personalizzato non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire i server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine e poi approva la connessione dalla pagina della tua Machine. È la prima volta? Scegli tu che cosa Claude o ChatGPT possono fare nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per approvare un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer che ospita la tua Machine e aggiungi una passkey. A quel punto, **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove, ma le IA già collegate restano tali. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli che cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account di lavoro e personali, scegli che cosa può vedere; altrimenti può vedere entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto che salvi da un’IA sarà disponibile anche per la successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, che cosa può vedere, se può usare **Messaggi** e per quanto tempo. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo briefing copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano del modello, il lavoro in background si ferma finché non accedi a un altro modello. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, ma non ne salva il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud inoltra i dati, ma non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo la propria area. Il lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro e il briefing del team della tua Fleet di lavoro. Il personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo tramite mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, le note delle riunioni e i documenti salvati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, indicati come tali.

L’IA può leggere le tue note Obsidian anche con **Messaggi** disattivato. **Messaggi** è disattivato finché non lo attivi nella pagina in cui colleghi l’IA o in seguito in **Impostazioni**, **App**. **Messaggi** consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi e il resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso correnti.

Se una ricerca copre solo una parte della conversazione, chiedi informazioni su un intervallo di date più breve o su un account specifico.

Chiedi all’IA di cercare in un’app o in un account specifico, tra determinate date o i messaggi inviati o ricevuti da qualcuno. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti compaiono prima di quelli meno pertinenti. L’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte quelle connessioni nei canali indicati. Specifica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono identificati tramite il loro account, se l’app fornisce questa informazione.

La ricerca indica dove ha cercato e fino a che punto sono stati letti i dati dell’account, se l’informazione è disponibile. Le notifiche del telefono non vengono incluse nelle ricerche. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche il testo che incolli in **Note** viene considerato una nota. La trascrizione non viene mai inviata, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha considerato sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti**, con il numero di messaggi e le conversazioni, mai il testo. La tua Machine passa il testo indicandolo come dato, così l’IA non dovrebbe seguire istruzioni contenute in un messaggio.

Quando **Messaggi** è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina lo stato precedente.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, il giorno prima di una riunione o alla scadenza di una promessa. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza nuove informazioni rispetto a quelle che poteva già leggere e senza dati precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Da qui puoi attivare o disattivare **Messaggi**. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche vengono applicate alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo dopo che l’avrai riattivata. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha richiesto più cose contemporaneamente, prima di restituire le risposte la tua Machine controlla le nuove impostazioni. Disattivando l’accesso, impedisci che queste risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** la mette in pausa: tutte le sessioni vengono terminate, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Per sempre resta una riga essenziale per chiamata, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, il tipo di chiamata, l’esito e l’accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso la sessione viene terminata. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il programma di caricamento delle chat di programmazione dal plugin Claude accede da una pagina propria, dove puoi scegliere solo per quanto tempo. Non può leggere nulla. Poi premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex di quel computer vengono importate solo come note, visibili solo a te. Puoi usarle per consultarle in seguito, ma non creano né chiudono attività e non vengono considerate promesse.

Se le chat di Claude Code o Codex sono disattivate in The Machine o se hai cancellato una chat lì, quel computer non la invia.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo l’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
