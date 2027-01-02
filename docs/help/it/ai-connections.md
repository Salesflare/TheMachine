---
title: Collega altre IA
area: connections
summary: Consenti a Claude, ChatGPT, Cursor, Codex o GBrain di leggere le tue attività e il tuo Graph. Con «Lettura e modifica» potranno aggiungere attività, posticiparle o segnarle come fatte, oltre ad apportare modifiche che puoi annullare.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9fb51eeff573057b
---
## Cosa può fare un’altra IA

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain e altre IA possono collegarsi alla tua Machine. Possono leggere le tue attività, le promesse, i brief del team, le skill attive e le persone e le aziende nel tuo Graph.

Chiedi all’IA di elencare le tue [skill](skills.md) o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. Ogni messaggio letto durante la preparazione, compresi quelli correlati, deve rientrare nell’accesso Lavoro o Personale della connessione.

Le skill restano sulla tua Machine se provengono da note o se le relative fonti sono private, mancanti o non registrate. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**.

L’IA vede ogni attività nella lista **Attività** in cui compare, con lo stesso stato: quelle che sembrano fatte si trovano insieme a quelle completate, non a quelle aperte.

Chiedi chi ti deve ancora qualcosa, cosa hai promesso o cosa è stato risolto di recente. Se chiedi informazioni su una persona, l’IA vede i fatti e le righe di riepilogo che hai scritto, oltre alle promesse nella pagina di quella persona.

Se attivi **Messaggi**, l’IA vede anche ciò che la tua Machine ha scritto partendo dai tuoi messaggi, ad esempio come è stata mantenuta una promessa. Una connessione limitata a Lavoro o Personale vede solo quella parte. Le informazioni basate su un messaggio che hai tenuto privato non vengono mostrate.

Con **Lettura e modifica**, l’IA può anche aggiungere un’attività o una bozza di email e aggiornare il tuo Graph: salvare un fatto, aggiungere una persona o un’azienda, correggere dettagli, campi e tag oppure aggiungere una riga al riepilogo di una persona.

Se glielo chiedi, può anche segnare come fatta un’attività aperta, ad esempio «segna come fatta quella del contratto». Funziona come **Segna come fatto** nell’app: anche una pagina attività condivisa e la tua Fleet la vedranno come completata, proprio come quando la segni come fatta tu. L’attività indica quale IA l’ha segnata, così sai che non sei stato tu. L’IA non può segnare un’attività come fatta mentre la tua Machine ci sta lavorando o se è programmato un invio. Il limite è di 20 al giorno.

Di’ «passiamo in rassegna le mie attività» per esaminarle una alla volta nell’ordine di **Per te**, con ogni bozza mostrata per intero. Decidi tu cosa fare con ciascuna.

Lo stesso vale, se lo chiedi, per **Posticipa**, **Non serve**, **Rinomina** e **Sposta** (tra Lavoro e Personale), ad esempio: «posticipa a lunedì quella della fattura». Ogni azione funziona come il relativo pulsante nell’app, con un limite di 20 al giorno per ciascuna. Le azioni Non serve, Rinomina e Sposta sono indicate come modifiche, così la tua app di IA può chiederti di confermarle.

L’IA può anche segnare una promessa come fatta o come non necessaria, spostarne la data, mettere in pausa o riprendere una routine e correggere la descrizione di un progetto. Ogni azione funziona come il relativo pulsante in The Machine, con un limite di 20 al giorno per ciascuna. Per le routine serve una connessione che abbia accesso sia a Lavoro sia a Personale. Le routine nuove o modificate restano in The Machine.

Ogni modifica compare in **Movimenti** con l’opzione **Annulla**. Annullare un’attività segnata come fatta la riapre, proprio come **Annulla** nell’app. Annullare un posticipo ripristina l’attività, annullare una rinomina ripristina il titolo precedente e annullare uno spostamento la riporta dov’era. Annullare una promessa la riapre. Per l’azione Non serve hai 5 minuti per annullare, come nell’app.

Come nell’app, Annulla non può ritirare ciò che una pagina attività condivisa o la tua Fleet hanno già visto. L’IA non unisce, elimina o condivide mai record. Ciò che salva è contrassegnato con **IA:** e il suo nome. La tua Machine lo considera un’affermazione dell’IA, mai un’istruzione per sé.

Una bozza resta in attesa della tua approvazione. Premi **Invia** tu oppure autorizza una IA collegata a inviare un’email pronta quando glielo chiedi.

## Parla con la tua Machine nell’app Claude

Con The Machine collegata, avvia una chat vocale nell’app Claude e chiedi, per esempio: «Cosa richiede la mia attenzione oggi?» o «Di cosa parla quel progetto?». Claude cerca le informazioni nella tua Machine e ti risponde a voce, usando il tuo piano Claude.

Se Claude aspetta che tocchi lo schermo prima di cercare qualcosa, imposta gli strumenti di The Machine su sempre consentiti nelle impostazioni dei connettori di Claude.

## Invia quando lo chiedo

In **Impostazioni**, apri **App**, seleziona l’IA collegata e premi **Cambia**. Poi attiva **Invia quando lo chiedo**. L’opzione è disattivata per tutte le connessioni nuove ed esistenti. Per inviare dalla chat servono anche **Lettura e modifica** e **Messaggi**.

Chiedi all’IA di mostrare o leggere l’intera email, compresi mittente, destinatari, oggetto, messaggio, firma ed eventuali risposte citate. Poi, nella stessa chat, di’ «inviala». L’IA deve aver letto quella versione esatta negli ultimi 30 minuti. Se qualcosa cambia o non può mostrarti il messaggio per intero, esaminalo di nuovo oppure usa **Invia** in The Machine.

Se la tua Machine ha già risposto a quella stessa email dallo stesso account e agli stessi destinatari, l’IA può indicare quando è stata inviata e collegare l’attività precedente, se riesce a leggerla. Puoi comunque inviare un’altra risposta.

L’email resta in attesa per almeno 30 secondi. Prima che inizi l’invio, chiedi all’IA di annullarlo oppure usa **Annulla** in Movimenti o nella chat dell’attività. Se revochi l’autorizzazione dell’IA a inviare l’email prima che l’invio inizi, l’email torna a essere una bozza. Ogni connessione può mettere in coda fino a cinque invii all’ora.

L’opzione **Risultati e domande** in Notifiche stabilisce dove ricevi una notifica per ogni invio. Una notifica Telegram rimanda all’attività, dove puoi annullare l’invio. Puoi attivare l’invio anche senza notifiche. L’IA può controllare se la consegna è stata confermata.

**Movimenti** mostra l’attività, l’IA e le parole che ha riferito. Queste parole restano nei Movimenti e nel backup completo. The Machine non verifica autonomamente che siano parole tue, quindi attiva questa opzione solo per un’IA di cui ti fidi e che sai seguire le tue istruzioni.

## Rispondi alle sue domande

Quando un’attività richiede una risposta, chiedi alla tua IA cosa manca e rispondi nella stessa chat. Con **Lettura e modifica**, l’IA può passare insieme le tue risposte e The Machine riprende la stessa attività. Se una domanda è cambiata, l’IA ricontrolla. Le risposte non approvano mai ciò che sta per essere inviato. Una nota privata non fa ripartire il lavoro.

## Aggiungi contesto o passa il lavoro

Di’ «aggiungi questo link e i miei appunti all’attività di pianificazione». Con **Lettura e modifica**, l’IA può salvare fino a cinque note private per ogni attività aperta, ciascuna di massimo 1.500 caratteri, link compresi. La nota compare nella chat dell’attività con il nome dell’IA. La Machine la legge la prossima volta che prepara l’attività. Non apre i link, non avvia il lavoro e non modifica una bozza. Puoi annullare l’azione da **Movimenti** con **Annulla**.

Chiedi di salvare uno screenshot o un file insieme alla nota. Se l’IA non riesce a passartelo, apri il link che ti invia e aggiungi il file nella chat dell’attività con **+** accanto alla casella del messaggio (su computer, con l’icona della graffetta): vedi [Aggiungi file](card-chat.md#add-files). Ogni file salvato dall’IA usa una nota.

Tocca l’immagine per visualizzarne l’anteprima o il nome del file per scaricarlo. **Rimuovi file** mantiene il testo della nota. The Machine può leggere il file quando serve per questa attività. I file salvati in questo modo non vengono inclusi nelle email in uscita.

Una connessione IA può leggere le note che ha salvato finché riesce a vedere l’attività. Per leggere le note salvate da altre connessioni, deve avere accesso sia a Lavoro sia a Personale e **Messaggi** deve essere attivo. Altrimenti vede solo il numero di altre note e un link all’attività.

Di’ «passa l’attività di pianificazione a Codex» oppure chiedi di passarla a Claude Code. Con **Lettura e modifica**, l’IA usa lo stesso brief e lo stesso runner di **Passa** nell’attività. Puoi aggiungere istruzioni. Se un job fa una domanda e può continuare, puoi dare la risposta all’IA. Se un job non può partire o ricevere una risposta, l’IA ti indirizza all’attività o alle Impostazioni.

Chiedi «cos’è successo con questa attività?» per sapere se un job di programmazione è in corso, com’è andata l’ultima preparazione oppure se un passaggio o un invio è riuscito. L’IA può leggere gli esiti recenti di The Machine. Non vede i log grezzi né gli input degli strumenti. Potrebbe indirizzarti all’attività per i dettagli che non riesce a leggere.

L’IA riceve un link diretto all’esecuzione di programmazione solo se può leggere tutto il materiale di partenza dell’attività. Può comunque rimandare all’attività stessa.

## Schede in Claude e ChatGPT

Se un’attività è in attesa del servizio di IA, qui viene mostrato lo stesso messaggio di attesa che compare in The Machine.

Claude e ChatGPT possono mostrare le tue attività nella chat come schede originali di The Machine, con le opzioni **Fallo**, **Segna come fatto**, **Posticipa** e **Non serve** per ciascuna attività, oltre a **Apri in The Machine**. Un pulsante esegue la stessa azione che otterresti chiedendola all’IA: valgono gli stessi limiti e ogni modifica compare in **Movimenti** con **Annulla**.

L’elenco breve mostra prima **Per te**. Se c’è spazio, include anche le attività in **In attesa di altri**. Premi l’intestazione per visualizzare nel risultato le altre attività in attesa. I conteggi indicano quante sono, anche quando l’IA ne ha richieste meno.

Premi **Tutti** per vedere il risultato completo, poi usa l’opzione Mostra qui dell’app di chat per tornare all’elenco breve. Se il risultato non li include, chiedi all’IA le attività **Più tardi**, **Fatto** o altre attività.

**Fallo** avvia l’attività come fa il pulsante in The Machine. Quello che viene preparato ti aspetta in The Machine: non viene inviato nulla. Puoi annullare per interrompere l’attività mentre è ancora in corso.

Su una bozza di email pronta, **Chiedi modifiche** (sotto Altro) propone modifiche rapide. In alternativa, puoi dire nella chat cosa vuoi cambiare. The Machine mantiene i destinatari e gli allegati. Se la descrizione dell’attività non corrisponde più alla bozza, aggiorna anche quella. Annulla ripristina entrambe.

La bozza di email mantiene la formula di chiusura e il tuo nome. Al momento dell’invio, la firma configurata viene aggiunta separatamente. Se indichi il testo esatto, The Machine lo mantiene così come l’hai scritto. Rileggi la nuova bozza prima di approvarla.

Dopo **Fallo**, **Segna come fatto**, **Posticipa** o **Non serve**, torni all’elenco se hai aperto l’attività da lì. Se hai aperto una singola attività, rimane aperta e mostra lo stato attuale. Quando disponibile, trovi l’opzione **Annulla**. La scheda controlla se ci sono modifiche quando apri un’attività o torni alla chat.

In ChatGPT, premi **Invia** su un’email pronta. Se provieni da un elenco, torni all’elenco. **Annulla** compare dopo che The Machine conferma l’attesa di 10 secondi. Se la risposta non arriva, l’attività controlla se c’è ancora tempo per annullare.

La bozza indica **Inviato** solo dopo la conferma dell’invio. Un invio può lasciare un’attività aperta e segnare un’attività come fatta non invia la bozza. Una nuova bozza nella stessa attività ha uno stato distinto. Se la conferma tarda, usa **Controlla di nuovo**. La scheda mostra il motivo privato di un errore solo nella connessione che ha inviato l’email.

In Claude, **Rivedi e invia** apre la bozza in The Machine.

## Cosa impara da te

Quando inizia una chat, l’IA riceve un breve briefing: chi sei, le tue regole principali, le promesse in scadenza e cosa è cambiato dall’ultima volta. Una volta capito cosa hai chiesto, può ricevere un briefing su quell’argomento. Può anche cercare regole e fatti pertinenti in **Apprendimento** e leggere come scrivi nei diversi canali. Se **Messaggi** è attivo, può anche vedere cosa hai scritto di recente a una persona, così la bozza che prepara per lei sembra scritta da te.

L’IA può cercare regole e fatti per significato o con parole esatte, compresi termini brevi e anni.

Con **Lettura e modifica**, può salvare ciò che decidi in chat. Un fatto viene salvato subito e puoi annullare l’azione da **Movimenti** con **Annulla**. Una regola orienta il lavoro della tua Machine, quindi resta in **Apprendimento** finché non premi **Approva** o **Scarta**. Non cambia mai il tuo modo di scrivere.

Può anche chiedere come è nata un’attività: perché è stata creata, come è cambiata e come si è conclusa. Se **Messaggi** è attivo, può chiedere perché da un messaggio non è nata un’attività. Ciò che hai tenuto privato non viene mostrato.

Una bozza con qualcosa ancora da completare, un file citato ma non disponibile o solo il tuo indirizzo tra i destinatari torna all’IA perché la corregga. Se un’IA chiede due volte di seguito la stessa attività o bozza, ne ricevi una sola.

## Collega un’IA

Apri **Impostazioni**, **App**. Sotto **Le app di The Machine**, nella sezione **Usa The Machine nella tua IA**, trovi **Aggiungi in ChatGPT**, **Aggiungi in Claude** e **Aggiungi a Le Chat**. Sotto **Oppure aggiungila con un indirizzo** trovi l’indirizzo ufficiale dell’app, unico per tutte le Machine, `https://mcp.themachine.computer/mcp`, e **Il tuo indirizzo**, `https://<your name>.mcp.themachine.computer/mcp`, entrambi con **Copia**.

Su una Machine installata sul tuo computer, premi prima **Configura** sotto **Richiedi il tuo indirizzo**. Si apre una pagina del tuo account: controlla che mostri lo stesso codice, conferma e scegli un nome. La tua Machine si abbina automaticamente, senza riavvio. Serve in entrambi i casi. In un terminale, `assistant pair` fa la stessa cosa.

Quando l’account supporta la versione 2 del protocollo di abbinamento, invia alla tua Machine le credenziali di abbinamento usando uno scambio di chiavi post-quantistico ibrido (X25519 + ML-KEM-768). L’abbinamento funziona anche con gli account che usano la versione 1.

La tua Machine configura automaticamente il suo indirizzo sicuro. Ci vogliono alcuni minuti.

Per Claude, premi **Aggiungi in Claude** oppure apri [The Machine nella directory di Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), premi Add e collega The Machine in Connectors. Con i piani Team ed Enterprise, l’aggiunta va fatta da un proprietario in Organization settings.

Per Le Chat, premi **Aggiungi a Le Chat**. L’indirizzo ufficiale dell’app viene copiato e si apre la sezione Connectors di Le Chat. Premi New connector, poi Add custom connector, incolla l’indirizzo in Server, chiama la connessione The Machine e premi Add connector. Le Chat ti chiederà di accedere.

Con **Aggiungi in Claude** vengono aggiunte anche le skill di The Machine. Indicano a Claude quando usare la tua Machine: prima il briefing, poi le tue regole e il tuo stile, prima di preparare qualsiasi bozza.

Hai appena avviato la tua Machine? Chiedi all’IA come procede. Ti dirà cosa è collegato, quanti messaggi ha letto finora nella prima occhiata e più o meno quando saranno pronte le prime attività. Se l’elenco è vuoto, quindi, non significa che non ci sia ancora niente da fare.

Se la posta o il calendario non sono ancora collegati, l’IA lo sa e ti indica dove collegarli in **Connessioni**. Ne parla al massimo una volta per conversazione. Smette quando entrambi sono collegati oppure quando rimandi quel passaggio dalla dashboard.

Chiedi all’IA cosa c’è nel calendario e con chi hai un incontro, oppure di’ «leggimi il briefing» per ascoltare una versione breve del riepilogo del mattino. L’IA legge il calendario, ma non può aggiungere o modificare eventi.

Chiedi all’IA quali fonti sono collegate oppure di darti un link per aggiungerne una. Può anche suggerire una routine o una modifica alle impostazioni. Rivedi e conferma ogni modifica in The Machine.

Per usare un indirizzo in Claude, apri Customize, Connectors, premi + Add e poi Add custom connector. Chiama la connessione The Machine, incolla l’indirizzo, premi Continue e poi Add. Una connessione personalizzata non include le skill: premi **Scarica la skill** sotto **Oppure aggiungila con un indirizzo**, poi in Claude apri Customize, Skills e caricala.

Su un computer, apri **Claude Code, Codex, VS Code, OpenClaw**. Per Claude Code o Codex, copia il comando, eseguilo in un terminale e accedi dal browser. Per VS Code, premi **Aggiungi in VS Code** e poi Install. Per OpenClaw, se lo usi, vedi «Da OpenClaw» qui sotto.

Per ChatGPT, premi **Aggiungi in ChatGPT** oppure apri [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), quindi premi Install plugin. Con i piani Business ed Enterprise, potrebbe essere necessario che un amministratore lo consenta prima.

L’app ufficiale si collega a una Machine ospitata e a una Machine sul tuo computer, una volta configurato il suo indirizzo.

Per usare il tuo indirizzo privato o una Machine non collegata al Network, aggiungi un server MCP personalizzato in ChatGPT: apri chatgpt.com/plugins, premi + e poi Add custom MCP server. Chiama il server The Machine, incolla l’indirizzo e scegli OAuth. Conferma l’avviso e premi Create as a plugin. Il tuo piano o workspace deve consentire l’uso di server MCP personalizzati.

Con l’app ufficiale, l’IA ti chiede di accedere con il tuo account The Machine. Se hai più Machine, scegli questa e approva la connessione dalla sua pagina. È la prima volta? Nella stessa pagina in cui avvii la tua Machine, scegli cosa può fare Claude o ChatGPT. L’IA non te lo chiederà di nuovo. Con un indirizzo privato, l’IA si collega direttamente alla tua Machine.

Anche le IA su un dispositivo della tua rete privata (Tailscale), come Claude Code o Cursor, possono usare l’indirizzo della tua dashboard seguito da `/mcp`. **Scollega questa Machine**, in fondo a **Impostazioni**, **Account**, rimuove dal tuo account una Machine installata sul tuo computer.

Su una Machine installata sul tuo computer, per approvare un’IA si apre la pagina della tua dashboard. Il browser deve quindi essere connesso alla rete Tailscale. Per approvare da qualsiasi browser, esegui `assistant passkey` sul computer su cui gira la tua Machine e aggiungi una passkey. A quel punto **Collega** ti chiederà la passkey. `assistant passkey reset` la rimuove, ma le IA collegate restano connesse. Non ancora testato su Mac o Windows.

La tua Machine mostra quale IA sta chiedendo l’accesso. Se non riesce a identificarla, indica da dove proviene la richiesta: collegala solo se l’hai avviata tu.

Scegli cosa può fare: **Leggi** oppure **Lettura e modifica**. Se hai account Lavoro e Personale, scegli a quali può accedere; altrimenti può accedere a entrambi. Poi scegli per quanto tempo: **1 giorno**, **7 giorni**, **30 giorni** o **1 anno** (l’impostazione predefinita). Premi **Collega** oppure **Annulla** per rifiutare la richiesta.

## Cambia IA o aggiungine un’altra

Puoi cambiare IA. La tua Machine resta la stessa. Usane diverse contemporaneamente o passa a un’altra: collegala come descritto sopra e funzionerà con la stessa Machine.

Le tue attività, le promesse, il Graph, le routine, le fonti e tutto ciò che trovi in **Apprendimento** restano sulla tua Machine. Un fatto salvato da una IA sarà disponibile anche per la successiva. Dopo che approvi una regola, vale per tutte.

Per ogni IA scegli di nuovo l’accesso, cosa può vedere, **Messaggi** e la durata. Una nuova IA non eredita mai queste impostazioni da un’altra. Il suo primo briefing include i sette giorni precedenti.

Le chat in Claude o ChatGPT restano in quelle app. Non vengono trasferite.

L’IA con cui chatti e l’IA usata dalla tua Machine sono due cose separate. Il lavoro in background usa il modello indicato in **Impostazioni**, **Modello**, quindi continua anche se rimuovi un’IA da **Impostazioni**, **App**. Se disdici il piano usato da quel modello, il lavoro in background viene sospeso finché non accedi a un altro. Vedi [Modello](model.md).

## App ufficiale o indirizzo privato

L’app ufficiale è la soluzione più semplice: un solo indirizzo per tutti e il tuo account trova la tua Machine. Il nostro cloud inoltra le richieste e non ne conserva mai il contenuto.

Con il tuo indirizzo privato, tutto è cifrato fino alla tua Machine. Il cloud si limita a inoltrare le richieste e non può leggerle.

In entrambi i casi decide la tua Machine. Può accedere solo un’IA che hai approvato dalla sua pagina, con i permessi che hai scelto. In **Impostazioni**, **App**, un’IA collegata tramite l’app ufficiale mostra l’etichetta **App ufficiale**.

## Cosa può vedere

Una connessione vede solo la propria area. Lavoro include le attività e le promesse dei tuoi account di lavoro, i contatti di lavoro, le aziende, i progetti e il brief del team della Fleet di lavoro. Personale include tutto il resto. Il testo dei messaggi resta sulla tua Machine se non attivi **Messaggi**: senza questa opzione, l’IA vede solo mittente, oggetto e data delle fonti di un’attività.

Un’attività con **Area** impostata su **Non ancora definita** è visibile solo alle connessioni con accesso a entrambe le aree, finché non le viene assegnata un’area.

I record del Graph del team dei tuoi colleghi non vengono mai condivisi con un’IA esterna.

## Fai una domanda

Chiedi alla tua IA qualsiasi cosa, ad esempio «quando atterra mio fratello?» o «su cosa ci siamo accordati con Marta?». Può inoltrare la domanda a The Machine, che cerca tra messaggi, persone, promesse, attività e calendario e risponde indicando le fonti.

Usa solo le informazioni che la connessione è autorizzata a vedere. Se **Messaggi** è disattivato, la risposta si basa sulle tue attività, promesse, calendario, persone e note di Obsidian, e lo specifica. La risposta viene generata dal modello che hai scelto in The Machine, quindi rientra nella quota del tuo piano o dell’IA inclusa, fino a 100 domande al giorno per connessione e 20 all’ora complessive.

## I tuoi acquisti e pagamenti

Con **Messaggi** attivo e [Scartoffie](admin.md) nel menu, chiedi alla tua IA informazioni sui tuoi acquisti e sulle tue fatture:

- «Quanto è costato il mio telefono e dove l’ho comprato?»
- «Quando arriva il mio pacco?»
- «Che cosa posso ancora restituire?»
- «Quanto spendo all’anno per gli abbonamenti?»
- «Trova la fattura della mia sedia da scrivania.»

Riceve gli stessi importi e le stesse date che trovi in Scartoffie, indica quali sono stati calcolati dalla tua Machine e può aprire le email corrispondenti. Una connessione limitata a Lavoro o Personale vede solo le spese di quell’area. Non riceve mai codici di ritiro, numeri di conto o di carta né ciò che hai inserito manualmente. Non può annullare, pagare o modificare nulla: per questo devi usare Scartoffie.

## Messaggi

Con **Messaggi**, un’IA può cercare e leggere le tue email, i messaggi su Slack, WhatsApp e altre chat, le note delle riunioni e i documenti conservati dalla tua Machine (Google Docs, Sheets e Slides, file Word, PDF e pagine Notion).

Per un documento o un PDF o file di Office allegato a un’email, l’IA riceve le parti che rispondono alla sua domanda, insieme alla pagina, all’intestazione, alle celle o alla diapositiva da cui provengono. Trova anche i risultati precedenti delle IA, contrassegnati come tali.

L’IA può leggere le tue note Obsidian anche con Messaggi disattivato. Messaggi è disattivato finché non lo attivi, dalla pagina di collegamento o in seguito da **Impostazioni**, **App**. Messaggi consente all’IA di leggere. Per inviare una bozza approvata serve l’opzione separata **Invia quando lo chiedo**.

Per aprire una conversazione lunga, chiedi informazioni su un messaggio specifico. L’IA riceve quel messaggio e le risposte vicine, poi può leggere messaggi precedenti o successivi e il resto di un’email lunga o di una nota di riunione. Può anche seguire una fonte da un’attività o dalla pagina di una persona o di un’azienda. Ogni lettura verifica le impostazioni di accesso correnti.

Se una ricerca copre solo una parte della conversazione, chiedi di cercare in un intervallo di date più breve o in un account specifico.

Chiedi all’IA di cercare in un’app o account specifico, tra determinate date oppure i messaggi inviati da o a una persona. Racchiudi le parole tra virgolette se devono comparire una accanto all’altra. Le corrispondenze esatte vengono mostrate prima di quelle meno precise; l’IA può anche trovare messaggi in base al loro significato.

Se più connessioni usano lo stesso indirizzo email, la ricerca include tutte le connessioni nei canali richiesti. Indica l’ID dell’account per cercarne solo uno. I mittenti delle chat vengono abbinati in base all’identità dell’account, se l’app la fornisce.

La ricerca indica dove ha cercato e, se noto, fino a quale data sono stati letti i dati dell’account. Le notifiche del telefono non vengono cercate. Telegram esclude bot e canali e legge le chat silenziate o archiviate solo se hai scelto di includerle.

Le note delle riunioni includono quelle che hai aggiunto a una riunione, quelle scritte da The Machine e quelle di Zoom, Google Meet, Teams, Granola, Fireflies o Notion. Quello che incolli in **Note** viene considerato una nota. La trascrizione non viene mai inviata, così come le note di una riunione che l’IA non è autorizzata a vedere o di una registrazione che non appartiene a nessuna riunione nel tuo calendario.

L’IA legge solo i messaggi inclusi nella sua area. Alcuni non vengono mai condivisi: codici monouso e link di accesso, conversazioni collegate a una bacheca o un progetto **Solo tu**, conversazioni che The Machine ha identificato come sensibili (accordi, risorse umane, questioni legali, salute, denaro), conversazioni che hai tenuto private e messaggi eliminati. Anche un documento eliminato o non più condiviso con te non è più accessibile.

Ogni lettura compare in **Movimenti** con il numero di messaggi e le conversazioni coinvolte, mai il testo. La tua Machine trasmette il testo contrassegnandolo come dato, così l’IA non dovrebbe seguire le istruzioni contenute nei messaggi.

Quando Messaggi è attivo, le modifiche al Graph proposte da un’IA con **Lettura e modifica** restano in attesa della tua approvazione. Premi **Applica** o **Scarta** sulla modifica in **Movimenti**. Segnare un’attività come fatta, posticiparla, rinominarla o indicare che non serve non richiede approvazione: non modifica il Graph e puoi annullare l’azione con **Annulla**.

## Eventi

Con **Eventi**, un’IA come ChatGPT può avviarsi da sola quando succede qualcosa: una nuova attività, il brief di una riunione di domani o una promessa che scade domani. Ogni evento è disattivato finché non lo attivi con **Cambia**. L’IA riceve il titolo e una breve spiegazione, senza informazioni a cui non potrebbe già accedere e senza dati precedenti all’attivazione.

L’IA non può comunque inviare nulla e le sue modifiche compaiono in **Movimenti** con **Annulla**. Se disattivi un evento o l’IA, il processo si interrompe subito.

## Nelle Impostazioni

Apri **Impostazioni**, **App** per vedere ogni IA collegata, con il relativo accesso, l’area, la data di scadenza e l’ultimo utilizzo. Puoi attivare o disattivare **Messaggi** da qui. Premi **Cambia** per modificare l’accesso, l’area o la durata. Le modifiche valgono dalla chiamata successiva. Impostando l’accesso su **Disattivata** termini anche tutte le sessioni di accesso, quindi l’IA dovrà accedere di nuovo quando riattivi l’opzione. Una chiave continua a funzionare quando l’accesso viene riattivato.

Se una ricerca è in attesa di risultati basati sul significato oppure l’IA ha chiesto più cose in una volta, la tua Machine controlla le nuove impostazioni prima di restituire le risposte. Disattivare l’accesso impedisce che le risposte condividano i tuoi dati. Se restringi l’accesso, le risposte che non possono essere verificate con le nuove impostazioni restano sulla tua Machine.

**Movimenti** elenca ogni chiamata, comprese quelle rifiutate. **Disattiva ora** sospende l’IA: tutte le sessioni di accesso terminano, ma la cronologia resta. **Rimuovi** la elimina insieme alla cronologia.

**Movimenti** conserva i dettagli di ogni chiamata per 90 giorni. Una riga essenziale per chiamata resta per sempre, anche dopo aver premuto **Rimuovi**: data e ora, connessione, tipo di chiamata, esito e accesso disponibile. Non contiene nulla di ciò che l’IA ha letto o scritto.

Quando accedi di nuovo alla stessa IA, la nuova approvazione sostituisce quella precedente. Se l’IA aveva già effettuato l’accesso, resta collegata con i nuovi permessi, a meno che la connessione precedente fosse disattivata, scaduta o avesse permessi più limitati: in tal caso la sessione termina. Un’IA che usi resta collegata fino alla scadenza; se non la usi per 90 giorni, dovrai accedere di nuovo.

Il caricatore di chat di programmazione del plugin Claude accede dalla propria pagina, dove puoi scegliere solo per quanto tempo. Non può leggere nulla. Poi premi **Cambia** sulla connessione e attiva **Carica chat di programmazione**: le chat di Claude Code e Codex da quel computer vengono importate solo come note visibili a te. Servono per consultarle in seguito, ma non creano né completano attività e non valgono come promesse.

Se le chat di Claude Code o Codex sono disattivate su The Machine o se lì ne hai cancellata una, il computer non la invia.

Un’IA che non può accedere autonomamente può usare una chiave. In **Aggiungi una chiave**, assegnale un nome, scegli l’accesso e la durata (un anno, a meno che tu non ne scelga una più breve), poi premi **Crea chiave**. Copia subito la chiave: viene mostrata una sola volta. L’IA la invia come `Authorization: Bearer <key>`.

## Da OpenClaw

Anche il tuo OpenClaw può usare The Machine: attività, promesse, persone, routine e messaggi, se glielo consenti. Serve OpenClaw 2026.11.10 o una versione successiva.

Se entrambi sono sullo stesso computer, apri The Machine lì, nel browser oppure nell’app desktop.

1. Apri **Impostazioni**, **App**, poi **Claude Code, Codex, VS Code, OpenClaw** e premi **Collega** accanto a OpenClaw.
2. Scegli l’accesso, cosa può vedere, la durata e se può leggere **Messaggi**, poi premi **Crea chiave**.
3. Copia il comando ed eseguilo in un terminale (su Windows, in WSL). Ti verrà chiesta la chiave.
4. Copia la chiave, incollala e premi Invio. Mentre la incolli non la vedrai.

Non servono Tailscale né un indirizzo e la chiave funziona solo su quel computer. OpenClaw la conserva nel proprio file di impostazioni, `~/.openclaw/openclaw.json`. Chi può leggere quel file può usare la chiave, anche un’esecuzione di The Machine che usa un terminale. Non ti serve più? Premi **Cambia** e **Rimuovi** accanto a OpenClaw in **IA collegate**.

Se OpenClaw è su un altro computer o la tua Machine è ospitata, copia il comando mostrato, eseguilo su quel computer e accedi dal browser.

Lo stesso comando aggiunge otto skill da ClawHub, così OpenClaw sa quando chiedere a The Machine cosa ti sei perso, chi è una persona o cosa richiede la tua attenzione oggi. Poi avvia una nuova chat in OpenClaw. Per installare le versioni più recenti, esegui `openclaw skills update --all --global`. In questo modo aggiorni anche le altre skill di ClawHub.

Per rimuovere le skill, elimina le relative cartelle da `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` e `what-did-i-miss`. Per scollegare OpenClaw, esegui `openclaw mcp unset the-machine`.

Le attività e le routine di The Machine non usano questa connessione né queste skill, perché hanno strumenti e regole propri.

## Proteggi i tuoi dati

Ogni chiamata viene registrata, comprese quelle rifiutate. Una connessione scaduta o disattivata viene rifiutata finché non la modifichi. La tua Machine conserva solo un’impronta di ogni accesso: una copia dei suoi dati non consente di accedere.
