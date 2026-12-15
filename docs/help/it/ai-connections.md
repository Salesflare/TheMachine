---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, posticiparle, segnarle come completate e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3e251d3116fe8174
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, inclusi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

Vede ogni attività nella stessa sezione in cui compare nel tuo elenco **Attività**, con lo stesso stato: quelle completate compaiono insieme a quelle completate, non tra quelle aperte.

Chiedi chi deve ancora darti qualcosa, cosa hai promesso o cosa si è risolto di recente. Chiedi di una persona e l’IA vedrà i fatti e le frasi di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivo, vede anche cosa ha scritto la tua Machine a partire dai tuoi messaggi, ad esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella parte, e non vede ciò che si basa su un messaggio che hai tenuto privato.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una frase al riepilogo di una persona.

Se glielo chiedi, può anche segnare come completata un’attività aperta, ad esempio: «segna come completata quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno completata, proprio come quando la completi tu. Nell’attività è indicato quale IA l’ha completata, così sai che non sei stato tu. Non può completare un’attività mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può farlo al massimo 20 volte al giorno.

Di’ «rivediamo le mie attività» per esaminarle una alla volta, a partire dalla più urgente, con la bozza per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app e può essere usata al massimo 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta vengono indicate come modifiche, così la tua app IA può chiederti prima di confermarle.

Può anche segnare una promessa come completata o come non necessaria, spostarne la data, sospendere o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine e può essere usata al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti**, con l’opzione **Annulla**. Annullare un’attività segnata come completata la riapre, proprio come **Annulla** nell’app. Annullare un posticipo ripristina la scadenza precedente, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento riporta l’attività dov’era. Annullare una promessa la riapre. Per Non serve puoi annullare l’azione per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet ha già visto. Non uniscono, eliminano né condividono mai i record. Ciò che salvano viene contrassegnato con **IA:** seguito dal loro nome, e la tua Machine lo considera una loro affermazione, mai una tua istruzione.

Una bozza resta in attesa finché non la leggi e non premi tu Invia. Un’IA collegata non invia mai messaggi e non svolge mai al posto tuo il lavoro di un’attività.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L’IA può cercare regole e fatti per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che concordi nella chat. Un fatto viene salvato subito e puoi annullarlo da **Movimenti**. Una regola guida il lavoro svolto dalla tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con un campo da compilare, un file citato ma non disponibile o solo il tuo indirizzo personale viene rimandata all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o la stessa bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Serve per entrambi i metodi. Da un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di associazione, invia alla tua Machine la credenziale di associazione usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’associazione funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora al primo controllo e più o meno quando saranno disponibili le tue prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richieda la tua attenzione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e anche a una Machine sul tuo computer, una volta che ha il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non presente nel Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire i server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva l’accesso dalla pagina della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine; non te lo chiederà di nuovo. Con l’indirizzo privato, l’IA raggiunge direttamente la tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu questa operazione.

Scegli cosa può fare, **Leggi** o **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la connessione.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA. La tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e lavorerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche per la successiva. Una regola vale per tutte una volta che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo copre gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro. Scopri di più su [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi, decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine finché non attivi **Messaggi**: senza questa opzione, un’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e di altre app, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file di Word, PDF, pagine di Notion).

Per un documento o un PDF o file Office allegato a un’email, riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti dell’IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, nella pagina in cui colleghi l’IA o in seguito da **Impostazioni**, **App**. Può solo leggere: non invia, elimina o contrassegna mai nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca tramite parole chiave.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha giudicato sensibili (accordi commerciali, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare in **Movimenti**, con il numero di messaggi e le conversazioni consultate, mai il testo. La tua Machine trasmette il testo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph di un’IA con **Lettura e modifica** attendono la tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: una nuova attività, il briefing per una riunione di domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione del motivo, niente che non potesse già leggere e mai informazioni precedenti all’evento.

Non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti**, con **Annulla**. Se disattivi un evento o l’IA, l’evento si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, insieme al suo accesso, alla sua area, alla data di scadenza e all’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. La modifica sarà applicata alla chiamata successiva. Impostare l’accesso su **Disattivata** termina anche tutte le sessioni, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave torna a funzionare quando l’accesso è riattivato.

Se è in corso una ricerca per significato o l’IA ha chiesto più cose contemporaneamente, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce di condividere i tuoi dati nelle risposte. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le chiamate, anche quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per ogni chiamata resta per sempre, anche dopo **Rimuovi**: quando è avvenuta, quale connessione, che tipo di chiamata, il risultato e l’accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già una sessione attiva, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (1 anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una volta sola. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale di ogni accesso, quindi una copia dei suoi dati non permette di aprire nulla.
