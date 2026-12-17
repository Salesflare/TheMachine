---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph e, con **Lettura e modifica**, di aggiungere attività, posticiparle o segnarle come fatte e apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0167c1e2be5d1b71
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Tutti i messaggi letti durante la preparazione, compresi quelli correlati, devono rientrare nell’accesso Work o Personal della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non sono state registrate. Una risposta è privata se il suo thread è collegato a un progetto **Solo tu**.

L’IA vede ogni attività nella stessa sezione in cui si trova nel tuo elenco **Attività**, con lo stesso stato: quelle completate compaiono tra quelle completate, non tra quelle aperte.

Chiedi chi ti deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Se chiedi di una persona, l’IA vede le informazioni e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Con **Messaggi** attivato, vede anche ciò che la tua Machine ha ricavato dai messaggi, per esempio come è stata mantenuta una promessa. Una connessione limitata a Work o Personal vede solo quella sezione. Non vede ciò che si basa su un messaggio che hai mantenuto privato.

Con **Lettura e modifica**, può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un’informazione, aggiungere una persona o un’azienda, correggere dettagli, campi e tag o aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, per esempio: «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così puoi vedere che non sei stato tu. Non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o mentre è programmato l’invio, e può farlo al massimo 20 volte al giorno.

Di’: «Esaminiamo le mie attività» per passarle in rassegna una alla volta, nell’ordine di **Per te**, mostrando per intero ogni bozza. Decidi tu cosa fare con ciascuna.

Lo stesso vale per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** tra Work e Personal, quando lo chiedi: «posticipa a lunedì quella della fattura». Ognuna funziona come il relativo pulsante nell’app, per un massimo di 20 volte al giorno. Le azioni Non serve, Rinomina e Sposta sono contrassegnate come modifiche, così l’app IA può chiederti di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ognuna funziona come il relativo pulsante in The Machine, per un massimo di 20 volte al giorno. Per le routine serve una connessione che possa vedere sia Work sia Personal. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con **Annulla**. Annullando un’attività segnata come fatta, la riapri, proprio come con **Annulla** nell’app. Annullando un posticipo, l’attività torna disponibile; annullando una rinomina, ripristini il titolo precedente; annullando uno spostamento, la riporti dov’era. Annullando una promessa, la riapri. Per l’azione Non serve puoi usare Annulla per 5 minuti, come nell’app.

Come nell’app, Annulla non ritira ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina né condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione per te.

Una bozza resta in attesa finché non la leggi e premi Invia. Un’IA collegata non invia mai messaggi e non svolge mai un’attività al posto tuo.

## Schede in Claude e ChatGPT

Claude e ChatGPT possono mostrare le tue attività nella chat con schede originali di The Machine, ognuna con **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve**, oltre a **Apri in The Machine**. Un pulsante fa ciò che faresti chiedendolo all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, mostra anche le attività di **In attesa di altri**. Premi quell’intestazione per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante attività ci sono, anche se l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se nel risultato non ci sono le attività che cerchi, chiedi all’IA **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come farebbe il pulsante in The Machine. Ciò che viene preparato resta in attesa in The Machine: non viene inviato nulla. Annulla interrompe il lavoro se è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (in Altro) propone modifiche rapide. In alternativa, puoi dire nella chat cosa vuoi cambiare. The Machine riscrive solo il testo della bozza e ti mostra la nuova versione. Mantiene i destinatari e gli allegati; dovrai comunque premere Invia tu. Annulla ripristina la bozza precedente.

Dopo aver premuto un pulsante, la scheda mostra cosa è successo e include **Annulla**. Le azioni che esegui tu sulla scheda non rientrano nel limite giornaliero dell’IA.

In ChatGPT, una bozza di email pronta compare nella scheda con **Invia**. L’email viene inviata solo quando premi il pulsante, e hai qualche secondo per **Annulla**. L’IA non può inviare messaggi. In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizi una chat, l’IA riceve un breve riepilogo: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Quando sa cosa hai chiesto, può ricevere un riepilogo limitato a quell’argomento. Può anche cercare regole e informazioni pertinenti in **Apprendimento** e leggere come scrivi in ciascun canale. Con **Messaggi** attivato, può anche consultare ciò che hai scritto di recente a una persona, così la bozza che prepara per lei rispecchia il tuo modo di scrivere.

L’IA può cercare regole e informazioni per significato o usando le parole esatte, anche termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi nella chat. Un’informazione viene salvata subito e puoi annullare l’operazione da **Movimenti**. Una regola guida il lavoro svolto dalla tua Machine, quindi resta in attesa in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere com’è nata un’attività: perché è stata creata, come è cambiata e cosa ne è stato. Con **Messaggi** attivato, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai mantenuto privato resta fuori.

Una bozza con un campo ancora da compilare, un file menzionato ma non disponibile o solo il tuo indirizzo come destinatario viene rimandata prima all’IA, che la corregge. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine** trovi **Aggiungi in ChatGPT** e **Aggiungi in Claude**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo unico dell’app ufficiale per ogni Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura**, sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina da sola, senza riavvio. Serve in entrambi i casi. Da un terminale, `assistant pair` fa la stessa cosa.

Se l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi ibrido post-quantistico (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura poi da sola il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/directory/the-machine), poi premi Connetti. Con Team ed Enterprise, un proprietario lo aggiunge in Impostazioni dell’organizzazione.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora al primo passaggio e più o meno quando saranno disponibili le prime attività. Se in quel momento l’elenco è vuoto, non significa che non ci sia ancora nulla che richiede la tua attenzione.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e sa dove collegarli, in **Connessioni**. Lo menziona al massimo una volta per conversazione. Quando entrambi sono collegati, o quando rimandi quel passaggio dalla dashboard, smette di ricordartelo.

Chiedi all’IA cosa c’è in calendario e con chi hai un incontro, oppure di’: «Leggimi il riepilogo» per ascoltare una breve versione del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere né modificare eventi.

Chiedi all’IA quali fonti sono collegate o di mandarti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Esamina e conferma ogni modifica in The Machine.

La skill di The Machine indica a Claude quando usare la tua Machine: prima il riepilogo, poi le tue regole e il tuo stile prima di preparare una bozza. Premi **Scarica** accanto a **skill di Claude**, poi in Claude apri Personalizza, Skill e caricala.

Per usare un indirizzo con Claude, apri invece Personalizza, Connettori, premi + Aggiungi e poi Aggiungi connettore personalizzato. Chiamalo The Machine, incolla l’indirizzo, premi Continua e poi Aggiungi.

Su un computer, apri **Claude Code, Codex, VS Code**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code**, poi seleziona Installa.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), poi premi Installa plugin. Con Business ed Enterprise, potrebbe essere necessario che un amministratore lo autorizzi prima.

L’app ufficiale raggiunge una Machine ospitata e anche una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine che non è sulla Network, aggiungi invece un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Aggiungi server MCP personalizzato. Chiamalo The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Crea come plugin. Il tuo piano o spazio di lavoro deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e poi approva la richiesta dalla pagina dedicata della tua Machine. È la prima volta? Scegli cosa può fare Claude o ChatGPT nella stessa pagina in cui avvii la tua Machine. Non ti verrà chiesto di nuovo. Con l’indirizzo privato, l’IA raggiunge direttamente la tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per approvare un’IA si apre la pagina della dashboard, quindi quel browser deve essere connesso alla tua rete Tailscale. Per approvarla da un qualsiasi browser, esegui `assistant passkey` sul computer su cui è installata la tua Machine e aggiungi una passkey. A quel punto **Collega** richiede la passkey. `assistant passkey reset` la rimuove; le IA collegate restano collegate. Non è ancora stato testato su Mac o Windows.

La tua Machine ti mostra quale IA sta inviando la richiesta. Se non riesce a identificarla, ti mostra da dove proviene la richiesta: collegala solo se hai appena avviato tu la procedura.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Work e Personal, scegli cosa può vedere; altrimenti li vede entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta senza concedere l’accesso.

## Passa a un’altra IA o aggiungine una

Puoi cambiare IA. La tua Machine resta la stessa. Puoi usare più IA contemporaneamente o passare a un’altra: collegala come descritto sopra e potrà usare la stessa Machine.

Le tue attività, promesse, Graph, routine, fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un’informazione salvata da un’IA sarà disponibile anche alla successiva. Una regola vale per tutte le IA una volta che l’hai approvata.

Per ogni IA, scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo riepilogo copre i 7 giorni precedenti.

Le tue chat in Claude o ChatGPT restano in quell’app. Non vengono trasferite.

L’IA con cui chatti e quella usata dalla tua Machine sono due cose diverse. Il lavoro in background usa il modello selezionato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se annulli il piano usato da quel modello, il lavoro in background si interrompe finché non accedi a un altro piano. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un unico indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne memorizza il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare i dati e non può leggerli.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con le autorizzazioni che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria sezione. Work include le attività e le promesse dei tuoi account di lavoro, le persone, le aziende e i progetti di lavoro, oltre al brief del team della tua Fleet di lavoro. Personal include tutto il resto. Il testo dei messaggi resta sulla tua Machine, a meno che tu non attivi **Messaggi**: senza questa opzione, un’IA vede solo mittente, oggetto e data delle fonti di un’attività.

I record del Graph del team dei tuoi colleghi non vengono mai inviati a un’IA esterna.

## Messaggi

**Messaggi** consente a un’IA di cercare e leggere le tue email, i messaggi di Slack, WhatsApp e altre chat, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento, un PDF o un file Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, insieme alla pagina, all’intestazione, alle celle o alla diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

Può leggere le tue note di Obsidian anche con Messaggi disattivato. Messaggi resta disattivato finché non lo attivi, nella pagina in cui colleghi l’IA oppure più tardi da **Impostazioni**, **App**. L’IA può solo leggere: non invia, elimina né contrassegna nulla.

L’IA può trovare un messaggio in base al significato, anche se la ricerca usa parole diverse. Se la ricerca per significato non è disponibile o richiede troppo tempo, cerca per parole chiave.

Le note delle riunioni includono quelle che hai aggiunto a un incontro, quelle scritte da The Machine e quelle provenienti da Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Ciò che incolli in **Note** viene considerato una nota. Le trascrizioni non vengono mai condivise, né vengono condivise le note di una riunione che l’IA non può vedere.

L’IA legge solo i messaggi della propria sezione. Alcuni non vengono mai condivisi: i codici monouso e i link di accesso, i thread collegati a una bacheca o a un progetto **Solo tu**, quelli che The Machine ha riconosciuto come sensibili (accordi, risorse umane, questioni legali, salute, denaro), i thread che hai mantenuto privati e i messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più disponibile.

Ogni lettura compare nei **Movimenti** dell’IA con il numero di messaggi e i thread consultati, mai il testo. La tua Machine passa il testo all’IA contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute in un messaggio.

Quando Messaggi è attivato, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua conferma. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicarla come non necessaria non richiede conferma: non modifica nulla nel tuo Graph e puoi annullare l’operazione con **Annulla**.

## Eventi

**Eventi** consente a un’IA come ChatGPT di avviarsi da sola quando succede qualcosa, per esempio quando viene creata un’attività, prima di una riunione del giorno dopo o quando una promessa è in scadenza il giorno dopo. Ogni evento è disattivato finché non lo attivi da **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza informazioni che non potrebbe già leggere e senza mai ricevere dati precedenti all’evento.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Disattivare un evento o l’IA lo interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere una volta sola ogni IA collegata, con il relativo accesso, la sezione autorizzata, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** direttamente qui. Premi **Cambia** per modificare l’accesso, la sezione o la durata. Le nuove impostazioni si applicano alla chiamata successiva. L’accesso **Disattivata** termina anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando lo riattivi. Una chiave continua a funzionare quando la riattivi.

Se una ricerca è in attesa dei risultati per significato o l’IA ha chiesto più cose contemporaneamente, prima di restituire le risposte la tua Machine controlla le nuove impostazioni. Disattivare l’accesso impedisce a queste risposte di condividere i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** mostra ogni chiamata, anche quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo **Rimuovi**: indica quando è avvenuta, quale connessione è stata usata, il tipo di chiamata, il risultato e l’accesso concesso. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova autorizzazione sostituisce quella precedente. Se l’IA era già connessa, resta connessa con il nuovo accesso, a meno che l’autorizzazione precedente fosse disattivata, scaduta o più limitata: in tal caso, la sessione termina. Un’IA che usi resta connessa fino alla data di scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Un’IA che non può accedere da sola può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (un anno, a meno che tu non scelga un periodo più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una volta sola. L’IA la invia come `Authorization: Bearer <key>`.

## Proteggiti

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta digitale per ogni accesso, quindi una copia dei suoi dati non permette di accedere.
