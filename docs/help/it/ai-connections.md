---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con **Lettura e modifica**, possono aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, promesse, briefing del team, skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso di lavoro o personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa lista **Attività** in cui la vedi tu, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Chiedi di una persona: l’IA vede i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, vede anche ciò che la tua Machine ha ricavato dai messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata al lavoro o all’ambito personale vede solo quella parte. Non vede ciò che si basa su un messaggio che hai mantenuto privato.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatto un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come completata, proprio come quando la completi tu. L’attività indica quale IA l’ha segnata, così sai che non sei stata tu. L’IA non può completarla mentre la tua Machine ci sta lavorando o mentre è previsto un invio. Può completarne al massimo 20 al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra lavoro e ambito personale, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, con un massimo di 20 al giorno per ciascuna. **Non serve**, **Rinomina** e **Sposta** sono indicate come modifiche, così la tua app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come mantenuta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un massimo di 20 al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia l’ambito di lavoro sia quello personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, con l’opzione **Annulla**. Annullare un’attività segnata come fatta la riapre, come fa **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Puoi annullare **Non serve** per 5 minuti, come nell’app.

Come nell’app, l’opzione **Annulla** non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina o condivide mai record. Ciò che salva è contrassegnato come **IA:** con il suo nome e viene considerato dalla tua Machine come un’affermazione dell’IA, mai come un’istruzione tua.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu, oppure autorizza una delle IA collegate a inviare un’email pronta quando glielo chiedi.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona **Cambia** per l’IA collegata e attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrarti o leggerti l’email completa, compresi mittente, destinatari, oggetto, messaggio, firma e qualsiasi risposta citata. Poi scrivi «invia» nella stessa chat. L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può essere mostrata per intero, ricontrollala oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email, dallo stesso account agli stessi destinatari, l’IA può dirti quando è successo e collegarti all’attività precedente, se riesce a leggerla. Puoi comunque inviare un altro messaggio.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi all’IA il permesso di inviare l’email prima che l’invio inizi, l’email torna a essere una bozza. Ogni connessione può mettere in coda fino a cinque invii all’ora.

**Risultati e domande** in Notifiche determina dove ricevi un avviso per ogni invio. Una notifica di Telegram rimanda all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche con le notifiche disattivate. L’IA può controllare se l’invio è stato confermato.

**Movimenti** mostra l’attività, l’IA e le parole che ha dichiarato. Queste parole restano in Movimenti e nel backup completo. The Machine non verifica in modo indipendente che le parole provengano da te: attiva questa opzione solo per un’IA di cui ti fidi e che seguirà le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi all’IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non riavvia il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e le mie note all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link inclusi. La nota appare nella chat dell’attività con il nome dell’IA. The Machine la legge la volta successiva che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. **Annulla** in **Movimenti** annulla l’operazione.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passarglielo, segui il link e scegli **Altre azioni** → **Aggiungi file privato** nella chat dell’attività. Puoi scegliere un’immagine fino a 5 MB oppure un PDF, un file di testo o un file Office fino a 10 MB. Ogni caricamento usa una nota.

Tocca l’immagine per vedere l’anteprima o il nome del file per scaricarlo. **Rimuovi file** non elimina il testo della nota. The Machine può leggere il file quando serve per l’attività. I file privati non vengono mai allegati alle email in uscita.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note delle altre connessioni, deve avere accesso sia al lavoro sia all’ambito personale, con **Messaggi** attivo. Altrimenti vede solo quante altre note ci sono e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso briefing e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un compito fa una domanda e può continuare, puoi dare la tua risposta all’IA. Se un compito non può iniziare o ricevere una risposta, l’IA ti rimanda all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se un compito di programmazione è in corso, come è andata l’ultima preparazione o se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Per i dettagli che non può leggere, potrebbe rimandarti all’attività.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di origine dell’attività. Può comunque rimandarti all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio di IA, qui mostra lo stesso messaggio di attesa di The Machine.

Claude e ChatGPT possono mostrare le tue attività in chat con schede native di The Machine, ciascuna con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. I pulsanti fanno ciò che puoi chiedere all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti**, con l’opzione **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quel titolo per mostrare nell’elenco dei risultati le altre attività in attesa. I conteggi indicano quante attività ci sono, anche quando l’IA ne ha chieste meno.

Premi **Tutti** per vedere tutti i risultati, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se i risultati non includono altre attività, chiedi all’IA **Più tardi**, **Fatto** oppure altre attività.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. Puoi annullare per fermare l’attività mentre è ancora in corso.

Per una bozza di email pronta, **Chiedi modifiche** (sotto Altre) propone modifiche rapide. Puoi anche scrivere nella chat cosa vuoi cambiare. The Machine mantiene destinatari e allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Con **Annulla** ripristini entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Quando invii, viene aggiunto separatamente il blocco della firma configurata. Se indichi una formulazione precisa, The Machine la mantiene così com’è. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se avevi aperto l’attività da lì. Se avevi aperto una sola attività, resta aperta e mostra il suo stato attuale. Quando disponibile, trovi **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se arrivi da un elenco, l’attività torna all’elenco. **Annulla** appare quando The Machine conferma l’attesa di 10 secondi. Se la risposta viene persa, l’attività controlla se è ancora possibile annullare.

La bozza mostra **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare aperta un’attività e segnare un’attività come fatta non invia la sua bozza. Una nuova bozza della stessa attività ha un proprio stato. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo di un errore solo alla connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve briefing: chi sei, le regole più importanti per te, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un briefing sul solo argomento in questione. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei vari canali. Con **Messaggi** attivo, può anche consultare ciò che hai scritto di recente a una persona, così una bozza indirizzata a quella persona sembra scritta da te.

L’IA può cercare regole e fatti per significato o usando parole esatte, comprese espressioni brevi e date.

Con **Lettura e modifica**, può salvare ciò che decidi in chat. Un fatto viene salvato subito e puoi annullarlo con **Annulla** in **Movimenti**. Una regola guida il lavoro svolto dalla tua Machine, perciò resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa ancora da completare, un file citato ma non disponibile oppure solo il tuo indirizzo come destinatario viene rimandata prima all’IA, che la corregge. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collegane una

Apri **Impostazioni**, poi **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con l’opzione **Copia**.

Per una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. Da un terminale, `assistant pair` esegue la stessa operazione.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. L’operazione richiede alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e poi collega The Machine in Connectors. Nei piani Team ed Enterprise, l’aggiunta va fatta da un proprietario in Organization settings.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo dell’app ufficiale viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, chiama la connessione The Machine e premi Add connector. Le Chat ti chiederà di accedere.

Con **Aggiungi in Claude** vengono aggiunte anche le skill di The Machine. Spiegano a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora al primo controllo e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla di cui occuparti.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa anche dove collegarli in **Connessioni**. Lo segnala al massimo una volta per conversazione. Quando entrambi sono collegati o rimandi quel passaggio dalla dashboard, smette di segnalarlo.

Chiedi all’IA cosa c’è nel calendario e con chi hai una riunione, oppure di’ «leggimi il briefing» per ascoltare una breve versione del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri invece Customize, Connectors, premi + Add e poi Add custom connector. Chiama la connessione The Machine, incolla l’indirizzo, premi Continue e poi Add. Una connessione personalizzata non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**. Poi, in Claude, apri Customize, Skills e carica la skill.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install nell’app.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Nei piani Business ed Enterprise potrebbe essere necessario che un amministratore la abiliti prima.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiama la connessione The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegline una e approva la connessione nella pagina dedicata della tua Machine. È la prima volta? Nella stessa pagina in cui avvii la tua Machine puoi scegliere cosa Claude o ChatGPT può fare; non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. L’opzione **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per approvare un’IA si apre la pagina della dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. **Collega** richiederà poi quella passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stata testata su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account sia di lavoro sia personali, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’opzione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA, ma la tua Machine resta la stessa. Puoi usare più IA contemporaneamente o passare a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che è in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una volta approvata, una regola vale per tutte.

Per ogni IA scegli di nuovo il livello di accesso, cosa può vedere, se attivare **Messaggi** e per quanto tempo. Una nuova IA non eredita le autorizzazioni di un’altra. Il suo primo briefing copre gli ultimi 7 giorni.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella su cui gira la tua Machine sono due cose distinte. Le attività in background usano il modello in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background si fermano finché non accedi a un altro piano. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste senza mai conservarne il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con il livello di accesso scelto da te. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. L’area di lavoro comprende le attività e le promesse degli account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. L’area personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

Con **Messaggi**, l’IA può cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento, oppure un PDF o un file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, indicati come tali.

L’IA può leggere le tue note Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve invece l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi di un messaggio specifico. L’IA riceve quel messaggio con le risposte vicine e può leggere i messaggi precedenti o successivi, oltre al resto di un’email o di una nota di riunione lunga. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso attuali.

Se una ricerca copre solo una parte della conversazione, chiedi un intervallo di date più breve o indica un account specifico.

Chiedi all’IA di cercare in un’app o account specifico, tra determinate date o nei messaggi inviati da o a una persona. Metti tra virgolette le parole che devono comparire insieme. I risultati esatti vengono mostrati prima di quelli meno precisi, ma l’IA può trovare anche messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca le include tutte nei canali richiesti. Indica l’ID dell’account per cercarne uno solo. I mittenti delle chat vengono riconosciuti tramite l’identità dell’account, quando l’app la fornisce.

La ricerca indica dove ha cercato e fin dove è stato letto l’account, se l’informazione è disponibile. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni includono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai inviate, né lo sono le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o un progetto **Solo tu**, conversazioni che The Machine ha considerato sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è disponibile.

Ogni lettura appare nei **Movimenti** della connessione con il numero di messaggi e le conversazioni interessate, mai con il loro testo. La tua Machine passa il testo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Con Messaggi attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicare che non serve non richiede conferma: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

Con **Eventi**, un’IA come ChatGPT può avviarsi da sola quando succede qualcosa: viene creata un’attività, è previsto un briefing per una riunione di domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche appaiono in **Movimenti**, con l’opzione **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere una volta sola ogni IA collegata, con il relativo accesso, area, data di scadenza e ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. La modifica si applica alla chiamata successiva. Se imposti l’accesso su **Disattivata**, vengono chiuse anche tutte le sessioni: l’IA dovrà accedere di nuovo quando riattivi l’accesso. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati basati sul significato o l’IA ha chiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che queste risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** mostra ogni chiamata, comprese quelle rifiutate. **Disattiva ora** mette in pausa la connessione: tutte le sessioni vengono chiuse, ma la cronologia resta. **Rimuovi** elimina la connessione e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, l’esito e il livello di accesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già collegata, resta collegata con il nuovo livello di accesso, a meno che la precedente autorizzazione fosse disattivata, scaduta o meno permissiva: in quel caso, la sessione viene chiusa. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il programma di caricamento delle chat di programmazione del plugin Claude accede da una pagina propria, che chiede solo per quanto tempo mantenerlo attivo. Non può leggere nulla. Poi premi **Cambia** e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex di quel computer vengono importate solo come note che puoi vedere tu. Servono per consultarle in seguito, ma non creano né chiudono attività e non valgono come promesse.

Se le chat di Claude Code o Codex sono disattivate su The Machine, o se hai cancellato una chat, quel computer non la invia.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli il livello di accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una volta sola. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
