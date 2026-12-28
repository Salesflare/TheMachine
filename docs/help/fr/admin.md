---
title: Administratif
area: graph
summary: Ce que vous avez commandé, ce qui peut encore être retourné, ce qui est sous garantie, vos abonnements et contrats, et tous vos achats, à partir de vos e-mails.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Administratif** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Elle reste privée : rien n’est partagé avec une équipe ou une Fleet.

Votre Machine repère les commandes, factures, reçus, colis et garanties dans vos e-mails, puis rassemble les informations correspondantes sur une seule ligne. Vous n’avez rien à remplir.

## Contenu de la page

- **En route** : les colis qui ne sont pas encore arrivés, ceux à récupérer en priorité, avec la date annoncée par le magasin et un lien de suivi lorsqu’il est fourni par le transporteur. Un colis dont personne n’a parlé pendant un mois disparaît de cette liste.
- **Retour possible** : la date limite de retour, avec les retours les plus urgents en premier. Si un e-mail indique seulement « 30 jours après la livraison », la date est calculée et précisée sur la ligne.
- **Sous garantie** : la date de fin de garantie, avec la garantie et la facture accessibles en un clic.
- **Abonnements et contrats** : vos paiements récurrents, avec la prochaine échéance, le prix et le coût annuel total. Les éléments qui demandent votre attention le plus rapidement apparaissent en premier : un essai qui se termine, une date limite de résiliation ou une hausse de prix.
- **Tous les achats** : les plus récents en premier. Recherchez par article, magasin, numéro de commande ou numéro de série.

Sélectionnez une ligne pour voir les informations disponibles et l’e-mail qui les indique. Vous pouvez aussi ouvrir les fichiers associés depuis cette ligne.

Au début, votre Machine analyse progressivement les e-mails de l’année écoulée, en commençant par les deux derniers mois. Avec votre propre forfait ChatGPT, cela prend un ou deux jours. Avec l’IA incluse, quelques semaines. La page indique la progression et quand le reste sera disponible.

## Abonnements

La liste rassemble ce que votre Machine a repéré dans vos e-mails et ce que la routine **Abonnements et essais** a trouvé, sans doublons. Les contrats d’énergie, d’eau, d’Internet et de téléphone y figurent aussi, avec votre consommation si elle apparaît sur la facture annuelle.

Ouvrez un abonnement, puis sélectionnez **Garder** ou **Résilier**. Votre choix est aussi enregistré dans la tâche de la routine : ce que vous gardez ici ne vous sera pas redemandé là-bas, sauf si le prix change. **Résilier** ouvre la page de résiliation du fournisseur ou crée un brouillon pour lui demander de résilier. Le message ne sera envoyé que si vous l’envoyez.

Un abonnement qui a pris fin ou pour lequel les paiements ont cessé disparaît automatiquement de la liste.

## Quand quelque chose ne va pas

Sélectionnez ✕ sur une ligne, ou ouvrez-la et sélectionnez **Incorrect**. Dans les listes au-dessus de **Tous les achats**, l’élément est retiré uniquement de cette liste. Dans **Tous les achats**, c’est l’achat entier qui est retiré. Il ne réapparaît pas, même si de nouveaux e-mails arrivent. **Annuler** le restaure.

**Je ne sais pas** indique ce que vous pouvez vérifier vous-même. Ouvrez la ligne :

- Aucun e-mail ne confirme la livraison : indiquez la date limite de retour.
- Vous n’avez reçu qu’une facture, d’un expéditeur qui ne vous a jamais rien envoyé d’autre : appuyez sur **C’est à moi** ou sur **Incorrect**.

Si la devise d’un montant n’est pas clairement indiquée, le symbole figurant dans l’e-mail est conservé, comme $24.00, sauf si les autres commandes passées dans ce magasin ou le pays permettent de déterminer de quel dollar il s’agit.

## Colis en retard

Lorsqu’un colis a au moins trois jours de retard par rapport à la date annoncée par le magasin et que celui-ci ne vous a pas écrit depuis, une tâche vous est proposée pour demander où il est. Elle se ferme automatiquement à l’arrivée du colis ou lorsque le magasin vous écrit.

Une facture n’est jamais indiquée comme payée sans reçu ni autre preuve. Si vous supprimez un e-mail, les informations qui en proviennent sont également supprimées.

Vous pouvez aussi lui poser des questions, par exemple : « Où ai-je acheté mon téléphone et combien m’a-t-il coûté ? »
