---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica** possono aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui la trovi nell’elenco **Attività**, con lo stesso stato: quelle che risultano fatte sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa è stato risolto di recente. Chiedi di una persona e l’IA vedrà i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, ad esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, ad esempio: «Segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come fatta, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnarla come fatta mentre la tua Machine ci sta lavorando o se è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, se glielo chiedi: «posticipa quella della fattura a lunedì». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere eseguita al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono indicate come modifiche, così l’app IA può chiederti di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere eseguita al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, con l’opzione **Annulla**. Annullare un’attività segnata come fatta la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per l’azione Non serve, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non cambia ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai i record. Ciò che salva è contrassegnato con **IA:** e il suo nome. La tua Machine lo considera una sua affermazione, mai una tua istruzione.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu, oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, **App**, apri **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. È disattivata per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrare o leggere l’email per intero, compresi mittente, destinatario, oggetto, messaggio, firma e qualsiasi risposta citata. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrata per intero, controllala di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email, dallo stesso account e agli stessi destinatari, l’IA può dirti quando è successo e collegarsi all’attività precedente, se riesce a leggerla. Puoi comunque inviare un altro messaggio.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può accodare fino a cinque invii all’ora.

L’opzione **Risultati e domande** in Notifiche controlla dove ricevi gli avvisi per ogni invio. Una notifica di Telegram include un link all’attività, da cui puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riportato. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica in modo indipendente che siano parole tue, quindi attiva questa opzione solo per un’IA di cui ti fidi e che sai essere in grado di seguire le tue istruzioni.

## Aggiungi contesto o passa il lavoro

Di’: «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link compresi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la volta successiva che prepara quell’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. Puoi annullare l’azione con **Annulla** in **Movimenti**.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, deve poter accedere sia a Lavoro sia a Personale e avere **Messaggi** attivato. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’: «passa l’attività di pianificazione a Codex» oppure chiedi Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito pone una domanda e può proseguire, puoi dare la risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti indirizza all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per verificare se un compito di programmazione è in esecuzione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine, ma non vede i log grezzi né gli input degli strumenti. Per i dettagli che non può leggere, potrebbe rimandarti all’attività.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque fornire un link all’attività stessa.

## Schede in Claude e ChatGPT

Quando un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa che vedi in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede di The Machine, con **Fallo**, **Segna come fatto**, **Posticipa**, **Non serve** e **Apri in The Machine**. Ogni pulsante fa ciò che faresti chiedendolo all’IA: si applicano gli stessi limiti e ogni modifica appare in **Movimenti**, con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quel titolo per visualizzare nel risultato tutte le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha chieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non include alcune attività, chiedi all’IA di mostrarti **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. Puoi annullare l’azione per interrompere il lavoro mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altro) propone alcune modifiche rapide. In alternativa, puoi dire in chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza dell’email mantiene la formula di chiusura e il tuo nome. Quando l’email viene inviata, la firma che hai configurato viene aggiunta separatamente. Se indichi il testo esatto, The Machine lo mantiene così come l’hai scritto. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra il suo stato attuale. Quando è disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per inviare una bozza di email pronta. Se provenivi da un elenco, l’attività torna all’elenco. **Annulla** appare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza indica **Inviato** solo quando l’invio è confermato. Un invio può lasciare aperta un’attività e segnare un’attività come fatta non invia la bozza. Una nuova bozza nella stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. Solo la connessione che ha inviato l’email mostra il motivo privato di un eventuale errore.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando capisce cosa le hai chiesto, può ricevere un riepilogo su quell’argomento specifico. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei vari canali. Se **Messaggi** è attivato, può anche esaminare ciò che hai scritto di recente a una persona, così la bozza che le invia sembra scritta da te.

L’IA può cercare regole e fatti per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi in chat. Un fatto viene salvato subito e puoi annullare l’azione con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è risultato. Se **Messaggi** è attivato, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con campi ancora da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. In **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Per Team ed Enterprise, è necessario aggiungerla dalle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e più o meno quando saranno disponibili le prime attività. Se l’elenco è ancora vuoto, non significa che non ci sia ancora nulla di cui occuparti.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando entrambi sono collegati, o hai rimandato quel passaggio dalla dashboard, smette di farlo.

Chiedi all’IA cosa c’è nel tuo calendario e con chi hai un incontro, oppure di’: «leggimi il riepilogo» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Per Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli quella da collegare, poi approva dalla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina da cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della tua dashboard, quindi il browser deve essere collegato alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. A quel punto **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano tali. Non è ancora stata testata su Mac né su Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collega l’IA solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia Lavoro sia Personale, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**, l’impostazione predefinita. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA. La tua Machine resta la stessa. Usa più IA contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che è in **Apprendimento** restano sulla tua Machine. Un fatto salvato tramite un’IA sarà disponibile anche alla successiva. Una regola, una volta approvata, vale per tutte.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, l’opzione **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose separate. Il lavoro in background usa il modello selezionato in **Impostazioni**, **Modello**, quindi prosegue anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato dal modello, il lavoro in background si interrompe finché non accedi a un altro piano. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla relativa pagina, con l’accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale riporta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti salvati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, oppure un PDF o un file Office allegato a un’email, l’IA riceve le parti che rispondono alla domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA e li contrassegna come tali.

L’IA può leggere anche le tue note di Obsidian con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve anche l’opzione separata **Invia quando lo chiedo**.

Chiedi all’IA di cercare in un’app o un account specifici, tra determinate date o i messaggi inviati da o a una persona. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono mostrati prima di quelli meno precisi, ma l’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include i risultati di tutte, nei canali che hai indicato. Specifica l’ID dell’account per cercarne uno solo. Se l’app fornisce l’identità dell’account, i mittenti delle chat vengono identificati in base a quella.

La ricerca indica dove ha cercato e fino a quale data l’account è stato letto, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni includono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai inviate, né vengono inviate le note di riunioni che l’IA potrebbe non poter vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, aspetti legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura appare nei **Movimenti** dell’IA e indica quanti messaggi sono stati letti e quali conversazioni, mai il loro testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivato, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede approvazione: non modifica nulla nel tuo Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione del giorno dopo o una promessa è in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. A quel punto l’IA riceve il titolo e una breve spiegazione del motivo, ma nulla che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe immediatamente.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare i permessi, l’area o la durata. La modifica si applica alla richiesta successiva. Impostando l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando riattivi l’accesso.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Se disattivi l’accesso, le risposte non potranno condividere i tuoi dati. Se lo restringi, le risposte che non possono essere verificate secondo le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione l’ha effettuata, il tipo di richiesta, l’esito e i relativi permessi. Non include nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (un anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni richiesta viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
