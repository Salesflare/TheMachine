---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere o posticipare attività, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono dalle note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Vedono ogni attività nella stessa sezione dell’elenco **Attività** della tua Machine e con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è concluso di recente. Se chiedi informazioni su una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, vedono anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al Lavoro o al Personale vede solo quella parte; le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica**, possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, possono anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono completata, proprio come quando la completi tu. L’attività indica quale IA l’ha segnata come completata, così sai che non sei stato tu. Non possono completarla mentre la tua Machine ci sta lavorando o se è programmato un invio, e possono completarne al massimo 20 al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta, nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, fino a un massimo di 20 al giorno per ciascuna. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così l’app IA può chiederti prima di confermarle.

Possono anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che abbia accesso sia al Lavoro sia al Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna alla data precedente; annullando una rinomina, ripristini il titolo precedente; annullando uno spostamento, la riporti dov’era. Annullando una promessa, la riapri. Puoi annullare l’azione Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono mai record. Ciò che salvano viene contrassegnato con **IA:** e il loro nome; la tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu oppure consenti a un’IA collegata di inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti l’email completa, compresi mittente, destinatario, oggetto, messaggio, firma e qualsiasi risposta citata. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se cambia qualcosa o non può mostrartela per intero, controllala di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quell’email esatta, dallo stesso account e agli stessi destinatari, l’IA può indicarti quando è stata inviata e collegarti all’attività precedente, se riesce a leggerla. Puoi comunque inviare un altro messaggio.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche determina dove ricevi una notifica per ogni invio. Una notifica di Telegram rimanda all’attività, dove puoi annullare l’invio. Puoi attivare gli invii anche con le notifiche disattivate. L’IA può controllare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che sai seguire le tue istruzioni.

## Rispondi alle sue domande

Quando per un’attività serve una risposta, chiedi all’IA che cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA controlla di nuovo. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi informazioni o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link compresi. La nota compare nella chat dell’attività con il nome dell’IA. The Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. Puoi annullare l’azione da **Movimenti** con **Annulla**.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passartelo, apri il link che ti fornisce e seleziona **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un file PDF, di testo o Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per visualizzarne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** mantiene il testo della nota. The Machine può leggere il file quando serve per l’attività. I file privati non vengono inclusi nelle email in uscita.

Una connessione IA può leggere le note che ha salvato finché riesce ancora a vedere l’attività. Per leggere le note salvate da altre connessioni, deve avere accesso sia al Lavoro sia al Personale e **Messaggi** deve essere attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner del pulsante **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la risposta all’IA. Se non è possibile avviare un compito o rispondere alla sua domanda, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «che cosa è successo con questa attività?» per sapere se un compito di programmazione è in esecuzione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine, ma non vede i log grezzi né gli input degli strumenti. Potrebbe rimandarti all’attività per i dettagli che non riesce a leggere.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque rimandarti all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività in chat come schede originali di The Machine, ognuna con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. Un pulsante esegue la stessa azione che puoi chiedere all’IA, con gli stessi limiti. Ogni modifica compare in **Movimenti** con **Annulla**.

Nell’elenco breve, **Per te** viene prima. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per mostrare nel risultato le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come il pulsante in The Machine. Ciò che prepara resta in attesa in The Machine; non viene inviato nulla. Puoi annullare l’azione per interrompere l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (sotto Altro) propone modifiche brevi. Puoi anche dire in chat che cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambi.

La bozza di email mantiene la formula di chiusura e il tuo nome. Quando la invii, viene aggiunto a parte il blocco della firma che hai configurato. Se indichi il testo esatto, The Machine lo mantiene così come l’hai scritto. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, questa resta aperta e mostra il suo stato attuale. Se disponibile, compare **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se eri arrivato da un elenco, torni all’elenco delle attività. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se è ancora possibile annullare l’invio.

La bozza mostra **Inviato** solo quando l’invio è confermato. Un invio può lasciare un’attività aperta e completare un’attività non invia la bozza. Una nuova bozza sulla stessa attività ha uno stato distinto. Se la conferma tarda, usa **Controlla di nuovo**. La scheda indica un motivo privato dell’errore solo nella connessione che ha effettuato l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

All’inizio di una chat, l’IA riceve un breve riepilogo: chi sei, le regole più importanti, le promesse in scadenza e le novità dall’ultima volta. Dopo aver capito che cosa hai chiesto, può ricevere un riepilogo limitato all’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei diversi canali. Se attivi **Messaggi**, può anche controllare che cosa hai scritto di recente a una persona, così la bozza che prepara per lei rispecchia il tuo modo di scrivere.

L’IA può cercare regole e fatti per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete in chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti** con **Annulla**. Una regola guida il lavoro della tua Machine, quindi resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è risultato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non presente o solo il tuo indirizzo come destinatario viene rimandata prima all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o la stessa bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Serve per entrambe le modalità. In un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Bastano pochi minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Nei piani Team ed Enterprise, l’owner lo aggiunge da Organization settings.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice che cosa è collegato, quanti messaggi ha letto finora nella prima analisi e quando dovrebbero comparire le prime attività. Se in quel momento l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se non hai ancora collegato la posta o il calendario, l’IA lo sa e sa dove collegarli in **Connessioni**. Te lo segnala al massimo una volta per conversazione. Smette quando entrambi sono collegati o quando rimandi quel passaggio dalla dashboard.

Chiedi all’IA che cosa hai in calendario e con chi hai un incontro, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o di darti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e carica il file.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che ha un indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine e approva l’accesso dalla sua pagina. Se è la prima volta, scegli che cosa Claude o ChatGPT possono fare nella stessa pagina in cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare anche l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, l’approvazione di un’IA apre la pagina della dashboard, quindi il browser deve essere collegato alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in funzione la tua Machine e aggiungi una passkey. A quel punto, **Collega** chiede la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra la provenienza della richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Lavoro e Personale, scegli quale può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA senza cambiare Machine. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose distinte. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato dal modello, il lavoro in background si interrompe finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account individua la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, è la tua Machine a decidere. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Ogni connessione vede solo la propria area. L’area Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende, i progetti e il brief del team della tua Fleet di lavoro. L’area Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi nella pagina in cui colleghi l’IA oppure più tardi in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve anche l’opzione separata **Invia quando lo chiedo**.

Apri una conversazione lunga chiedendo informazioni su un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti e successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni volta, controlla le impostazioni di accesso attuali.

Se la ricerca copre solo una parte della conversazione, restringi l’intervallo di date o indica un account specifico.

Chiedi all’IA di cercare in un’app o un account specifico, tra determinate date o i messaggi inviati o ricevuti da una persona. Racchiudi le parole tra virgolette quando devono comparire insieme. Prima vengono mostrati i risultati esatti, poi quelli meno precisi. L’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca le include tutte nei canali richiesti. Indica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono abbinati all’identità dell’account quando l’app la fornisce.

La ricerca indica dove ha cercato e fino a che data ha letto l’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se le hai incluse.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che inserisci in **Note** conta come nota. Le trascrizioni non vengono mai inviate, così come le note di una riunione che l’IA potrebbe non vedere.

L’IA legge solo i messaggi della propria area. Alcuni contenuti non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, aspetti legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni coinvolte, mai con il testo. La tua Machine passa il testo come dato, così l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Con Messaggi attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare un’attività, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede approvazione: queste azioni non modificano il Graph e puoi annullarle con **Annulla**.

## Eventi

**Eventi** consente a un’IA, per esempio ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un briefing per una riunione del giorno dopo o una promessa scade l’indomani. Ogni evento è disattivato finché non lo attivi da **Cambia**. A quel punto, l’IA riceve il titolo e una breve spiegazione del motivo, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, poi **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare i permessi, l’area o la durata. Le nuove impostazioni si applicano alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni; quando lo riattivi, l’IA dovrà accedere di nuovo. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha richiesto più informazioni insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che queste risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di chiamata, esito e permessi utilizzati. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti non fossero disattivati, scaduti o più limitati: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (un anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi l’accesso

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non basta ad aprire nulla.
