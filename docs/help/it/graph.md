---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le persone e i progetti associati.
- [Progetti](projects.md): quello che succede, nelle bacheche con le varie fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli trovati vengono mostrati entro 30 minuti.

## Torna al punto in cui eri

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un solo link per tornare indietro, sia da computer sia da telefono. Ti riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, per esempio **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima mostra i risultati della pagina, poi gli altri in **Altrove nel tuo Graph**.

Puoi anche descrivere chi o cosa cerchi, nella tua lingua: *fondatori di software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio o **Filtra le persone per “…”** e la tua Machine imposterà i filtri al posto tuo. Li vedrai sopra l’elenco, come qualsiasi altro filtro, così puoi controllare cosa ha capito.

Se non può filtrare per un criterio o non trova corrispondenze nel tuo Graph, te lo dice in una riga e applica gli altri criteri. Una nuova descrizione sostituisce i filtri impostati in precedenza. In **Team**, e senza un modello, il campo serve solo per cercare.

Il tuo modello riceve la frase e i valori dei filtri che hai impostato, come settori, tag e bacheche. Non riceve mai le persone, le organizzazioni o i progetti presenti nell’elenco.

## Aggiornamenti di oggi

Una riga discreta in cima a ogni elenco indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Tocca la riga per vedere chi e cosa è cambiato. Aprendo un nome, si apre la sua pagina con **Modifiche recenti** in primo piano. Un piccolo punto segnala ogni riga o riquadro della bacheca modificato oggi. Il conteggio include solo le modifiche fatte dalla tua Machine a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresenta per te, organizzazione, settore, paese, città, vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specialità, cosa rappresenta per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, per esempio *fondatore, CEO*. Il settore di una persona è quello della sua organizzazione. Lo stesso vale per paese e città, se non sono noti i suoi. **In contatto da** e **Nessun contatto da** accettano una data.

I filtri selezionati compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo o **Cancella** per rimuoverli tutti. Nei Progetti, l’elenco e la bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni si possono ordinare anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** svuota il campo.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner. **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, quelli di una persona compaiono nella sua pagina) e puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare in Contatti, insieme alla fonte: il suo contatto Google, un compleanno su Google Calendar (la routine dei compleanni lo salva per le persone con cui sei in contatto stretto), un’importazione da Facebook, i tuoi appunti o tu. **Modifica** permette di aggiungerlo o correggerlo: mese e giorno, e anche l’anno, se lo conosci. In quel caso, viene mostrata anche l’età.

La data inserita da te ha la precedenza su tutte le altre fonti e resta salvata. **Rimuovi** la elimina. Un contatto o un’importazione non la aggiunge di nuovo.

Se manca, **Aggiungi compleanno** nella sezione Campi permette di inserirla. La routine dei compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, nemmeno se il record è condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento di Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna in base alle intestazioni e ai contenuti. Puoi modificarle. Se il tuo modello può essere eseguito, controlla anche le colonne e indica brevemente quando non è sicuro. Vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi extra, nomi in maiuscolo, numeri di telefono nel formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarla com’è.
3. Controlla l’anteprima. Ogni riga è nuova, corrisponde a una già presente nel tuo Graph oppure viene ignorata, con una spiegazione. Una persona corrisponde se l’email coincide (altrimenti, se coincidono nome e organizzazione); un’organizzazione se coincidono sito web o nome; un progetto se coincide il nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Subito dopo, **Annulla** oppure **Annulla l’ultima importazione** dal menu di ordinamento annulla l’ultima importazione, se i record non sono stati modificati nel frattempo. Se l’annullamento sovrascriverebbe una correzione più recente, la tua Machine te ne spiega il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario, indicato come **Proprietario** nella sezione Insieme a te della pagina. Sei tu, a meno che tu non scelga una persona della tua Fleet di lavoro. Il filtro **Proprietario** mostra solo i record che ti appartengono. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a La mia, mostra ciò che i tuoi colleghi condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere l’elenco in base a chi ha condiviso il record, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. Quello che condividono loro compare sulla tua. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo contano una sola volta. Passa il cursore o tocca l’elenco abbreviato **via** per vedere chi l’ha condiviso.
