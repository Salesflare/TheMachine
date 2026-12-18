---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, potranno aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso alla Fleet di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono dalle note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se il suo thread è collegato a un progetto **Solo tu**.

Vedono ogni attività nella stessa sezione della tua lista **Attività**, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi ti deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Chiedi informazioni su una persona e vedranno i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, vedono anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al lavoro o all’uso personale vede solo quella parte. Non vede ciò che si basa su un messaggio che hai tenuto privato.

Con **Lettura e modifica**, possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, possono anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così puoi vedere che non sei stato tu. Non possono completare un’attività mentre la tua Machine ci sta lavorando o mentre è programmato un invio. Possono completarne al massimo 20 al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta, nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e uso personale, se glielo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, con un massimo di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** vengono contrassegnate come modifiche, così la tua app IA può chiederti conferma.

Possono anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia il lavoro sia l’uso personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna al suo posto; annullando una rinomina, ripristini il titolo precedente; annullando uno spostamento, la riporti dov’era. Annullando una promessa, la riapri. Puoi annullare **Non serve** per 5 minuti, come nell’app.

Come nell’app, **Annulla** non può cancellare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Non uniscono, eliminano o condividono mai record. Ciò che salvano viene contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai un’istruzione per te.

Una bozza resta in attesa della tua approvazione. Premi tu **Invia** oppure autorizza un’IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, poi **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. È disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrare o leggere l’intera email, inclusi mittente, destinatario, oggetto, messaggio, firma e ogni risposta citata. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrata per intero, rileggila oppure usa **Invia** in The Machine.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in **Movimenti** o nella chat dell’attività. Se revochi all’IA il permesso di inviare l’email prima che l’invio inizi, questa torna a essere una bozza. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi gli avvisi per ogni invio. Una notifica di Telegram contiene un link all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in **Movimenti** e nel backup completo. The Machine non verifica in modo indipendente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Aggiungi contesto o passa il lavoro

Di’: «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Una connessione IA può leggere le note che ha salvato finché può vedere l’attività. Per leggere le note salvate da altre connessioni, deve poter accedere sia al lavoro sia all’uso personale, con **Messaggi** attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’: «passa l’attività di pianificazione a Codex» oppure chiedi Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito pone una domanda e può proseguire, puoi dare la risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o a Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se è in corso un compito di programmazione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Se non può leggere alcuni dettagli, può rimandarti all’attività.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque rimandarti all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat sotto forma di schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa**, **Non serve** e **Apri in The Machine** su ciascuna. Un pulsante fa ciò che farebbe una richiesta all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quel titolo per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui della tua app di chat per tornare all’elenco breve. Se nel risultato non ci sono, chiedi all’IA **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. **Annulla** interrompe l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. In alternativa, puoi dire in chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. **Annulla** ripristina entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio viene aggiunta a parte la firma che hai configurato. Se indichi il testo esatto, The Machine lo mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una singola attività, questa resta aperta e mostra il suo stato attuale. Quando disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per inviare un’email pronta. Se provenivi da un elenco, torni all’elenco. **Annulla** appare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se hai ancora tempo per annullare.

La bozza indica **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare aperta un’attività, e segnare un’attività come completata non invia la bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato di un errore solo nella connessione che ha effettuato l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Con **Messaggi** attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le invia rispecchia il tuo stile.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete in chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è risultato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa da completare, un file che cita ma non ha o che contiene solo il tuo indirizzo viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, valido per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega automaticamente, senza riavvio. Serve per entrambe le modalità. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura poi automaticamente il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, chi amministra l’organizzazione lo aggiunge nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora al primo passaggio e all’incirca quando troverai le prime attività. Se in quel momento l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa anche dove collegarli in **Connessioni**. Te lo ricorda al massimo una volta per conversazione. Smette quando entrambi sono collegati o quando metti da parte il passaggio nel pannello.

Chiedi all’IA cosa hai in calendario e con chi hai un appuntamento, oppure di’: «leggimi il mio brief» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli quella giusta e poi approva la richiesta sulla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina da cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo del pannello seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, scollega dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre una pagina del pannello. Il browser deve quindi essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in funzione la tua Machine e aggiungi una passkey. **Collega** ti chiederà poi la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account di lavoro e personali, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà lavorare con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che si trova in **Apprendimento** restano sulla tua Machine. Un fatto che salvi con un’IA sarà disponibile anche alla successiva. Una regola vale per tutte non appena la approvi.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief prende in considerazione gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella su cui è in esecuzione la tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, senza mai memorizzarne il contenuto.

Con il tuo indirizzo privato, tutto viene crittografato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato sulla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Il lavoro include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende, i progetti e il brief del team della Fleet di lavoro. L’uso personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**. Senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** permette all’IA di cercare e leggere le tue email, chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, insieme alla pagina, al titolo, alle celle o alla diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

Può leggere le note di Obsidian anche con **Messaggi** disattivato. **Messaggi** è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. **Messaggi** consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Chiedi all’IA di cercare in un’app o account specifico, tra certe date o tra i messaggi inviati o ricevuti da una persona. Metti le parole tra virgolette se devono comparire insieme. Le corrispondenze esatte hanno la precedenza; l’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca le include tutte nei canali che hai indicato. Specifica l’ID dell’account per cercarne solo uno. I mittenti delle chat vengono identificati tramite il loro account, se l’app fornisce questa informazione.

La ricerca indica dove ha cercato e fino a che data sono stati letti i contenuti dell’account, se l’informazione è disponibile. Non vengono cercate le notifiche del telefono. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Ciò che incolli sotto **Note** viene considerato una nota. La trascrizione non viene mai condivisa, né vengono condivise le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi nella propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, thread collegati a una bacheca o a un progetto **Solo tu**, thread che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), thread che hai tenuto privati e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura appare nei **Movimenti** dell’IA con il numero di messaggi e i thread coinvolti, mai con il testo. La tua Machine consegna il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Con **Messaggi** attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando accade qualcosa: una nuova attività, il brief di una riunione per domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non possa già leggere e mai informazioni precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con **Annulla**. Disattivando un evento o l’IA, l’esecuzione si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, insieme ai relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare e disattivare **Messaggi** da qui. Premi **Cambia** per modificare i permessi, l’area o la durata. La modifica vale dalla chiamata successiva. Impostando l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare una volta riattivato l’accesso.

Se una ricerca è in attesa dei risultati per significato o l’IA ha chiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci a quelle risposte di condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** mette in pausa la connessione e termina tutte le sessioni di accesso, ma ne conserva la cronologia. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: data, connessione, tipo di chiamata, risultato e permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in quel caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (un anno, a meno che non ne scelga una inferiore), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
