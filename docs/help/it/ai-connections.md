---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere, posticipare o segnare come completate le attività e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9145d745fbc67c97
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i riepiloghi del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione della tua lista **Attività**, con lo stesso stato: quelle completate compaiono insieme alle altre completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, che cosa hai promesso o che cosa si è concluso di recente. Se chiedi informazioni su una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina della persona.

Con **Messaggi** attivato, vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella parte. Le informazioni basate su un messaggio che hai mantenuto privato restano escluse.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi ed etichette oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio con «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stata tu. L’IA non può completare un’attività mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può completarne al massimo 20 al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta, nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu che cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, se lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, con un massimo di 20 al giorno per ciascuna. Non serve, Rinomina e Sposta vengono indicate come modifiche, così l’app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che abbia accesso sia a Work sia a Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullare il completamento di un’attività la riapre, proprio come **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare il completamento di una promessa la riapre. Puoi annullare Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina o condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome; la tua Machine lo considera un’affermazione dell’IA, mai un’istruzione per sé.

Una bozza aspetta la tua approvazione. Premi **Invia** tu oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti tutta l’email, compresi mittente, destinatario, oggetto, messaggio, firma e l’eventuale risposta citata. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può mostrarti l’email per intero, controllala di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email, dallo stesso account e agli stessi destinatari, l’IA può mostrarti quando l’ha fatto e linkare l’attività precedente, se riesce a leggerla. Puoi comunque inviare un seguito.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, purché l’invio non sia già iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi una notifica per ogni invio. Una notifica di Telegram contiene un link all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha riportato. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica autonomamente che le parole provengano da te, quindi attiva l’opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi all’IA che cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare tutte le tue risposte insieme e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai nulla da inviare. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e i miei appunti all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a inoltrarlo, apri il suo link e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un PDF, un file di testo o di Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per vederne l’anteprima oppure il nome del file per scaricarlo. **Rimuovi file** mantiene il testo della nota. La Machine può leggere il file se è utile per questa attività. I file privati non vengono mai inclusi nelle email in uscita.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note di altre connessioni, deve avere accesso sia a Work sia a Personal, con **Messaggi** attivato. Altrimenti vede solo il numero delle altre note e un link all’attività.

Di’ «passa a Codex l’attività di pianificazione» oppure chiedi di passare il lavoro a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un lavoro fa una domanda e può proseguire, puoi dare la tua risposta all’IA. Se non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «che cosa è successo con questa attività?» per controllare se un lavoro di programmazione è in corso, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine, ma non i log grezzi né gli input degli strumenti. Se non può leggere alcuni dettagli, può indirizzarti all’attività.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque linkare l’attività stessa.

## Schede in Claude e ChatGPT

Quando un’attività aspetta il servizio IA, qui compare lo stesso messaggio di attesa mostrato in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede native di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Ogni pulsante fa la stessa cosa che chiedere all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Seleziona quel titolo per vedere nel risultato le altre attività in attesa. I conteggi indicano quante ce ne sono, anche se l’IA ne ha richieste di meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine; non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (nel menu Altro) propone modifiche rapide, oppure puoi scrivere nella chat che cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza mantiene la formula di chiusura e il tuo nome. Quando l’email viene inviata, viene aggiunto a parte il blocco della firma che hai configurato. Se indichi una formulazione esatta, The Machine la mantiene così come l’hai scritta. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra lo stato attuale. **Annulla** compare quando è disponibile. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se hai aperto l’attività da un elenco, torni all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se è ancora possibile annullare l’invio.

La bozza mostra **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare un’attività aperta; completare un’attività non invia la relativa bozza. Una nuova bozza per la stessa attività ha uno stato a sé. Se la conferma tarda ad arrivare, usa **Controlla di nuovo**. La scheda mostra il motivo privato di un errore solo nella connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve brief: chi sei, le tue regole principali, le promesse in scadenza e le novità dalla sua ultima visita. Quando sa che cosa hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo modo di scrivere in ogni canale. Con **Messaggi** attivato, può anche vedere che cosa hai scritto di recente a una persona, così la bozza che prepara per lei rispecchia il tuo stile.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite in chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Con **Messaggi** attivato, può chiedere perché un messaggio non ha portato alla creazione di un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con campi ancora da compilare, un file menzionato ma non presente oppure solo il tuo indirizzo come destinatario viene rimandata all’IA, che deve prima correggerla. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, `https://mcp.themachine.computer/mcp`, valido per tutte le Machine, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura**, sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve in entrambi i casi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e poi collega The Machine in Connectors. Nei piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, chiamalo The Machine e premi Add connector. Le Chat ti chiederà di accedere.

Aggiungi in Claude include anche le skill di The Machine. Spiegano a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice che cosa è collegato, quanti messaggi ha letto finora alla prima scansione e più o meno quando saranno pronte le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede il tuo intervento.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta nella conversazione. Smette di farlo quando entrambi sono collegati oppure quando hai ignorato quel passaggio nella dashboard.

Chiedi all’IA che cosa hai in calendario e con chi hai una riunione, oppure di’ «leggimi il brief» per ascoltare un breve riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma qualsiasi modifica in The Machine.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiama il connettore The Machine, incolla l’indirizzo, premi Continue e poi Add. Un connettore personalizzato non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Install plugin. Nei piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non si trova sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire i server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa e poi approva la connessione nella pagina dedicata della tua Machine. Se è la prima volta, scegli che cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine; non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, scollega dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della dashboard: il browser deve quindi essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la tua Machine e aggiungi una passkey. **Collega** ti chiederà poi quella passkey. `assistant passkey reset` la rimuove, ma le IA già collegate restano tali. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli che cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Work e Personal, scegli a quali può accedere; altrimenti può vedere entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente oppure passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, ciò che può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai le autorizzazioni di un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste senza mai conservarne il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella relativa pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo la propria area. Work comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo tramite mittente, oggetto e data.

Un’attività la cui **Area** è ancora **Non hai ancora deciso** è visibile solo a una connessione con accesso a entrambe le aree, finché non le viene assegnata un’area.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L’IA può leggere le tue note Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. Messaggi permette all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se la ricerca copre solo una parte della conversazione, chiedi di restringere l’intervallo di date o di cercare in un account specifico.

Chiedi all’IA di cercare in una specifica app o account, tra certe date oppure i messaggi di o per una persona. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono prima di quelli meno precisi, ma l’IA può trovare messaggi anche in base al significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca le include tutte nei canali che hai indicato. Specifica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono identificati in base all’account, quando l’app fornisce questa informazione.

La ricerca indica dove ha cercato e fino a che data risalgono i messaggi letti nell’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che inserisci in **Note** viene considerato una nota. La trascrizione non viene mai inviata, né vengono inviate le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha classificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, quindi l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Con Messaggi attivato, le modifiche al Graph di un’IA con **Lettura e modifica** aspettano la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Completare, posticipare, rinominare o contrassegnare un’attività come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa, per esempio quando viene creata un’attività, il giorno prima di una riunione o il giorno prima della scadenza di una promessa. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, poi **App** per vedere ogni IA collegata, una sola volta, con le relative autorizzazioni, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare le autorizzazioni, l’area o la durata. La modifica vale dalla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando la riattivi.

Se una ricerca aspetta risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine verifica le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce che le risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione l’ha effettuata, il tipo di chiamata, il risultato e le autorizzazioni disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta collegata con le nuove autorizzazioni, a meno che quelle precedenti fossero disattivate, scadute o più limitate: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, ti chiederà di accedere di nuovo.

Il programma di caricamento delle chat di programmazione del plugin Claude accede dalla propria pagina, dove devi indicare solo per quanto tempo. Non può leggere nulla. Premi poi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex di quel computer vengono importate come note visibili solo a te. Ti aiutano a rivedere il lavoro, ma non creano o chiudono attività né valgono come promesse.

Se le chat di Claude Code o Codex sono disattivate su The Machine o se hai eliminato una chat, quel computer non la invia.

Un’IA che non può accedere autonomamente può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli le autorizzazioni e la durata (1 anno, a meno che tu non ne scelga una inferiore), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, anche quelle rifiutate. Le richieste da una connessione scaduta o disattivata vengono rifiutate finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non consente di accedere.
