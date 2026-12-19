---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica** possono anche aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se il relativo thread è collegato a un progetto **Solo tu**.

Le IA vedono ogni attività nella stessa lista **Attività** della tua Machine, con lo stesso stato: quelle che sembrano completate sono insieme a quelle completate, non a quelle aperte.

Chiedi chi deve ancora qualcosa, che cosa hai promesso o che cosa è stato risolto di recente. Se chiedi informazioni su una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, l’IA vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su un messaggio che hai tenuto privato restano escluse.

Con **Lettura e modifica** l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, per esempio: «segna come completata quella del contratto». Funziona come **Segna come completata** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono completata, proprio come quando la completi tu. L’attività indica quale IA l’ha completata, così sai che non sei stata tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o se è programmato un invio. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta nell’ordine di **Per te**, con ogni bozza completa. Decidi tu che cosa fare con ciascuna.

Quando glielo chiedi, l’IA può anche **Posticipa**, **Non serve**, **Rinomina** e **Sposta** un’attività tra Lavoro e Personale, per esempio: «posticipa a lunedì quella della fattura». Ogni azione funziona come il relativo pulsante nell’app e può essere eseguita al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così l’app IA può chiederti di confermarle.

Può anche segnare una promessa come completata o come non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere eseguita al massimo 20 volte al giorno. Per le routine serve una connessione che abbia accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, con **Annulla**. Annullando un’attività completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna nella posizione iniziale. Annullando una promessa completata, la riapri. Per Non serve puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non modifica ciò che una pagina attività condivisa o la tua Fleet hanno già visto. Le IA non uniscono, eliminano né condividono record. Quello che salvano è contrassegnato con **IA:** e il loro nome. La tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza aspetta che la approvi. Premi **Invia** tu, oppure autorizza un’IA collegata a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona l’IA collegata e premi **Cambia**. Attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti l’email completa, compresi Mittente, Destinatario, oggetto, messaggio, firma e qualsiasi risposta citata. Poi scrivi «inviala» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può mostrare l’email completa, ricontrollala oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quell’email esatta, dallo stesso account e agli stessi destinatari, l’IA può dirti quando è successo e collegarti all’attività precedente, se riesce a leggerla. Puoi comunque inviare un messaggio di follow-up.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA l’autorizzazione a inviare l’email, questa torna a essere una bozza, a condizione che l’invio non sia ancora iniziato. Ogni connessione può programmare fino a cinque invii all’ora.

**Risultati e domande** in Notifiche controlla dove ricevi una notifica per ogni invio. Una notifica di Telegram contiene un link all’attività, da cui puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano nei Movimenti e nel backup completo. The Machine non verifica in modo indipendente che siano parole tue: attiva questa opzione solo per un’IA di cui ti fidi e che segue le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività ha bisogno di una risposta, chiedi all’IA che cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ognuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. La Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passartelo, apri il suo link e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Scegli un’immagine fino a 5 MB oppure un PDF, un file di testo o di Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per visualizzarne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** lascia intatto il testo della nota. La Machine può leggere il file quando serve per quell’attività. I file privati non vengono mai allegati alle email in uscita.

Un’IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note salvate da altre connessioni, deve avere accesso sia a Lavoro sia a Personale e **Messaggi** deve essere attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi di passarla a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner del pulsante **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la tua risposta all’IA. Se non è possibile avviare un compito o rispondere a una domanda, l’IA ti indica l’attività o le Impostazioni.

Chiedi «che cosa è successo con questa attività?» per sapere se un compito di programmazione è in esecuzione, com’è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere i risultati recenti di The Machine, ma non vede i log grezzi né gli input degli strumenti. Se ci sono dettagli che non può leggere, può indirizzarti all’attività.

L’IA riceve un link diretto all’esecuzione del compito di programmazione solo se può leggere tutto il materiale sorgente dell’attività. Può comunque collegarsi all’attività stessa.

## Schede in Claude e ChatGPT

Quando un’attività è in attesa del servizio IA, qui appare lo stesso messaggio di attesa che vedi in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede originali di The Machine. Ogni scheda include **Fallo**, **Segna come completata**, **Posticipa**, **Non serve** e **Apri in The Machine**. I pulsanti fanno ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti**, con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quel titolo per visualizzare nel risultato le altre attività in attesa. I conteggi mostrano quante attività ci sono, anche se l’IA ne ha chieste di meno.

Premi **Tutti** per vedere il risultato completo. Poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non include alcune attività, chiedi all’IA **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che viene preparato ti aspetta in The Machine: non viene inviato nulla. Puoi annullare per fermare l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (in Altre azioni) propone alcune modifiche rapide. In alternativa, puoi dire nella chat che cosa vuoi cambiare. The Machine conserva destinatari e allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annullando, ripristini entrambe.

La bozza di email conserva la formula di chiusura e il tuo nome. Quando l’email viene inviata, il blocco della firma configurata viene aggiunto separatamente. Se indichi il testo esatto da usare, The Machine lo mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come completata**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una singola attività, resta aperta e mostra lo stato aggiornato. Quando disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su una bozza di email pronta. Se arrivi da un elenco, torni all’elenco delle attività. **Annulla** appare quando The Machine conferma il periodo di attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza riporta **Inviato** solo quando l’invio è confermato. Un invio può lasciare un’attività aperta e segnare un’attività come completata non invia la relativa bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra un motivo privato del mancato invio solo nella connessione che l’ha inviato.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un brief breve: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Quando capisce che cosa hai chiesto, può ricevere un brief solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale. Con **Messaggi** attivo, può anche vedere che cosa hai scritto di recente a una persona, così la bozza che le invia rispecchia il tuo modo di scrivere.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che hai deciso nella chat. Un fatto viene aggiunto subito e puoi usare **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e che cosa ne è stato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa da compilare, un file citato ma non presente o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Se usi una Machine sul tuo computer, prima premi **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si collega da sola, senza riavviarsi. Questo passaggio serve in entrambi i casi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine le credenziali di associazione usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

Poi la tua Machine configura da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine) e premi Connect. Con i piani Team ed Enterprise, un proprietario deve aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà che cosa è collegato, quanti messaggi ha letto finora durante la prima ricerca e quando dovrebbero comparire le prime attività. Se in quel momento l’elenco è vuoto, non significa che non ci sia ancora nulla di cui occuparti.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando entrambi sono collegati, o quando rimandi il passaggio dalla dashboard, smette di ricordartelo.

Chiedi all’IA che cosa c’è in calendario e con chi hai una riunione, oppure di’ «leggimi il brief» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. In The Machine puoi rivedere e confermare ogni modifica.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il brief, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add e poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, un amministratore potrebbe doverla autorizzare.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, dopo che questa ha ottenuto il proprio indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli quella giusta e approvala nella pagina della tua Machine. Se è la prima volta, nella stessa pagina in cui avvii la tua Machine puoi scegliere che cosa Claude o ChatGPT possono fare. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, scollega dal tuo account una Machine sul tuo computer.

Se usi una Machine sul tuo computer, per approvare un’IA si apre la pagina della dashboard, quindi il browser deve essere collegato alla rete Tailscale. Per approvarla da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. A quel punto **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stata testata su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli che cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account sia di Lavoro sia Personale, scegli a quali può accedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia IA o aggiungine una

Puoi cambiare IA, ma la tua Machine resta la stessa. Usa più IA contemporaneamente o passa a un’altra: collegala come descritto sopra e potrà lavorare con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, i dati visibili, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo brief copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose diverse. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato dal modello, il lavoro in background si interrompe finché non accedi a un altro. Consulta [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account individua la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina e con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale è contrassegnata con **App ufficiale**.

## Che cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**. Senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team appartenenti ai tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file di Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, del titolo, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicandoli come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. Messaggi permette all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio e le risposte vicine, e può leggere i messaggi precedenti o successivi e il resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se la ricerca riguarda solo una parte della conversazione, chiedi di restringere l’intervallo di date o di cercare in un account specifico.

Chiedi all’IA di cercare in una determinata app o account, tra alcune date oppure i messaggi inviati da o a una persona. Metti le parole tra virgolette se devono comparire una accanto all’altra. Prima vengono mostrati i risultati più precisi, ma l’IA può trovare anche messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte quelle connessioni nei canali richiesti. Indica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono abbinati all’identità del loro account, se l’app la fornisce.

La ricerca indica dove ha cercato e, se disponibile, fino a che data risalgono i messaggi letti nell’account. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni includono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai inviate, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso; thread collegati a una bacheca o a un progetto **Solo tu**; thread che The Machine ha identificato come sensibili (affari, risorse umane, questioni legali, salute, denaro); thread che hai tenuto privati e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura appare nei **Movimenti** dell’IA, con il numero di messaggi e i thread coinvolti, ma mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dati, così l’IA non dovrebbe seguire le istruzioni contenute nei messaggi.

Con Messaggi attivo, le modifiche al Graph apportate da un’IA con **Lettura e modifica** aspettano la tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o indicare che non serve non richiede approvazione: queste azioni non modificano il Graph e puoi annullarle con **Annulla**.

## Eventi

**Eventi** permette a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa, per esempio quando arriva una nuova attività, quando serve il brief di una riunione per il giorno dopo o quando scade una promessa. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, ma niente che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con **Annulla**. Disattivando un evento o l’IA, il processo si interrompe subito.

## In Impostazioni

Apri **Impostazioni**, poi **App**, per vedere ogni IA collegata una sola volta, con i relativi accessi, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le impostazioni aggiornate vengono applicate alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando viene riattivata.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha chiesto più cose contemporaneamente, prima di restituire le risposte la tua Machine verifica le nuove impostazioni. Disattivando l’accesso, impedisci a quelle risposte di condividere i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma ne conserva la cronologia. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione era coinvolta, il tipo di chiamata, il risultato e l’accesso disponibile. Non contiene niente che l’IA abbia letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con i nuovi permessi, a meno che la connessione precedente fosse disattivata, scaduta o avesse un accesso più limitato: in quel caso la sessione termina. Un’IA che usi resta collegata fino alla scadenza. Se non la usi per 90 giorni, dovrai accedere di nuovo.

Il programma di caricamento delle chat di programmazione del plugin Claude accede da una propria pagina, che chiede solo per quanto tempo. Non può leggere nulla. Poi premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex da quel computer vengono importate solo come note visibili a te. Ti aiutano a rivedere il lavoro, ma non creano né completano attività e non valgono come promesse.

Se le chat di Claude Code o Codex sono disattivate in The Machine o hai cancellato una chat, quel computer non la invia.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non modifichi le impostazioni. La tua Machine conserva solo un’impronta digitale di ogni accesso: una copia dei suoi dati non permette di accedere.
