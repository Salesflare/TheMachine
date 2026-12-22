---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Vedono ogni attività nella stessa sezione in cui si trova nel tuo elenco **Attività**, con lo stesso stato: quelle che risultano completate sono tra le completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa a te, cosa hai promesso o cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, vedono anche ciò che la tua Machine ha ricavato dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella sezione, e non può accedere a ciò che si basa su un messaggio che hai tenuto privato.

Con **Lettura e modifica**, possono anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, possono anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, proprio come quando la completi tu. L’attività indica quale IA l’ha segnata come completata, così sai che non sei stato tu. Non possono completarla mentre la tua Machine ci sta lavorando o è programmato un invio, e possono completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale, se lo chiedi, per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale. Per esempio: «posticipa quella della fattura a lunedì». Ognuna di queste azioni funziona come il relativo pulsante nell’app, fino a un massimo di 20 al giorno per ciascuna. Non serve, Rinomina e Sposta vengono registrate come modifiche, così l’app IA può chiederti prima di confermarle.

Possono anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che veda sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, con **Annulla**. Se annulli un’attività segnata come completata, la riapri, come succede con **Annulla** nell’app. Se annulli un posticipo, l’attività torna com’era; se annulli una rinomina, viene ripristinato il titolo precedente; se annulli uno spostamento, l’attività torna nella sezione di prima. Annullando una promessa, la riapri. Per Non serve puoi annullare per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano o condividono mai record. Ciò che salvano è contrassegnato con **IA:** e il loro nome, e la tua Machine lo considera una loro affermazione, mai un’istruzione da parte tua.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. È disattivato per tutte le connessioni, nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggere l’intera email, inclusi mittente, destinatario, oggetto, messaggio, firma ed eventuale risposta citata. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non è possibile mostrarla per intero, controllala di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email, dallo stesso account e agli stessi destinatari, l’IA può dirti quando l’ha fatto e collegarti all’attività precedente, se riesce a leggerla. Puoi comunque inviare un follow-up.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA il permesso di inviare l’email, questa torna a essere una bozza, purché l’invio non sia ancora iniziato. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi un avviso per ogni invio. Una notifica di Telegram contiene un link all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica in modo indipendente che le parole provengano da te, quindi attiva questa opzione solo per un’IA di cui ti fidi e che sai seguirà le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi alla tua IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. The Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passarglielo, apri il link e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un PDF, un file di testo o un file Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per visualizzarne l’anteprima oppure il nome del file per scaricarlo. **Rimuovi file** non elimina il testo della nota. The Machine può leggere il file quando serve per questa attività. I file privati non vengono inclusi nelle email in uscita.

Una connessione IA può leggere le note che ha salvato finché può ancora vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia a Lavoro sia a Personale e **Messaggi** deve essere attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la tua risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti indirizza all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se un compito di programmazione è in corso, com’è andata l’ultima preparazione oppure se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe indirizzarti all’attività per i dettagli che non può leggere.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque collegarsi all’attività stessa.

## Schede in Claude e ChatGPT

Un’attività in attesa del servizio IA mostra qui lo stesso messaggio di attesa che appare in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede di The Machine, con **Fallo**, **Segna come completata**, **Posticipa** e **Non serve** per ciascuna, oltre a **Apri in The Machine**. Un pulsante fa la stessa cosa che chiedere all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti**, con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, include anche le attività di **In attesa di altri**. Premi questa intestazione per mostrare nel risultato le attività in attesa rimanenti. I conteggi indicano quante ce ne sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui della tua app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine; non viene inviato nulla. Annulla interrompe l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altre) propone modifiche rapide. In alternativa, puoi dire nella chat cosa vuoi cambiare. The Machine conserva i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza dell’email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio, la firma configurata viene aggiunta separatamente. Se specifichi una formulazione esatta, The Machine la mantiene così come l’hai scritta. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, resta aperta e mostra il suo stato attuale. Quando disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** per inviare un’email pronta. Se provenivi da un elenco, l’attività torna all’elenco. **Annulla** compare quando The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza riporta **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare aperta un’attività, e segnare un’attività come completata non invia la bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato di un errore solo nella connessione che ha effettuato l’invio.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un brief breve: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo modo di scrivere in ogni canale. Se **Messaggi** è attivo, può anche vedere cosa hai scritto di recente a qualcuno, così la bozza che gli invia sembra scritta da te.

L’IA può cercare regole e fatti per significato o con parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che avete stabilito in chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e qual è stato il risultato. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non presente o solo il tuo indirizzo come destinatario viene rimandata prima all’IA, perché la sistemi. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se la tua Machine è sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e poi collega The Machine in Connectors. Con i piani Team ed Enterprise, deve aggiungerla un proprietario da Organization settings.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, assegna il nome The Machine e premi Add connector. A quel punto Le Chat ti chiede di accedere.

Con **Aggiungi in Claude** vengono aggiunte anche le skill di The Machine. Indicano a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e più o meno quando saranno pronte le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richieda la tua attenzione.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove puoi collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando sono collegati entrambi, oppure rimandi quel passaggio dalla dashboard, smette di ricordartelo.

Chiedi all’IA cosa c’è nel tuo calendario e con chi hai un incontro, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. Può leggere il calendario, ma non aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o di darti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add. Un connettore personalizzato non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi scegli Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che questa ha un indirizzo.

Per usare il tuo indirizzo privato, oppure una Machine che non è sulla Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire i server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa, poi approva dalla pagina della tua Machine. È la prima volta? Nella stessa pagina in cui avvii la tua Machine scegli cosa può fare Claude o ChatGPT, e non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine che si trova sul tuo computer.

Se la tua Machine è sul tuo computer, quando approvi un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. **Collega** te la chiede. `assistant passkey reset` la rimuove, ma le IA collegate restano. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove arriva la richiesta: collegala solo se hai appena avviato tu l’operazione.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia di Lavoro sia Personali, scegli a quali può accedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente oppure passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che è in **Apprendimento** restano sulla tua Machine. Un fatto salvato tramite un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief esamina gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si mette in pausa finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è il modo più semplice: un solo indirizzo per tutti e il tuo account individua la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l’app ufficiale riportano **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria sezione. Lavoro include attività e promesse dei tuoi account di lavoro, persone, aziende e progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**: senza questa opzione, un’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record dei Graph del team dei colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere email, messaggi di Slack, WhatsApp e altre chat, note delle riunioni e documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento, un PDF o un file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, l’intestazione, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi resta disattivato finché non lo attivi, nella pagina in cui colleghi l’IA oppure in seguito in **Impostazioni**, **App**. Messaggi permette all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio e le risposte vicine, e può leggere i messaggi precedenti o successivi e il resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se una ricerca copre solo una parte della conversazione, chiedi un intervallo di date più breve o indica un account specifico.

Chiedi all’IA di cercare in una determinata app o account, tra date specifiche oppure i messaggi inviati o ricevuti da qualcuno. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono mostrati prima di quelli meno precisi; l’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutti gli account nei canali che hai indicato. Per cercare in un solo account, specifica il suo ID. I mittenti delle chat vengono identificati in base all’account quando l’app fornisce questa informazione.

La ricerca indica dove ha cercato e fino a che punto sono stati letti i dati dell’account, se noto. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni comprendono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che inserisci in **Note** conta come nota. Le trascrizioni non vengono mai inviate, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria sezione. Alcuni non vengono mai inviati: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha contrassegnato come sensibili (affari, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura appare nei **Movimenti** dell’IA con il numero di messaggi e le conversazioni, mai con il testo. La tua Machine passa il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni scritte in un messaggio.

Con Messaggi attivo, le modifiche al Graph di un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o indicarla come non necessaria non resta in attesa: non modifica nulla nel tuo Graph e **Annulla** ripristina la situazione precedente.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata un’attività, c’è un brief per una riunione del giorno dopo oppure una promessa scade domani. Ogni evento resta disattivato finché non lo attivi con **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione, nulla che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con **Annulla**. Disattivando un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con i relativi accessi, sezione, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare gli accessi, la sezione o la durata. La modifica vale dalla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando la riattivi.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, prima di inviare le risposte la tua Machine controlla le nuove impostazioni. Disattivando l’accesso, impedisci a quelle risposte di condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni vengono terminate, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di chiamata, esito e accessi disponibili. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi accessi, a meno che la precedente connessione fosse disattivata, scaduta o avesse accessi più limitati: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il programma di caricamento delle chat di programmazione del plugin di Claude accede da una pagina propria, che chiede solo per quanto tempo. Non può leggere nulla. Poi premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex di quel computer vengono importate come note visibili solo a te. Ti aiutano a rivedere il lavoro, ma non creano né chiudono attività e non vengono considerate promesse.

Se le chat di Claude Code o Codex sono disattivate su The Machine, o hai cancellato una chat lì, quel computer non la invia.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli gli accessi e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, anche quelle rifiutate. Le connessioni scadute o disattivate vengono rifiutate finché non le modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
