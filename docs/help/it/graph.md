---
title: Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende per cui lavorano, con le persone e i progetti collegati.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati compaiono entro 30 minuti.

## Torna a dove eri

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un unico link per tornare indietro, sia da computer sia da telefono. Riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, per esempio **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima mostra i risultati della pagina, poi gli altri in **Altrove nel tuo Graph**.

Puoi anche descrivere nella tua lingua chi o cosa stai cercando: *fondatori di aziende software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio o **Filtra le persone per “…”** e la tua Machine imposta i filtri al posto tuo. I filtri compaiono sopra l’elenco come gli altri, così puoi vedere cosa ha capito.

Se non può filtrare in base a qualcosa, o non trova corrispondenze nel tuo Graph, te lo dice in una riga e applica comunque gli altri filtri. Una nuova descrizione sostituisce i filtri che avevi impostato. In **Team**, senza un modello, il campo serve solo per cercare.

Il modello riceve la tua frase e i valori dei filtri che hai impostato, come settori, tag e bacheche. Non riceve mai le persone, le organizzazioni o i progetti dell’elenco.

## Aggiornato oggi

Una breve riga in cima a ogni elenco indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Tocca la riga per vedere chi e cosa è cambiato. Toccando un nome si apre la relativa pagina con **Modifiche recenti** già aperto. Un puntino accanto a ogni riga o riquadro della bacheca indica le modifiche di oggi. Vengono conteggiate solo le modifiche apportate dalla tua Machine, a partire dalla mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresenta per te, organizzazione, settore, paese, città, grado di vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specializzazione, cosa rappresenta per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, per esempio *fondatore, CEO*. Il settore di una persona è quello della sua organizzazione. Anche il suo paese e la sua città corrispondono a quelli dell’organizzazione se i suoi non sono noti. Per **In contatto da** e **Nessun contatto da** puoi inserire una data.

I filtri scelti compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo oppure **Cancella** per rimuoverli tutti. Nei Progetti, l’elenco e la bacheca condividono un unico filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per grado di vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni si possono ordinare anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda che stai visualizzando come foglio di calcolo.

## Campi e tag

Nella sezione Campi della pagina di una persona, un’organizzazione o un progetto, fai clic su un valore per modificarlo. **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** svuota il campo.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi. Sul telefono, i tag di una persona compaiono nella sua pagina. Puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare in Contatti, insieme alla fonte: i suoi contatti Google, un compleanno in Google Calendar (la routine Compleanni lo salva per i contatti più stretti), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di inserirlo o correggerlo: mese e giorno e, se lo conosci, anche l’anno (in questo caso compare anche l’età).

La data inserita da te ha la precedenza su tutte le altre fonti e resta salvata. **Rimuovi** la elimina; un contatto o un’importazione non la aggiungerà di nuovo.

Se non è indicato, puoi aggiungerlo da **Aggiungi compleanno** nella sezione Campi. La routine Compleanni legge la stessa data che compare nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, neanche in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna, in base alle intestazioni e ai contenuti. Puoi modificarle. Se è disponibile un modello, le controlla anche lui e indica brevemente i casi su cui ha dubbi. Il modello vede solo le intestazioni, alcuni valori per colonna e le celle che non è stato possibile leggere con le regole.
2. Controlla le correzioni. **Rivedi** mostra i valori prima e dopo la correzione: spazi superflui, nomi scritti in maiuscolo, numeri di telefono nel formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel relativo dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag in una cella, una fase scritta in modo diverso e la stessa riga ripetuta. Deseleziona un tipo di correzione o una riga per lasciarli invariati.
3. Controlla l’anteprima. Per ogni riga, la tua Machine indica se è nuova, se corrisponde a un record già presente nel tuo Graph o se viene ignorata, e ne spiega il motivo. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome e un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

**Annulla** subito dopo l’importazione, oppure **Annulla l’ultima importazione** dal menu di ordinamento, per annullarla se i record non sono stati modificati nel frattempo. Se l’annullamento sovrascriverebbe una correzione successiva, la tua Machine te ne spiega il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: **Proprietario**, nella sezione Con te della relativa pagina. Il proprietario sei tu, a meno che tu non scelga qualcuno dalla tua Fleet di lavoro. **Proprietario** in Filtra mostra solo i record di cui sei proprietario. Ogni modifica compare nella cronologia del record.

## Team

**Team**, accanto a I miei, mostra i contenuti condivisi dai tuoi colleghi, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere l’elenco in base a chi ha condiviso il contenuto, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Le attività con i clienti vengono condivise con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. I loro contenuti compaiono anche nella tua Machine. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo contano una sola volta. Passa il puntatore o tocca l’elenco abbreviato **via** per vedere chi lo ha condiviso.
