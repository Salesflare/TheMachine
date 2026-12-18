---
title: Livelli di sicurezza
area: security
summary: Un solo selettore, Standard o Prudente, imposta le tue opzioni di sicurezza e privacy. L’amministratore di una Fleet di lavoro sceglie il livello per la Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Due livelli

Apri **Impostazioni**, poi **Sicurezza**.

- **Standard**: le impostazioni predefinite di oggi. Non cambia nulla.
- **Prudente**: impostazioni più restrittive, per quando vuoi meno dati sul telefono e meno condivisioni.

Un livello è un punto di partenza. Se poi cambi un’impostazione, il livello diventa **Personalizzato**. Scegli di nuovo un livello per ripristinare le impostazioni corrispondenti.

## Cosa cambia per te con Prudente

- **Testo nelle notifiche** disattivato: una notifica dice «Nuova attività» o «Pronta», non il contenuto dell’attività.
- **Proponi di salvare gli accessi** disattivato. I siti a cui hai effettuato l’accesso e che hai salvato restano disponibili finché non tocchi **Dimentica tutti gli accessi salvati**.
- **Cerca i contatti di lavoro**, **Proponi di condividere apprendimenti** e **Condividi cosa si chiede all’aiuto** disattivati.
- **Controlla quali dei miei contatti hanno una Machine** e **Lascia che mi trovi chi ha la mia email** disattivati.
- **Cosa possono chiedere altre Machine alla mia** impostato su **Disattivata**: niente pianificazioni con altre Machine. Scopri di più in [Amici e Network](friends.md#scheduling-with-other-machines).
- In una Fleet di famiglia, prima ti viene chiesto il permesso di condividere gli orari di disponibilità. Con gli amici, il contesto della riunione non viene condiviso.

Con Prudente, la cronologia viene conservata come con Standard: resta traccia di come la tua Machine ha svolto il lavoro finché non elimini ciò a cui si riferisce. È protetta sul disco allo stesso modo.

## Livello di una Fleet di lavoro

Il proprietario della Fleet o un amministratore lo sceglie nelle impostazioni della Fleet: in **Impostazioni** › **Account**, premi **Fleet**. Tutti i membri della Fleet vedono il livello. Quando è impostato su Prudente:

- Le risposte ai colleghi attendono la tua approvazione, senza nomi e solo se riguardano persone dei tuoi account di lavoro.
- Anche le presentazioni e i passaggi attendono la tua approvazione.
- Graph del team condivide le email dei clienti senza i relativi allegati.
- Le notifiche delle attività di lavoro non mostrano il testo.
- I contatti di lavoro non vengono cercati.
- La tua Machine non controlla i tuoi contatti sul Network e non permette di trovarti tramite email, a meno che tu non abbia attivato questa opzione personalmente.
- Tutti devono effettuare di nuovo l’accesso ogni 7 giorni.
- Un link d’invito funziona solo con l’indirizzo email a cui è stato inviato.

I membri possono scegliere impostazioni più restrittive della Fleet, ma non meno restrittive. Le loro scelte personali vengono conservate e si riattivano se la Fleet torna a Standard.

## Cosa non cambia

Niente viene condiviso senza la tua approvazione. Fallo e gli agenti di programmazione funzionano allo stesso modo. Per accedere serve sempre un codice dell’app di autenticazione o una passkey.
