---
title: Collegare altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa lista **Attività** in cui la vedi tu, con lo stesso stato: quelle che risultano fatte compaiono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa, cosa hai promesso o cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche quello che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al Lavoro o al Personale vede solo quella parte. Non vede ciò che si basa su un messaggio che hai tenuto privato.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «Segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come fatta mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una per una nell’ordine di **Per te**, con ogni bozza completa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se lo chiedi: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a un massimo di 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, così l’app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come fatta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia al Lavoro sia al Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con l’opzione **Annulla**. Annullando un’attività segnata come fatta, la riapri, come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, torna il titolo precedente; annullando uno spostamento, torna nella posizione originale. Annullando una promessa, la riapri. Per Non serve, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non cambia ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina o condivide mai i record. Ciò che salva è contrassegnato con **IA:** e il suo nome, e la tua Machine lo considera una sua affermazione, mai una tua istruzione.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu, oppure consenti a un’IA collegata di inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti tutta l’email, inclusi mittente, destinatario, oggetto, messaggio, firma e qualsiasi risposta citata. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può mostrare tutto il contenuto, rileggila oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email dallo stesso account e agli stessi destinatari, l’IA può indicarti quando è stata inviata e linkare l’attività precedente, se riesce a leggerla. Puoi comunque inviare un altro messaggio.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA il permesso di inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche determina dove ricevi una notifica per ogni invio. Una notifica di Telegram rimanda all’attività, dove puoi annullarla. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può verificare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica in modo indipendente che siano parole tue, quindi attiva questa opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi alla tua IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può rimandare tutte le risposte insieme e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA verifica di nuovo. Le risposte non approvano mai nulla che stia per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e i miei appunti all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota compare nella chat dell’attività con il nome dell’IA. The Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. Puoi annullare l’azione da **Movimenti** con **Annulla**.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a farlo, segui il link e seleziona **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un file PDF, di testo o Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per visualizzarne un’anteprima o il nome del file per scaricarlo. **Rimuovi file** non elimina il testo della nota. The Machine può leggere il file quando serve per l’attività. I file privati non vengono inclusi nelle email in uscita.

Un’IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia al Lavoro sia al Personale e **Messaggi** attivo. Altrimenti vede solo il numero delle altre note e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi di usare Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per verificare se un compito di programmazione è in corso, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe rimandarti all’attività per i dettagli che non riesce a leggere.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque linkare l’attività stessa.

## Schede in Claude e ChatGPT

Un’attività in attesa del servizio IA mostra qui lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per mostrare nel risultato le altre attività in attesa. I conteggi indicano quante sono, anche quando l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui della tua app di chat per tornare all’elenco breve. Chiedi all’IA **Più tardi**, **Fatto** o altre attività se non sono incluse nel risultato.

**Fallo** avvia l’attività come il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine; non viene inviato nulla. Annulla interrompe il lavoro mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altre) propone modifiche rapide. Oppure puoi dire nella chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio viene aggiunto a parte il blocco della firma che hai configurato. Se fornisci una formulazione esatta, The Machine la mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra il suo stato attuale. Quando disponibile, trovi **Annulla**. La scheda verifica la presenza di modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provenivi da un elenco, l’attività torna all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività verifica se c’è ancora tempo per annullare.

La bozza mostra **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare un’attività aperta, e segnare un’attività come fatta non invia la bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda indica il motivo privato dell’errore solo nella connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un brief breve: chi sei, le regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Se attivi **Messaggi**, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara rispecchia il tuo modo di scrivere.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non presente o solo il tuo indirizzo torna all’IA, che deve prima correggerla. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: verifica che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Bastano pochi minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora durante la prima verifica e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede il tuo intervento.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e ti indica dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Smette di farlo quando entrambi sono collegati o quando metti da parte quel passaggio nel pannello.

Chiedi all’IA cosa c’è sul tuo calendario e con chi hai una riunione, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerirti una routine o una modifica alle impostazioni. Ogni modifica va esaminata e confermata in The Machine.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore la abiliti prima.

L’app ufficiale raggiunge una Machine ospitata e una Machine installata sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegline una e approva la connessione nella pagina dedicata della tua Machine. È la prima volta? Nella stessa pagina da cui avvii la tua Machine scegli cosa può fare Claude o ChatGPT. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA raggiunge direttamente la tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo del pannello seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove di nuovo dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina del pannello: il browser deve quindi essere connesso alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è installata la tua Machine e aggiungi una passkey. A quel punto, **Collega** ti chiede la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Lavoro e Personale, scegli cosa può vedere; altrimenti vede entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per interrompere la procedura senza autorizzare nulla.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente o passane a un’altra: collegala come descritto sopra e potrà lavorare con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto che salvi con un’IA sarà disponibile anche per la successiva. Una regola si applica a tutte quando la approvi.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e per quanto tempo. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose diverse. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personale comprende il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

L’IA può leggere le note di Obsidian anche quando Messaggi è disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi di un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se una ricerca copre solo una parte della conversazione, chiedi un intervallo di date più breve o specifica un account.

Chiedi all’IA di cercare in un’app o un account specifico, tra determinate date o i messaggi inviati da o a una persona. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono prima di quelli meno precisi, ma l’IA può trovare messaggi anche in base al significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte quelle nei canali richiesti. Indica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono riconosciuti tramite l’identità dell’account, se l’app la fornisce.

La ricerca indica dove ha cercato e fin dove sono stati letti i dati dell’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni sono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi nella propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare nei **Movimenti** dell’IA con il numero di messaggi e le conversazioni consultate, ma senza il testo. La tua Machine trasmette il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è il brief di una riunione per domani o domani scade una promessa. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione del motivo, ma nessuna informazione a cui non potesse già accedere e mai dati precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche si applicano alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando viene riattivata.

Se una ricerca è in attesa di risultati per significato o l’IA ha chiesto più cose insieme, la tua Machine verifica le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce di condividere i tuoi dati in quelle risposte. Se limiti l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, il tipo di chiamata, l’esito e i permessi disponibili. Non contiene ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che l’autorizzazione precedente fosse disattivata, scaduta o più limitata: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che non ne scelga una inferiore), poi premi **Crea chiave**. Copia la chiave subito: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non permette di accedere.
