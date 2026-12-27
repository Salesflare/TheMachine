---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

Vedono ogni attività nella stessa sezione in cui si trova nella lista **Attività**, e con lo stesso stato: quelle che risultano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi ti deve ancora qualcosa, cosa hai promesso o cosa si è concluso di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al lavoro o all’ambito personale vede solo quella parte. Non vede ciò che deriva da un messaggio che hai tenuto privato.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag, oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, proprio come quando la segni come completata tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. Non può completarla mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può completarne al massimo 20 al giorno.

Di’ «rivediamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e ambito personale, quando lo chiedi: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a un massimo di 20 al giorno per ciascuna. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, quindi l’app IA può chiederti prima di confermarle.

Può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che abbia accesso sia al lavoro sia all’ambito personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna alla data precedente; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna dov’era. Annullando una promessa, la riapri. Per Non serve, puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano o condividono mai record. Ciò che salvano è contrassegnato con **IA:** e il loro nome, e la tua Machine lo considera una loro affermazione, mai un’istruzione tua.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu, oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, **App**, apri **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti l’email per intero, compresi mittente, destinatari, oggetto, messaggio, firma ed eventuali risposte citate. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non è possibile mostrarla per intero, rivedila di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email dallo stesso account e agli stessi destinatari, l’IA può mostrarti quando è successo e collegarsi all’attività precedente, se riesce a leggerla. Puoi comunque inviare un follow-up.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’accesso all’invio dell’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi una notifica per ogni invio. Una notifica di Telegram contiene un link all’attività, da cui puoi annullarla. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può verificare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riportato. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che sai che seguirà le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi all’IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che viene inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link compresi. La nota appare nella chat dell’attività con il nome dell’IA. The Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’azione.

Chiedi di salvare uno screenshot o un file con la nota. Se l’IA non riesce a passarlo, apri il link che ti fornisce e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un file PDF, di testo o Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per visualizzarne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** lascia intatto il testo della nota. The Machine può leggere il file quando serve per questa attività. I file privati non vengono inclusi nelle email in uscita.

Un’IA collegata può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia al lavoro sia all’ambito personale, con **Messaggi** attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi di usare Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner del pulsante **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la risposta all’IA. Se un compito non può iniziare o accettare una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se un compito di programmazione è in corso, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti da The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe rimandarti all’attività per i dettagli che non riesce a leggere.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale sorgente dell’attività. Può comunque collegarsi all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio IA, qui mostra lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che farebbe una richiesta all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui della tua app di chat per tornare all’elenco breve. Chiedi all’IA **Più tardi**, **Fatto** o altre attività se non sono incluse nel risultato.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine; non viene inviato nulla. Annulla interrompe il lavoro se è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. In alternativa, puoi dire nella chat cosa modificare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non è più adatta alla bozza, aggiorna anche quella. Annulla ripristina entrambi.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio, viene aggiunta separatamente la firma configurata. Se fornisci un testo esatto, The Machine lo mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra lo stato attuale. **Annulla** è disponibile quando possibile. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provenivi da un elenco, l’attività torna all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza indica **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare un’attività aperta, e segnare un’attività come completata non invia la relativa bozza. Una nuova bozza per la stessa attività ha uno stato a sé. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato di un errore solo nella connessione che ha effettuato l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un brief breve: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Con **Messaggi** attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara suona come te.

L’IA può cercare regole e fatti per significato o per parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidete nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è derivato. Con **Messaggi** attivo, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa da completare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo dell’app ufficiale, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine in esecuzione sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: verifica che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento continua a funzionare con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e collega The Machine in Connectors. Con i piani Team ed Enterprise, l’amministratore deve aggiungerla in Organization settings.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, chiama la connessione The Machine e premi Add connector. Le Chat ti chiederà di accedere.

**Aggiungi in Claude** include anche le skill di The Machine. Indicano a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo tono, prima di preparare qualsiasi bozza.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora al primo controllo e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e ti indica dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando entrambi sono collegati, oppure hai messo da parte quel passaggio nella dashboard, smette di farlo.

Chiedi all’IA cosa c’è nel calendario e con chi hai un appuntamento, oppure di’ «leggimi il brief» per ascoltare un breve riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o di inviarti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiama la connessione The Machine, incolla l’indirizzo, premi Continue e poi Add. Una connessione personalizzata non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi nel browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, un amministratore potrebbe doverla autorizzare prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine sul tuo computer.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiama il server The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se ne hai più di una, scegli questa Machine, poi autorizza la connessione dalla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine sul tuo computer.

Su una Machine in esecuzione sul tuo computer, per autorizzare un’IA si apre la pagina della dashboard: il browser deve quindi essere connesso alla tua rete Tailscale. Per autorizzarla da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la tua Machine e aggiungi una passkey. **Collega** richiederà la passkey. `assistant passkey reset` la rimuove; le IA già collegate restano tali. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account di lavoro e personali, scegli cosa può vedere; altrimenti vede entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che si trova in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose distinte. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai autorizzato dalla sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Il lavoro comprende le attività e le promesse degli account di lavoro, le persone, le aziende, i progetti e il brief del team della tua Fleet di lavoro. L’ambito personale comprende il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente all’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, indicati come tali.

Può leggere anche le note di Obsidian con Messaggi disattivato. Messaggi resta disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA o successivamente in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se una ricerca copre solo una parte della conversazione, chiedi informazioni su un periodo più breve o su un account specifico.

Chiedi all’IA di cercare in un’app o account specifico, tra determinate date o nei messaggi inviati da o a qualcuno. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono prima di quelli meno precisi, ma l’IA può cercare anche in base al significato dei messaggi.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte quelle dei canali richiesti. Indica l’ID dell’account per cercare in uno solo. I mittenti delle chat vengono riconosciuti in base all’identità del loro account, se l’app la fornisce.

La ricerca indica dove ha cercato e, se noto, fino a quale data è stato letto l’account. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle provenienti da Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, né le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o un progetto **Solo tu**, conversazioni che The Machine ha contrassegnato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Non sono disponibili neanche i documenti eliminati o non più condivisi con te.

Ogni lettura compare nei **Movimenti** dell’IA con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Con Messaggi attivo, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviare un’attività in autonomia quando succede qualcosa: una nuova attività, il brief per una riunione di domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con il relativo accesso, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le nuove impostazioni si applicano alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo dopo che lo riattivi. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati per significato o l’IA ha richiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di chiamata, esito e accesso disponibile. Non contiene niente di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con il nuovo accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il caricatore delle chat di programmazione dal plugin di Claude accede da una pagina dedicata, che chiede solo per quanto tempo. Non può leggere niente. Poi premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex di quel computer vengono importate solo come note visibili a te. Servono per consultare le conversazioni passate, ma non creano né chiudono attività e non vengono considerate promesse.

Se le chat di Claude Code o Codex sono disattivate in The Machine, oppure hai cancellato una chat lì, quel computer non la invia.

Un’IA che non può accedere autonomamente può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Le connessioni scadute o disattivate vengono rifiutate finché non modifichi le impostazioni. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non permette di accedere.
