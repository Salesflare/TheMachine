---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle o segnarle come fatte, oltre ad apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i briefing del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono dalle note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa lista **Attività** in cui la vedi tu, con lo stesso stato: quelle che risultano fatte sono tra quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Se chiedi di una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche quello che la tua Machine ha ricavato dai tuoi messaggi, per esempio come si è mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella parte. Non vede ciò che si basa su un messaggio che hai mantenuto privato.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag, oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come fatta, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o se è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta, nell’ordine di **Per te**, con ogni bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale, se glielo chiedi, per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal. Per esempio: «posticipa quella della fattura a lunedì». Ognuna funziona come il relativo pulsante nell’app, fino a 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, quindi l’app di IA può chiederti prima di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica appare in **Movimenti**, dove puoi **Annulla**rla. Se annulli un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Se annulli una posticipazione, l’attività torna com’era; se annulli una rinomina, ripristini il titolo precedente; se annulli uno spostamento, riporti l’attività dov’era. Annullando una promessa, la riapri. Per l’azione Non serve puoi usare Annulla per 5 minuti, proprio come nell’app.

Come nell’app, Annulla non annulla ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide record. Ciò che salva è contrassegnato con **IA:** e il suo nome. La tua Machine lo tratta come un’informazione fornita dall’IA, mai come un’istruzione da parte tua.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività in chat, con le schede di The Machine e i pulsanti **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** su ciascuna, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica appare in **Movimenti**, dove puoi **Annulla**rla.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante ce ne sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se nel risultato mancano delle attività, chiedi all’IA **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività proprio come il pulsante in The Machine. Ciò che prepara resta in attesa in The Machine, senza essere inviato. Puoi annullare per fermare l’attività mentre è ancora in corso.

Su una bozza email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. Oppure puoi dire in chat cosa cambiare. The Machine riscrive solo il testo della bozza e mostra la nuova versione. Mantiene i destinatari e gli allegati, e l’invio resta a carico tuo. Annulla ripristina la bozza precedente.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una sola attività, resta aperta e mostra lo stato aggiornato. Quando disponibile, trovi **Annulla**. La scheda verifica se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su una bozza email pronta. Se venivi da un elenco, l’attività torna all’elenco. **Annulla** appare quando The Machine conferma il periodo di attesa di 10 secondi. Se la risposta non arriva, l’attività verifica se è ancora possibile annullare l’invio.

L’attività indica **Inviato** solo dopo la conferma dell’invio. Se la conferma tarda, usa **Controlla di nuovo**. Se l’invio non è riuscito, l’attività ne indica il motivo, se l’invio è partito da quella connessione. In Claude, **Rivedi e invia** apre la bozza in The Machine. L’IA non può inviarla.

## Cosa impara da te

Quando inizi una chat, l’IA riceve un breve briefing: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Dopo aver capito cosa hai chiesto, può ricevere un briefing limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ciascun canale. Se attivi **Messaggi**, può anche consultare ciò che hai scritto di recente a una persona, così la bozza che le invia sembra scritta da te.

L’IA può cercare regole e fatti per significato o con le parole esatte, anche usando termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilite in chat. Un fatto viene salvato subito e puoi **Annulla**rlo in **Movimenti**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è risultato. Se attivi **Messaggi**, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con campi da completare, un file menzionato ma non allegato o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA richiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: verifica che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve per entrambi i metodi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento continua a funzionare anche con gli account che usano la versione 1.

La tua Machine configura quindi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, l’aggiunta deve essere fatta da un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e quando dovrebbero essere pronte le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede la tua attenzione.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e ti indica dove collegarli in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando li hai collegati entrambi, o hai rimandato quel passaggio dalla dashboard, smette di ricordartelo.

Chiedi all’IA cosa c’è nel calendario e con chi hai un appuntamento, oppure di’ «leggimi il briefing» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Esamini e confermi ogni modifica in The Machine.

La skill di The Machine spiega a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di preparare una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Assegna il nome The Machine, incolla l’indirizzo, premi Continue e poi Add.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi seleziona Install.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e, una volta configurato il suo indirizzo, anche a una Machine installata sul tuo computer.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Assegna il nome The Machine, incolla l’indirizzo e seleziona OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e poi approva la connessione nella pagina della tua Machine. È la prima volta? Nella stessa pagina da cui avvii la Machine scegli cosa può fare Claude o ChatGPT. Non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, quando approvi un’IA si apre la pagina della tua dashboard, quindi quel browser deve essere connesso alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui è in esecuzione la tua Machine e aggiungi una passkey. Con **Collega** verrà richiesta la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano connesse. Non è ancora stato testato su Mac o Windows.

La tua Machine indica quale IA sta richiedendo l’accesso. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti può vedere entrambi. Scegli poi per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta senza concedere l’accesso.

## Cambia o aggiungi un’IA

Puoi cambiare IA. La tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte una volta che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita queste impostazioni da un’altra. Il primo briefing copre i 7 giorni precedenti.

Le tue chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello selezionato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano associato a quel modello, le attività in background vengono sospese finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account individua la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto viene cifrato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato nella relativa pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al briefing del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**. Se è disattivato, l’IA vede le fonti di un’attività solo in base a mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, le note delle riunioni e i documenti che la tua Machine conserva (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un file PDF o Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

Può leggere anche le note di Obsidian quando Messaggi è disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna mai nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Le note delle riunioni sono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Anche ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, così come le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso; le conversazioni collegate a una bacheca o a un progetto **Solo tu**; le conversazioni che The Machine ha giudicato sensibili (affari, risorse umane, questioni legali, salute, denaro); le conversazioni che hai mantenuto private e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura appare in **Movimenti** con il numero di messaggi e le conversazioni consultate, mai con il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: queste azioni non modificano il Graph e puoi annullarle con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa: viene creata una nuova attività, c’è un briefing per una riunione di domani o una promessa è in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla. Le sue modifiche appaiono in **Movimenti**, dove puoi **Annulla**rle. Disattivando un evento o l’IA, l’esecuzione si interrompe immediatamente.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, una volta sola, con i relativi permessi, area, data di scadenza e ultimo utilizzo. Da lì puoi attivare o disattivare **Messaggi**. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche si applicano alla chiamata successiva. Impostando l’accesso su **Disattivata**, vengono chiusi anche tutti gli accessi e l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando riattivi l’accesso.

Se una ricerca è in attesa di risultati per significato o l’IA ha richiesto più cose insieme, prima di restituire le risposte la tua Machine verifica le nuove impostazioni. Disattivando l’accesso, impedisci che le risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate secondo le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutti gli accessi vengono chiusi, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di chiamata, esito e permessi. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se quell’IA era già connessa, resta connessa con i nuovi permessi, a meno che la precedente autorizzazione fosse disattivata, scaduta o avesse permessi più limitati: in quel caso, l’accesso viene chiuso. Un’IA che usi resta connessa fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli i permessi e la durata (1 anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia la chiave subito: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di accedere.
