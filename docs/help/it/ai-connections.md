---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle, segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non sono state registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui si trova nella tua lista **Attività**, con lo stesso stato: quelle che risultano fatte sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha scritto a partire dai tuoi messaggi, per esempio come è stata mantenuta una promessa. Una connessione solo Work o Personal vede solo quella parte, e non vede ciò che si basa su un messaggio che hai tenuto privato.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o quando è previsto un invio programmato. Può farlo al massimo 20 volte al giorno.

Di’ «esaminiamo le mie attività» per passarle in rassegna una per una nell’ordine di **Per te**, con ogni bozza completa. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere usata al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, così l’app IA può chiederti di confermarle.

L’IA può anche segnare una promessa come fatta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere usata al massimo 20 volte al giorno. Per le routine serve una connessione che veda sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Se annulli un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Puoi annullare l’azione Non serve per 5 minuti, come nell’app.

Come nell’app, Annulla non annulla ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai i record. Ciò che salva è contrassegnato con **IA:** seguito dal suo nome, e la tua Machine lo considera una sua affermazione, mai un’istruzione.

Una bozza resta in attesa finché non la leggi e premi Invia tu. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat, con schede di The Machine e i pulsanti **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendo all’IA: si applicano gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

Nell’elenco breve, **Per te** viene prima. Se c’è spazio, vengono mostrate anche le attività di **In attesa di altri**. Premi quell’intestazione per mostrare nel risultato eventuali altre attività in attesa. I conteggi indicano quante sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non le include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. Annulla la interrompe se è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone alcune modifiche rapide. Oppure puoi dire nella chat cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e mostra la nuova versione. Mantiene i destinatari e gli allegati, e sarai sempre tu a premere Invia. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra il risultato e **Annulla**. Le azioni che esegui tu sulla scheda non rientrano nel limite giornaliero dell’IA.

In ChatGPT, una bozza di email pronta viene mostrata nella scheda con **Invia**. L’email parte solo se premi il pulsante, e hai qualche secondo per **Annulla**. L’IA non può inviarla. In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e le novità dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei diversi canali. Se attivi **Messaggi**, può anche vedere cosa hai scritto di recente a una persona, così la bozza che le prepara sembra scritta da te.

L’IA può cercare regole e fatti per significato o usando le parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilisci nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa è successo. Se attivi **Messaggi**, può chiedere perché un messaggio non ha portato alla creazione di un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa ancora da compilare, un file citato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o la stessa bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambe le modalità. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento tramite uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura automaticamente il suo indirizzo sicuro. L’operazione richiede alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, è un proprietario ad aggiungerla nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora nella prima analisi e quando dovresti avere le prime attività. Se la lista è ancora vuota, non significa che non ci sia ancora nulla che richiede la tua attenzione.

Se la tua email o il tuo calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli in **Connessioni**. Te lo ricorda al massimo una volta per conversazione. Quando entrambi sono collegati, o se rimandi quel passaggio dalla dashboard, smette di ricordartelo.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi seleziona Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine installata sul tuo computer, una volta configurato il suo indirizzo.

Per il tuo indirizzo privato, o per una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e seleziona OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, seleziona questa e approvala nella pagina della tua Machine. Se è la prima volta, scegli cosa Claude o ChatGPT può fare nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della tua dashboard, quindi il browser deve essere connesso alla tua rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. A quel punto, **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti vedrà entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia o aggiungi un’IA

Puoi cambiare IA, ma la tua Machine resta la stessa. Usane diverse contemporaneamente oppure passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, promesse, il tuo Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche per la successiva. Una volta approvata, una regola vale per tutte.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il suo primo riepilogo prende in considerazione gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose distinte. Le attività in background vengono eseguite con il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background si interrompono finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti, e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste, senza mai memorizzarne il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato nella sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi su Slack, WhatsApp e altre chat, gli appunti delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un file PDF o Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con l’indicazione della pagina, dell’intestazione, delle celle o della diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se nella ricerca usi parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Gli appunti delle riunioni comprendono quelli che hai aggiunto tu, quelli scritti da The Machine e quelli di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato un appunto. Le trascrizioni non vengono mai inviate, né lo sono gli appunti di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai inviati: i codici monouso e i link di accesso, le conversazioni collegate a una bacheca o a un progetto **Solo tu**, quelle che The Machine ha giudicato sensibili (accordi, risorse umane, questioni legali, salute, denaro), quelle che hai tenuto private e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni interessate, mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Mentre Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede approvazione: non modifica nulla nel tuo Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: quando arriva una nuova attività, per preparare il riepilogo di una riunione prevista per domani o per una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e un breve motivo, ma nulla che non possa già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, l’esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una sola volta, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da lì. Premi **Cambia** per modificare l’accesso, l’area o la durata. La modifica si applica alla chiamata successiva. Se imposti l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso e l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando viene riattivata.

Se è in corso una ricerca per significato o l’IA ha richiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** mette in pausa l’IA e termina tutte le sessioni di accesso, ma ne conserva la cronologia. **Rimuovi** elimina l’IA e la relativa cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, il risultato e l’accesso concesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se quell’IA aveva già effettuato l’accesso, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in quel caso, la sessione termina. Le IA che usi restano collegate fino alla data di scadenza; se non ne usi una per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non permette di aprire nulla.
