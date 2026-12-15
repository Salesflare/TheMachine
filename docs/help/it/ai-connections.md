---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con Lettura e modifica possono anche aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: d486f1023aaa4903
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella posizione in cui compare nel tuo elenco **Attività**, con lo stesso stato: quelle che sembrano completate sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica** può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Può anche segnare come completata un’attività aperta quando glielo chiedi, per esempio «segna come completata quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come completata tu. L’attività indica quale IA l’ha segnata, così sai che non sei stata tu. L’IA non può segnarla come completata mentre la tua Machine ci sta lavorando o mentre è programmato un invio, e può farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Lavoro e Personale, quando lo chiedi, per esempio: «posticipa a lunedì quella della fattura». Ognuna di queste azioni funziona come il relativo pulsante nell’app, fino a un massimo di 20 volte al giorno per ciascuna. Le azioni Non serve, Rinomina e Sposta vengono indicate come modifiche, così la tua app IA può chiederti di confermarle prima.

L’IA può anche segnare una promessa come completata o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, fino a un massimo di 20 volte al giorno per ciascuna. Per le routine serve una connessione che possa vedere sia Lavoro sia Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come completata, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna com’era; annullando una rinomina, viene ripristinato il titolo precedente; annullando uno spostamento, l’attività torna al posto di prima. Annullando una promessa, la riapri. Per Non serve, puoi usare Annulla per 5 minuti, proprio come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva viene contrassegnato con **IA:** e il suo nome, e la tua Machine lo considera una sua affermazione, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai messaggi e non svolge mai il lavoro di un’attività al posto tuo.

## Cosa impara da te

Quando avvii una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Dopo aver capito cosa hai chiesto, può ricevere un riepilogo solo su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere il tuo modo di scrivere in ogni canale.

L’IA può cercare regole e fatti per significato o con le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che stabilisci nella chat. Un fatto viene salvato subito, con **Annulla** in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato resta escluso.

Una bozza con qualcosa ancora da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata all’IA perché la corregga. Se un’IA chiede la stessa attività o bozza due volte di seguito, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’unico indirizzo dell’app ufficiale valido per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve per entrambe le modalità.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connect. Con i piani Team ed Enterprise, deve aggiungerla un proprietario nelle impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora durante la prima analisi e quando dovrebbero comparire le prime attività. Se l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede la tua attenzione.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare invece un indirizzo in Claude, apri Customize, Connectors, premi + Add, poi Add custom connector. Chiamalo The Machine, incolla l’indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer, una volta che questa ha un indirizzo.

Per il tuo indirizzo privato o per una Machine che non si trova sul Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi +, poi Add custom MCP server. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più di una Machine, scegli questa e poi approvala dalla pagina della tua Machine. Con l’indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta facendo la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegala solo se l’hai appena avviata tu.

Scegli cosa può fare: **Leggi** o **Lettura e modifica**. Se hai account sia Lavoro sia Personale, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per interrompere la procedura senza collegarla.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA. La tua Machine resta la stessa. Usane diverse contemporaneamente oppure passa a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA dopo che l’hai approvata.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo considera gli ultimi 7 giorni.

Le tue chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Le attività in background usano il modello indicato in **Impostazioni**, **Modello**, quindi continuano anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, le attività in background vengono sospese finché non accedi a un altro piano. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è il modo più semplice: un unico indirizzo per tutti, e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è crittografato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con l’accesso che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro comprende le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personale comprende tutto il resto. Il testo dei messaggi resta sulla tua Machine a meno che tu non attivi **Messaggi**: senza questa opzione, l’IA vede le fonti di un’attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app di messaggistica, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF, pagine Notion).

Per un documento o un PDF o file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, con la pagina, il titolo, le celle o la diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, indicati come tali.

L’IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, dalla pagina in cui colleghi l’IA o più tardi in **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina o segna nulla.

L’IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Legge solo i messaggi della propria area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare nei **Movimenti** dell’IA, con il numero di messaggi e le conversazioni interessate, ma mai il testo. La tua Machine fornisce il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph fatte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come completata, posticiparla, rinominarla o contrassegnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e **Annulla** ripristina l’azione.

## Eventi

**Eventi** consente a un’IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: una nuova attività, il briefing di una riunione previsto per domani o una promessa in scadenza domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve quindi il titolo e una breve spiegazione, niente che non potesse già leggere e mai informazioni precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivando un evento o l’IA, l’evento si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere tutte le IA che si sono collegate, ciascuna una sola volta, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare e disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. La modifica si applica alla richiesta successiva. Impostando l’accesso su **Disattivata**, termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo dopo che lo avrai riattivato. Una chiave torna a funzionare quando l’accesso viene riattivato.

Se una ricerca attende risultati basati sul significato o l’IA ha chiesto più cose in una volta, la tua Machine controlla le nuove impostazioni prima di inviare le risposte. Disattivando l’accesso, impedisci che quelle risposte condividano i tuoi dati. Se limiti l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni richiesta, comprese quelle rifiutate. **Disattiva ora** mette in pausa l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** elimina l’IA insieme alla sua cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo **Rimuovi**: data e ora, connessione, tipo di richiesta, esito e accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con il nuovo livello di accesso, a meno che quello precedente fosse disattivato, scaduto o più limitato: in tal caso, la sessione termina. Un’IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata, poi premi **Crea chiave**. Copia subito la chiave: verrà mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggi la tua Machine

Ogni richiesta viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso, quindi una copia dei suoi dati non consente di accedere.
