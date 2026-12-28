---
title: Administratif
area: graph
summary: Ce que vous avez commandé, ce qui peut encore être retourné, ce qui est sous garantie, vos abonnements et contrats, et tous vos achats, à partir de vos e-mails.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/near.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: f7fa58c381e90dcb
---
**Administratif** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Elle reste privée : rien n’est partagé avec une équipe ou une Fleet.

Votre Machine repère les commandes, factures, reçus, colis et garanties dans vos e-mails, puis rassemble les informations correspondantes sur une seule ligne. Vous n’avez rien à remplir.

Une commande correspond à une ligne, quel que soit l’expéditeur : la marketplace, le vendeur qui y propose ses produits, le service de paiement ou le transporteur. La ligne affiche d’abord la marketplace, puis le vendeur.

## Contenu de la page

Chaque catégorie a son propre onglet. Les onglets vides n’apparaissent pas. La recherche en haut porte sur tous vos achats.

- **En route** : les colis qui ne sont pas encore arrivés, avec ceux à récupérer en premier, la date annoncée par le vendeur et un lien de suivi si le transporteur en propose un. Les colis qui auraient déjà dû arriver apparaissent à part, sous **Devrait déjà être arrivé**.
- **Retours et garanties** : la date limite pour retourner un achat, en commençant par celle qui arrive le plus tôt. Si un e-mail indique seulement « 30 jours après la livraison », la date est calculée et la ligne le précise.
En dessous, les articles encore sous garantie et la date de fin de garantie. La garantie et la facture sont accessibles en un clic.
- **Abonnements** : vos paiements récurrents, avec la prochaine échéance et le prix. Les échéances les plus proches apparaissent en premier : fin d’un essai, dernier jour pour résilier ou hausse de prix.
- **Bons** : cette catégorie inclut aussi les contrôles et les certificats. Vous y trouverez les cartes-cadeaux et les avoirs avec leur montant, la prochaine révision de votre voiture ou de votre chaudière, ainsi que les permis et certificats. Ceux dont l’échéance approche apparaissent en premier. Appuyez sur **Je l’ai utilisé** une fois un bon utilisé. Les codes promotionnels n’apparaissent pas ici.
- **Tout** : tous vos achats, du plus récent au plus ancien. Recherchez par produit, vendeur, numéro de commande ou numéro de série.

Sélectionnez une ligne pour voir les informations disponibles et l’e-mail qui les indique. Vous pouvez aussi ouvrir les fichiers associés depuis cette ligne.

Lorsqu’une mise à jour lui apprend quelque chose de nouveau, comme l’existence des bons et des contrôles, votre Machine réanalyse uniquement les e-mails déjà lus qui pourraient contenir ces informations, et seulement quand vous ne l’utilisez pas.

Au début, votre Machine analyse progressivement les e-mails de l’année écoulée, en commençant par les deux derniers mois. Avec votre propre forfait ChatGPT, cela prend un ou deux jours. Avec l’IA incluse, quelques semaines. La page indique la progression et quand le reste sera disponible.

## Quand un colis est arrivé

Votre Machine marque un colis comme reçu lorsque le vendeur ou le transporteur le signale, ou lorsque vous commencez à le retourner. Beaucoup ne le signalent pas : cochez alors la ligne et appuyez sur **C’est arrivé**. La date prévue est prise en compte, et le délai de retour ou de garantie qui commence à la livraison débute à cette date. **Tout marquer comme reçu** s’applique à tous les colis qui auraient déjà dû arriver.

Une semaine après la date prévue, si personne ne vous a signalé de problème, le colis passe dans **Probablement livré**, plus bas dans le même onglet, pendant un mois. Cochez la ligne s’il est arrivé, ou appuyez sur **Toujours en chemin** si ce n’est pas le cas : il remonte alors dans la liste pendant un mois supplémentaire. Un nouvel e-mail à son sujet le fait aussi réapparaître. Un colis endommagé, perdu ou retourné au vendeur reste dans la liste jusqu’à l’envoi d’un autre colis ou au remboursement, pendant quatre mois maximum.

## Ce que vous ajoutez vous-même

Le bouton **Ajouter un achat**, à côté de la recherche, permet d’ajouter ce qu’aucun e-mail ne mentionne : un achat dans une boutique du coin, un reçu papier. Saisissez les informations ou choisissez une photo ou un PDF du reçu : votre Machine le lit et remplit le formulaire. Vérifiez les informations, puis enregistrez-les. Le reçu reste associé à l’achat.

Ouvrez un achat pour ajouter les informations qu’aucun e-mail ne donne :

- **Ajouter une garantie ou un numéro de série** : ajoutez la date de fin de garantie, le numéro de série et le document de garantie ou le reçu, au format PDF ou en photo. Le fichier reste associé à l’achat.
- **Ajouter à un achat** : associez à un achat de la même période un colis ou une garantie qui apparaît séparément.
- **Séparer** : un e-mail qui concerne autre chose apparaît sur sa propre ligne.
- **Même commande ?** : quand une marketplace et un vendeur peuvent avoir écrit au sujet de la même commande, sans que rien ne le confirme, la ligne vous pose la question. Ouvrez-la pour voir l’autre élément, puis répondez oui ou non.

**Annuler** permet d’annuler chacune de ces actions.

## Notices

Ouvrez un achat et appuyez sur **Trouver la notice**. Votre Machine effectue une recherche sur le Web, une seule fois, avec uniquement le nom du produit. Si elle trouve la notice sur le site du fabricant, elle ajoute un lien à l’achat. Si elle n’est pas sûre, elle vous le signale. Elle ne recherche jamais de notice d’elle-même et ne propose cette option que pour les produits dont le nom du modèle apparaît dans l’e-mail.

## Abonnements

La liste rassemble ce que votre Machine a repéré dans vos e-mails et ce que la routine **Abonnements et essais** a trouvé, sans doublons. Les contrats d’énergie, d’eau, d’Internet et de téléphone y figurent aussi, avec votre consommation si elle apparaît sur la facture annuelle.

Quand un e-mail indique seulement les conditions, par exemple « 12 mois, préavis de deux mois », la date de fin et le dernier jour pour résilier sont calculés, et la ligne le précise. Pour les assurances et les autres contrats à renouvellement automatique, les dates sont reportées à la période suivante.

Ouvrez un abonnement, puis sélectionnez **Garder** ou **Résilier**. Votre choix est aussi enregistré dans la tâche de la routine : ce que vous gardez ici ne vous sera pas redemandé là-bas, sauf si le prix change. **Résilier** ouvre la page de résiliation du fournisseur ou crée un brouillon pour lui demander de résilier. Le message ne sera envoyé que si vous l’envoyez.

Si vous avez une ou plusieurs entreprises, la liste est répartie selon la personne qui paie : chaque entreprise et **Perso**. Le classement se fait d’après le nom figurant sur la facture, ou, à défaut, selon la boîte mail qui l’a reçue. Ouvrez une ligne et choisissez une autre option sous **Payé par** pour la déplacer. Ce fournisseur restera ensuite dans cette catégorie.

Chaque catégorie indique le coût annuel approximatif. Seuls les paiements récurrents dont le prix est connu sont pris en compte. Les factures dont le montant varie sont exclues, tout comme les lignes dont la fréquence ou le prix est incertain. Le total indique combien de lignes sont concernées. Les factures que vous envoyez à vos clients n’apparaissent pas dans la liste.

Un abonnement qui a pris fin ou pour lequel les paiements ont cessé disparaît automatiquement de la liste.

## Ce qui approche

Au-dessus de vos tâches, une ligne discrète indique ce qui arrive bientôt à échéance : la date limite pour retourner un achat (trois jours avant), un bon ou le dernier jour pour résilier (deux semaines avant), ou un contrôle (un mois avant). La fin d’une garantie n’apparaît que si une tâche concernant cet achat est en cours. Deux lignes par jour maximum, chacune affichée une seule fois. Ce ne sont pas des tâches et elles n’envoient jamais de notification. Appuyez sur une ligne pour l’ouvrir ici, ou sur ✕ pour la fermer.

## Quand quelque chose ne va pas

Si un nom, un montant, une date ou la catégorie Travail ou Perso est incorrect, ouvrez la ligne et appuyez sur **Corriger**. Les informations saisies sont conservées, même si de nouveaux e-mails arrivent.

Appuyez sur ✕ sur une ligne, ou ouvrez-la et appuyez sur **Incorrect**. Dans les autres onglets, cela retire l’élément de cet onglet uniquement. Dans **Tout**, cela retire l’achat entier. Il ne réapparaîtra pas, même si de nouveaux e-mails arrivent. **Annuler** permet de le rétablir.

**Je ne sais pas** indique ce que vous pouvez vérifier vous-même. Ouvrez la ligne :

- Aucun e-mail ne confirme la livraison : indiquez la date limite de retour.
- Vous n’avez reçu qu’une facture, d’un expéditeur qui ne vous a jamais rien envoyé d’autre : appuyez sur **C’est à moi** ou sur **Incorrect**.

Si la devise d’un montant n’est pas clairement indiquée, le symbole figurant dans l’e-mail est conservé, comme $24.00, sauf si les autres commandes passées dans ce magasin ou le pays permettent de déterminer de quel dollar il s’agit.

## Colis en retard

Lorsqu’un colis a au moins trois jours de retard par rapport à la date annoncée par le magasin et que celui-ci ne vous a pas écrit depuis, une tâche vous est proposée pour demander où il est. Elle se ferme automatiquement à l’arrivée du colis ou lorsque le magasin vous écrit.

Une facture n’est jamais indiquée comme payée sans reçu ni autre preuve. Si vous supprimez un e-mail, les informations qui en proviennent sont également supprimées.

Vous pouvez aussi lui poser des questions, par exemple : « Où ai-je acheté mon téléphone et combien m’a-t-il coûté ? »
