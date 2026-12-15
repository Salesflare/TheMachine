---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con Lettura e modifica, di aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 0429939625fb6154
---
## Cosa può fare un'altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all'IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, inclusi quelli correlati, deve rientrare nell'accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le loro fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L'IA vede ogni attività nell'elenco **Attività** in cui compare, con lo stesso stato: quelle che sembrano fatte sono tra quelle completate, non tra quelle aperte.

Con **Lettura e modifica**, può anche aggiungere un'attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Può anche segnare come fatta un'attività aperta, se glielo chiedi, per esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell'app: anche una pagina attività condivisa e la tua Fleet la vedono come fatta, proprio come quando la segni fatta tu. L'attività indica quale IA l'ha segnata, così sai che non sei stata tu. Non può segnare un'attività come fatta mentre la tua Machine ci sta lavorando o se è previsto un invio programmato. Può farlo al massimo 20 volte al giorno.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell'app, al massimo 20 volte al giorno. Le modifiche Non serve, Rinomina e Sposta vengono segnalate come modifiche, così la tua app IA può chiederti prima di confermarle.

Può anche segnare una promessa come fatta o non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ognuna funziona come il relativo pulsante in The Machine, al massimo 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con l'opzione **Annulla**. Annullare un'attività segnata come fatta la riapre, come fa **Annulla** nell'app. Annullare un posticipo ripristina l'attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov'era. Annullare una promessa la riapre. Puoi annullare Non serve per 5 minuti, come nell'app.

Come nell'app, Annulla non può revocare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L'IA non unisce, elimina né condivide mai record. Ciò che salva viene contrassegnato con **IA:** e il suo nome; la tua Machine lo considera un'affermazione dell'IA, mai un'istruzione per te.

Una bozza resta in attesa finché non la leggi e premi tu Invia. Un'IA collegata non invia mai messaggi e non svolge mai al posto tuo il lavoro di un'attività.

## Cosa apprende da te

Quando avvii una chat, l'IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall'ultima volta. Una volta capito cosa hai chiesto, può ricevere un riepilogo solo su quell'argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi in ogni canale.

L'IA può cercare regole e fatti per significato o usando le parole esatte, inclusi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che definite nella chat. Un fatto viene salvato subito e puoi annullarlo in **Movimenti**. Una regola guida il lavoro della tua Machine, quindi resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non modifica mai il tuo modo di scrivere.

Può anche chiedere come è nata un'attività: perché è stata creata, come è cambiata e cosa ne è stato. Con **Messaggi** attivo, può chiedere perché da un messaggio non è nata un'attività. Ciò che hai mantenuto privato resta escluso.

Una bozza con qualcosa da completare, un file citato ma non disponibile o che contiene solo il tuo indirizzo viene rimandata all'IA perché la corregga. Se un'IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un'IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l'indirizzo ufficiale dell'app, uguale per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavviarsi. Questo passaggio serve in entrambi i casi.

Se l'account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L'abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), quindi premi Connect. Con i piani Team ed Enterprise, è l'amministratore a doverla aggiungere nelle impostazioni dell'organizzazione.

Hai appena avviato la tua Machine? Chiedi all'IA come procede. Ti dice cosa è collegato, quanti messaggi ha letto finora nella prima analisi e più o meno quando saranno disponibili le prime attività. Se a quel punto l'elenco è vuoto, non significa che non ci sia ancora nulla che richieda il tuo intervento.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile, prima di scrivere qualsiasi cosa. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Customize, Skills e caricala.

Per usare un indirizzo in Claude, invece, apri Customize, Connectors, premi + Add, poi Add custom connector. Assegna il nome The Machine, incolla l'indirizzo, premi Continue e poi Add.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore la autorizzi prima.

L'app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer una volta che ha il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Assegna il nome The Machine, incolla l'indirizzo e scegli OAuth. Conferma l'avviso e premi Create as a plugin. Il tuo piano o spazio di lavoro deve consentire l'uso di server MCP personalizzati.

Con l'app ufficiale, l'IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva la richiesta nella pagina della tua Machine. Con l'indirizzo privato, l'IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo nella tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l'indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove nuovamente dal tuo account una Machine installata sul tuo computer.

La tua Machine mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, mostra da dove proviene la richiesta: collegati solo se hai appena avviato tu la procedura.

Scegli cosa può fare, **Leggi** o **Lettura e modifica**. Se hai sia un account Work sia uno Personal, scegli cosa può vedere. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno**. Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## App ufficiale o indirizzo privato

L'app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne salva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrarlo e non può leggerlo.

In entrambi i casi decide la tua Machine. Può accedere solo un'IA che hai approvato nella sua pagina, con il livello di accesso che hai scelto. In **Impostazioni**, **App**, le IA collegate tramite l'app ufficiale mostrano **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, l'IA vede le fonti di un'attività solo per mittente, oggetto e data.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un'IA esterna.

## Messaggi

**Messaggi** consente a un'IA di cercare e leggere le tue email, le chat di Slack, WhatsApp e altre app, oltre ai documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file Office allegato a un'email, l'IA riceve le parti che rispondono alla sua domanda, con l'indicazione della pagina, del titolo, delle celle o della slide da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L'IA può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi nella pagina in cui colleghi l'IA o in seguito da **Impostazioni**, **App**. Può solo leggere: non invia, elimina né contrassegna nulla.

L'IA può trovare un messaggio in base al suo significato, anche se la ricerca usa parole diverse. Cerca per parole chiave quando la ricerca per significato non è disponibile o richiede troppo tempo.

Legge solo i messaggi della sua area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o a un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai mantenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è accessibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni coinvolte, mai con il loro testo. La tua Machine passa il testo all'IA contrassegnandolo come dato, così l'IA non dovrebbe seguire eventuali istruzioni scritte in un messaggio.

Quando Messaggi è attivo, le modifiche al Graph di un'IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un'attività come fatta, posticiparla, rinominarla o segnarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare con **Annulla**.

## Eventi

**Eventi** consente a un'IA, come ChatGPT, di avviarsi da sola quando succede qualcosa: viene creata una nuova attività, c'è un briefing per una riunione prevista per domani o una promessa scade domani. Ogni evento è disattivato finché non lo attivi da **Cambia**. L'IA riceve il titolo e una breve spiegazione, niente che non possa già leggere e mai informazioni precedenti all'evento.

L'IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivando un evento o l'IA, l'esecuzione si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA che si è collegata, una sola volta, con il relativo accesso, l'area, la data di scadenza e l'ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente da qui. Premi **Cambia** per modificare l'accesso, l'area o la durata. Le modifiche si applicano alla richiesta successiva. Impostando l'accesso su **Disattivata**, termini anche tutte le sessioni di accesso: l'IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando la riattivi.

Se una ricerca è in attesa dei risultati per significato o l'IA ha chiesto più cose insieme, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivare l'accesso impedisce che le risposte condividano i tuoi dati. Se restringi l'accesso, le risposte che non possono essere verificate in base alle nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca tutte le richieste, anche quelle rifiutate. **Disattiva ora** mette in pausa l'IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni richiesta per 90 giorni. Una riga essenziale per ogni richiesta resta per sempre, anche dopo aver premuto **Rimuovi**: quando è avvenuta, quale connessione, il tipo di richiesta, l'esito e l'accesso disponibile. Non contiene nulla di ciò che l'IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l'IA era già connessa, resta collegata con il nuovo accesso, a meno che quello precedente non fosse disattivato, scaduto o più limitato: in tal caso, la sessione termina. Un'IA che usi resta collegata fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un'IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l'accesso e la durata, quindi premi **Crea chiave**. Copia la chiave subito: viene mostrata una volta sola. L'IA la invia come `Authorization: Bearer <key>`.

## Proteggi il tuo account

Ogni richiesta viene registrata, anche quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un'impronta digitale per ogni accesso, quindi una copia dei suoi dati non consente di accedere.
