---
title: Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di ciò che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): le attività in corso, organizzate in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu sono subito visibili. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati compaiono entro 30 minuti.

## Torna a dove eri

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un solo link per tornare indietro, sia da computer sia da telefono. Ti riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, come **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. I risultati presenti nella pagina vengono mostrati per primi, gli altri sotto **Altrove nel tuo Graph**.

Oppure descrivi chi o cosa stai cercando, con parole tue: *fondatori di aziende software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio oppure **Filtra le persone per «…»**: la tua Machine imposta i filtri per te. Li trovi sopra l’elenco, come qualsiasi altro filtro, così puoi vedere cosa ha capito.

Se non può applicare un filtro o non trova corrispondenze nel tuo Graph, te lo dice in una riga e applica comunque gli altri filtri. Una nuova descrizione sostituisce i filtri già impostati. In **Team**, senza un modello, il campo serve solo per cercare.

Il tuo modello riceve la frase e i valori dei filtri che hai impostato, come settori, tag e bacheche. Non riceve mai i dati delle persone, delle organizzazioni o dei progetti nell’elenco.

## Aggiornato oggi

Una breve nota in cima a ogni elenco indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Toccalo per vedere chi e cosa è cambiato. Si apre la pagina della persona, con **Modifiche recenti** aperto. Un piccolo punto contrassegna ogni riga e riquadro della bacheca modificati oggi. Il conteggio include solo le modifiche fatte dalla tua Machine, a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresenta per te, organizzazione, settore, paese, città, grado di vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specializzazione, cosa rappresenta per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, per esempio *fondatore, CEO*. Il settore di una persona corrisponde a quello della sua organizzazione. Lo stesso vale per il paese e la città, se non sono noti quelli della persona. **In contatto da** e **Nessun contatto da** accettano una data.

I filtri selezionati compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo oppure **Cancella** per rimuoverli tutti. Nei Progetti, l’elenco e la bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento cambia l’ordine dell’elenco. Persone e Organizzazioni si possono ordinare per grado di vicinanza, contatto più recente o meno recente e nome. Organizzazioni anche per dimensioni. Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** svuota il campo.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti gli elementi di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi. Sul telefono, i tag di una persona compaiono nella sua pagina. Puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare sotto Contatti, insieme alla fonte: i suoi contatti Google, un compleanno in Google Calendar (la routine Compleanni lo salva per le persone con cui hai più confidenza), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di impostarlo o correggerlo: mese e giorno, e anche l’anno se lo conosci. In quel caso, compare anche l’età.

La data inserita da te ha la precedenza su tutte le altre fonti e resta salvata. **Rimuovi** la elimina; non verrà aggiunta di nuovo dai contatti o da un’importazione.

Se non c’è un compleanno, puoi aggiungerlo con **Aggiungi compleanno** sotto Campi. La routine Compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, nemmeno nei record condivisi.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, importa un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna, in base alle intestazioni e ai dati, e ti permette di modificarle. Se il tuo modello è disponibile, controlla anche le colonne e indica brevemente i casi in cui non è sicuro. Vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra una accanto all’altra, prima e dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono in formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarla invariata.
3. Controlla l’anteprima. Ogni riga è nuova, corrisponde a un elemento già presente nel tuo Graph oppure viene saltata, con una spiegazione. Una persona viene riconosciuta dall’indirizzo email, oppure da nome e organizzazione; un’organizzazione dal sito web o dal nome; un progetto dal nome.
4. **Importa** aggiunge i nuovi elementi e aggiorna quelli corrispondenti. Le celle vuote non modificano nulla.

Puoi usare **Annulla** subito dopo l’importazione oppure **Annulla l’ultima importazione** sotto il menu di ordinamento, se quei record non sono stati modificati nel frattempo. Se l’operazione sovrascriverebbe una correzione successiva, la tua Machine ti spiega perché e non la esegue. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: **Proprietario** sotto Con te nella relativa pagina. Sei tu, a meno che tu non scelga una persona della tua Fleet di lavoro. **Proprietario** nei filtri mostra solo gli elementi di cui sei proprietario. Ogni modifica compare nella cronologia.

## Team

**Team**, accanto a **I miei**, mostra ciò che i tuoi colleghi condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere i risultati in base a chi li ha condivisi, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi lì resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. Quello che condividono loro compare nella tua. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo contano una sola volta. Passa il cursore sull’elenco abbreviato **via** o toccalo per vedere chi l’ha condiviso.
