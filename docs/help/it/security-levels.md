---
title: Livelli di sicurezza
area: security
summary: Un solo interruttore, Standard o Prudente, imposta le tue preferenze di sicurezza e privacy. L’amministratore di una Fleet di lavoro sceglie un livello per la Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Due livelli

Apri **Impostazioni**, poi **Sicurezza**.

- **Standard**: le impostazioni predefinite di oggi. Non cambia nulla.
- **Prudente**: più restrittivo, se vuoi meno contenuti sul telefono e condividere meno.

Un livello è un punto di partenza. Se poi modifichi un’impostazione, il livello diventa **Personalizzato**. Scegli di nuovo un livello per ripristinare le impostazioni. Standard non riattiva mai la condivisione degli apprendimenti o degli argomenti dell’aiuto con il team di The Machine: puoi farlo solo tu con **Aiuta a migliorare The Machine**.

## Cosa cambia per te con Prudente

- **Testo nelle notifiche** disattivato: una notifica dice «Nuova attività» o «Pronta», non cosa dice l’attività.
- **Proponi di salvare gli accessi** disattivato. I siti a cui hai effettuato l’accesso e che hai salvato restano finché non tocchi **Dimentica tutti gli accessi salvati**.
- **Cerca i contatti di lavoro** disattivato; non vengono inviati apprendimenti né argomenti dell’aiuto al team di The Machine.
- **Controlla quali dei miei contatti hanno una Machine** e **Lascia che mi trovi chi ha la mia email** disattivati.
- **Cosa possono chiedere altre Machine alla mia** impostato su **Disattivata**: niente pianificazione con altre Machine. Scopri di più in [Amici e Network](friends.md#scheduling-with-other-machines).
- In una Fleet di famiglia, prima ti viene chiesto se condividere gli orari di disponibilità. Con gli amici, il contesto delle riunioni viene rifiutato.

Prudente conserva la tua cronologia come Standard: i dettagli sul lavoro svolto dalla tua Machine restano finché non elimini ciò a cui si riferiscono, protetti su disco allo stesso modo.

## Il livello di una Fleet di lavoro

Chi possiede o amministra la Fleet lo sceglie nelle impostazioni della Fleet: in **Impostazioni** › **Account**, premi **Fleet**. Tutti nella Fleet lo vedono. Quando è impostato su Prudente:

- Le risposte ai colleghi aspettano la tua approvazione, senza nomi e solo per le persone dei tuoi account di lavoro.
- Anche le presentazioni e i passaggi aspettano la tua approvazione.
- Il Graph del team condivide le email dei clienti senza i relativi allegati.
- Le notifiche delle attività di lavoro non mostrano il testo.
- I contatti di lavoro non vengono cercati.
- La tua Machine non controlla i tuoi contatti sul Network e non permette di trovarti tramite email, a meno che tu non abbia attivato queste opzioni.
- Tutti devono effettuare di nuovo l’accesso ogni 7 giorni.
- Un link di invito funziona solo per l’indirizzo email a cui è stato inviato.

I membri possono scegliere impostazioni più restrittive di quelle della Fleet, ma non meno restrittive. Le loro scelte vengono conservate e tornano attive se la Fleet passa di nuovo a Standard.

## Uguale per entrambi i livelli

Niente viene inviato senza la tua approvazione. Con Fallo e con gli agenti di programmazione tutto funziona allo stesso modo. Per accedere serve sempre un codice di autenticazione o una passkey.
