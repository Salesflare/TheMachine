---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungerle, posticiparle o segnarle come fatte, oltre a fare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende del tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Vedono ogni attività nella stessa sezione della tua lista **Attività** e con lo stesso stato: quelle che sembrano fatte sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa, cosa hai promesso o cosa è stato definito di recente. Se chiedi di una persona, l’IA vede le informazioni, le frasi di riepilogo che hai scritto e le promesse nella pagina di quella persona.

Con **Messaggi** attivo, vede anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione solo Work o Personal vede solo quella parte. Ciò che deriva da un messaggio che hai tenuto privato resta escluso.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un’informazione, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. Non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o se è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale, se lo chiedi, per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, per esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere eseguita al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, così l’app IA può chiederti conferma prima di procedere.

Può anche segnare una promessa come mantenuta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere eseguita al massimo 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Work sia a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti** con **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna alla scadenza precedente; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna alla sezione precedente. Annullando una promessa, la riapri. Puoi annullare un’azione Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano o condividono mai record. Ciò che salvano viene contrassegnato con **IA:** e il loro nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, **App**, apri **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. È disattivato per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggere tutta l’email, compresi mittente, destinatario, oggetto, messaggio, firma e qualsiasi risposta citata. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrato per intero, controllala di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella specifica email dallo stesso account e agli stessi destinatari, l’IA può dirti quando è successo e linkare l’attività precedente, se riesce a leggerla. Puoi comunque inviare un’email di seguito.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi l’autorizzazione dell’IA a inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi gli avvisi per ogni invio. Una notifica di Telegram rimanda all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riportato. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi all’IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare le tue risposte tutte insieme e The Machine riprende la stessa attività. Se la domanda è cambiata, l’IA controlla di nuovo. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’: «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna fino a 1.500 caratteri, link compresi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la volta successiva che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’azione.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passarlo, apri il link che ti fornisce e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un file PDF, di testo o Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per vederne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** mantiene il testo della nota. La Machine può leggere il file quando serve per quell’attività. I file privati non vengono mai inclusi nelle email in uscita.

Un’IA collegata può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note di altre connessioni, deve avere accesso sia a Work sia a Personal e **Messaggi** deve essere attivo. Altrimenti vede solo il numero di altre note e un link all’attività.

Di’: «passa l’attività di pianificazione a Codex» oppure chiedi a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner del pulsante **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la risposta all’IA. Se un compito non può partire o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se è in corso un compito di programmazione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe rimandarti all’attività per i dettagli che non può leggere.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque linkare l’attività stessa.

## Schede in Claude e ChatGPT

Un’attività in attesa del servizio IA mostra qui lo stesso messaggio di attesa che mostra in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che fa una richiesta all’IA, con gli stessi limiti. Ogni modifica appare in **Movimenti** con **Annulla**.

La lista breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante ce ne sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare alla lista breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Il risultato della preparazione ti aspetta in The Machine: non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altre) propone modifiche brevi. In alternativa, puoi dire in chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non è più adatta alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio viene aggiunto separatamente il blocco della firma che hai configurato. Se indichi una formulazione esatta, The Machine la mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni alla lista se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra lo stato attuale. **Annulla** è disponibile quando possibile. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provenivi da una lista, l’attività torna alla lista. **Annulla** appare quando The Machine conferma l’attesa di 10 secondi. Se la risposta va persa, l’attività controlla se c’è ancora tempo per annullare.

La bozza indica **Inviato** solo quando l’invio è confermato. Un invio può lasciare aperta un’attività e segnare un’attività come fatta non invia la bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato dell’errore solo nella connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve brief: chi sei, le regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa le hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e informazioni pertinenti in **Apprendimento** e leggere come scrivi nei vari canali. Con **Messaggi** attivo, può anche controllare cosa hai scritto di recente a una persona, così la bozza che le invia ha la tua voce.

L’IA può cercare regole e informazioni per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definisci nella chat. Un’informazione viene salvata subito e puoi usare **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Con **Messaggi** attivo, può chiedere perché un messaggio non ha generato un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con campi da compilare, un file citato ma non allegato o solo il tuo indirizzo come destinatario viene rimandata prima all’IA per correggerla. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e collega The Machine in Connectors. Con Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, chiamalo The Machine e premi Add connector. Le Chat ti chiede quindi di accedere.

Aggiungi in Claude anche le skill di The Machine. Dicono a Claude quando usare la tua Machine: prima il brief, poi le tue regole e la tua voce, prima di scrivere qualsiasi cosa.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora al primo controllo e quando dovrebbero comparire le prime attività. Quindi una lista vuota non significa che non ci sia ancora nulla che richiede la tua attenzione.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Smette di farlo quando entrambi sono collegati o quando rimandi quel passaggio dalla dashboard.

Chiedi all’IA cosa c’è in calendario e con chi hai un incontro, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. Può leggere il calendario, ma non aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Esamini e confermi ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add. Un connettore personalizzato non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine installata sul tuo computer, una volta configurato il suo indirizzo.

Per il tuo indirizzo privato o una Machine che non è su Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire i server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa, poi autorizzala dalla pagina della tua Machine. Se è la prima volta, scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per autorizzare un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla rete Tailscale. Per autorizzarla da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. **Collega** richiede quindi la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se sei stato tu ad avviare la procedura.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli la durata: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA. La tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che c’è in **Apprendimento** restano sulla tua Machine. Un’informazione salvata con una IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le chat che hai in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose separate. Le attività in background usano il modello in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano del modello, le attività in background si interrompono finché non accedi a un altro modello. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud inoltra solo le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai autorizzato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personal comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, Slack, WhatsApp e altre chat, le note delle riunioni e i documenti salvati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva di provenienza. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’interruttore separato **Invia quando lo chiedo**.

Apri una conversazione lunga chiedendo di un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi e il resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura rispetta le impostazioni di accesso attuali.

Se la ricerca copre solo una parte della conversazione, chiedi un intervallo di date più breve o un account specifico.

Chiedi all’IA di cercare in una specifica app o in un account, tra determinate date oppure i messaggi inviati da o a una persona. Metti le parole tra virgolette quando devono comparire insieme. I risultati esatti vengono prima di quelli meno precisi, ma l’IA può cercare anche per significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutti gli account nei canali che hai indicato. Specifica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono identificati tramite il loro account, se l’app fornisce questa informazione.

La ricerca indica dove ha cercato e fino a quando è stato letto l’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Quello che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai inviate, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura appare nei **Movimenti** dell’IA con il numero di messaggi e le conversazioni, mai con il testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Con Messaggi attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede approvazione: non cambia nulla nel tuo Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi automaticamente quando succede qualcosa: una nuova attività, un brief per una riunione del giorno dopo o una promessa in scadenza il giorno dopo. Ogni evento è disattivato finché non lo attivi in **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti** con **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Puoi attivare e disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare i permessi, l’area o la durata. La chiamata successiva userà le nuove impostazioni. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando viene riattivata.

Se una ricerca è in attesa di risultati per significato o l’IA ha chiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce che le risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, anche quelle rifiutate. **Disattiva ora** la mette in pausa: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA e la sua cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, il tipo di chiamata, il risultato e i permessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che quelli precedenti fossero disattivati, scaduti o più limitati: in quel caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il caricatore delle chat di programmazione del plugin Claude accede dalla propria pagina, dove puoi scegliere solo per quanto tempo. Non può leggere nulla. Premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex da quel computer verranno aggiunte solo come note visibili a te. Ti aiutano a consultare le conversazioni passate, ma non creano né chiudono attività e non contano come promesse.

Se le chat di Claude Code o Codex sono disattivate in The Machine o hai cancellato una chat, quel computer non la invia.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una volta sola. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo l’impronta digitale di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
