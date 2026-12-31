---
title: Administratif
area: graph
summary: Vos commandes, ce que vous pouvez encore retourner, vos abonnements et contrats, et tous vos achats trouvés dans vos e-mails.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
**Administratif** apparaît dans la barre latérale dès qu’une boîte mail est connectée. Cette section reste privée : rien n’y est partagé avec une équipe ou un Fleet.

Votre Machine repère les commandes, factures, reçus, colis et garanties dans vos e-mails, puis rassemble les informations correspondantes sur une seule ligne. Vous n’avez rien à remplir.

Une commande correspond à une ligne, quel que soit l’expéditeur : la marketplace, le vendeur qui y propose ses produits, le service de paiement ou le transporteur. La ligne affiche d’abord la marketplace, puis le vendeur.

Un transporteur n’indique souvent que le nom du magasin. Le colis est associé à la commande dont le numéro apparaît à côté du sien dans l’un de vos e-mails, ou à la seule commande possible de ce magasin. S’il peut correspondre à deux commandes, il reste à part. Une fois livré, ou si personne n’en parle pendant un certain temps, vous ne le retrouvez qu’avec son numéro ou le nom du transporteur.

## Contenu de la page

Chaque catégorie a son propre onglet. Les onglets vides n’apparaissent pas. La recherche en haut porte sur tous vos achats.

- **En route** : les colis qui ne sont pas encore arrivés, avec ceux à récupérer en premier, la date annoncée par le vendeur et un lien de suivi si le transporteur en propose un. Les colis qui auraient déjà dû arriver apparaissent à part, sous **Devrait déjà être arrivé**.
- **Retours** : les articles reçus que vous pouvez encore retourner, avec la date limite. Ceux dont la date limite est la plus proche apparaissent en premier. Les articles retournés ou remboursés n’apparaissent pas ici. Si un e-mail indique seulement « 30 jours après la livraison », la date est calculée et la ligne le précise.
Une garantie mentionnée dans un e-mail apparaît dans l’achat correspondant, une fois celui-ci ouvert.
- **Abonnements** : vos paiements récurrents, avec la prochaine échéance et le prix. Les échéances les plus proches apparaissent en premier : fin d’un essai, dernier jour pour résilier ou hausse de prix.
- **Bons** : cette catégorie inclut aussi les contrôles et les certificats. Vous y trouverez les cartes-cadeaux et les avoirs avec leur montant, la prochaine révision de votre voiture ou de votre chaudière, ainsi que les permis et certificats. Ceux dont l’échéance approche apparaissent en premier. Appuyez sur **Je l’ai utilisé** une fois un bon utilisé. Les codes promotionnels n’apparaissent pas ici.
- **Tout** : tous vos achats, du plus récent au plus ancien. Recherchez par produit, vendeur, numéro de commande ou numéro de série.

Sélectionnez une ligne pour voir les informations disponibles et l’e-mail qui les indique. Vous pouvez aussi ouvrir les fichiers associés depuis cette ligne.

Lorsqu’une mise à jour lui apprend quelque chose de nouveau, comme l’existence des bons et des contrôles, votre Machine réanalyse uniquement les e-mails déjà lus qui pourraient contenir ces informations, et seulement quand vous ne l’utilisez pas.

Au début, votre Machine lit peu à peu les e-mails de l’année écoulée, en commençant par les deux derniers mois. La lecture commence après vos premières tâches. Avec l’IA incluse ou votre forfait ChatGPT, comptez un jour ou deux. Avec un forfait Claude ou une clé API, comptez jusqu’à deux semaines. La page indique l’avancement et quand le reste sera traité.

La lecture continue uniquement tant que vous n’avez pas utilisé plus de la moitié de votre quota mensuel d’IA incluse. Au-delà, seuls les nouveaux e-mails sont lus. Le reste sera traité au début du mois suivant.

Avec votre propre clé API, votre Machine utilise un petit modèle peu coûteux, pour environ un dollar au total. Si votre fournisseur ne propose aucun modèle assez performant, rien n’est lu tant que vous n’appuyez pas sur **Commencer la lecture**. La page indique d’abord le coût de la lecture de l’année écoulée, puis celui des nouveaux e-mails. Si vous utilisez un autre modèle principal, votre Machine vous le redemande.

Les commandes passées par vos propres clients n’apparaissent pas ici. Les factures des clients dont vous tenez la comptabilité non plus. Une facture adressée à une entreprise que vous ne connaissez pas est considérée comme la vôtre uniquement si vous avez peu de factures de ce type.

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

La liste rassemble ce que votre Machine a trouvé dans vos e-mails et ce que la routine **Abonnements et essais** a repéré, sans doublons et sous le nom habituellement utilisé. Une ligne n’est créée que si un élément prouve que le paiement est récurrent : l’e-mail le précise ou les paiements sont réguliers. Une facture isolée apparaît sous **Autres factures**, une recharge ou un forfait de données pour un voyage sous **Tout**.

Les paiements impossibles à résilier apparaissent aussi sous **Autres factures** : impôts, cotisations sociales ou cotisation obligatoire à une mutuelle. C’est aussi le cas des sommes que le prestataire de paiement retient sur les paiements de vos clients, et d’une facture annuelle qui ne mentionne que le nom de l’entreprise. Un versement reçu n’est pas une dépense et n’apparaît pas sur la page.

Un produit dont les documents mentionnent deux noms, celui de la marque et celui de l’entreprise qui la détient, apparaît sur une seule ligne. C’est aussi le cas si son service de paiement envoie des reçus sous son propre nom : toute action effectuée sur la ligne s’applique aux deux. Un achat payé via une boutique d’applications apparaît sous son propre nom, sans celui de la boutique.

Après une mise à jour qui reclasse tout, la page affiche **Tri de vos abonnements en cours**. Les totaux peuvent changer jusqu’à ce que ce message disparaisse.

Un paiement est attribué uniquement à l’entreprise mentionnée dans l’e-mail, pas au portail ou au comptable qui l’a envoyé. Un paiement bien supérieur au montant habituel de la ligne n’y est pas ajouté : il apparaît sous **Tout**, avec la mention **Je ne sais pas**.

Si le montant figure uniquement dans un PDF joint, il est pris en compte une fois le PDF lu. **Montant introuvable** signifie qu’aucun élément lisible ne l’indique : ouvrez l’e-mail pour le voir. Une facture de 0.00 est bien reconnue, mais reste exclue des listes tant qu’aucun paiement n’est dû.

Une ligne sans paiement depuis 13 mois reste uniquement si une échéance approche, comme la fin d’un essai ou un renouvellement, si le contrat est toujours en cours ou si l’entreprise continue d’envoyer des factures. Sinon, elle apparaît sous **Tout** et revient automatiquement au prochain paiement. Une ligne que vous avez marquée **Garder** ou modifiée reste dans la liste.

Les e-mails dans Spam ou la corbeille sont exclus, tout comme ceux dont l’expéditeur ne peut pas être l’entreprise mentionnée. Les contrats d’énergie, d’eau, d’Internet et de téléphone apparaissent aussi, avec votre consommation lorsqu’elle figure sur la facture annuelle.

Quand un e-mail indique seulement les conditions, par exemple « 12 mois, préavis de deux mois », la date de fin et le dernier jour pour résilier sont calculés, et la ligne le précise. Pour les assurances et les autres contrats à renouvellement automatique, les dates sont reportées à la période suivante.

Ouvrez un abonnement et appuyez sur **Garder**, **Résilier** ou **Déjà résilié**. Cette décision s’applique aussi à la tâche de la routine : si vous choisissez de garder l’abonnement ici, la routine ne vous le demandera pas, sauf si son prix change.

**Résilier** ouvre la page de résiliation de l’entreprise ou prépare un brouillon pour lui demander de résilier. Le brouillon ne sera envoyé que si vous l’envoyez. Appuyez sur **Déjà résilié** une fois la résiliation effectuée.

**Déjà résilié** retire le prochain prélèvement et exclut la ligne des totaux à partir de ce moment. Elle reste sous Abonnements jusqu’à la fin de la période payée, par exemple « Se termine le 4 janvier », puis apparaît sous **Tout**. **Annuler** dans la ligne permet de rétablir l’abonnement. La tâche associée en cours est fermée.

Si l’entreprise vous débite après la résiliation, la ligne réapparaît en haut avec la mention **Débité après votre résiliation** et le paiement correspondant. La dernière facture pour la période pendant laquelle vous avez encore utilisé l’abonnement n’en fait pas partie.

Si vous avez une ou plusieurs entreprises, la liste est répartie selon la personne qui paie : chaque entreprise et **Perso**. Le classement se fait d’après le nom figurant sur la facture, ou, à défaut, selon la boîte mail qui l’a reçue. Ouvrez une ligne et choisissez une autre option sous **Payé par** pour la déplacer. Ce fournisseur restera ensuite dans cette catégorie.

Chaque groupe indique le coût mensuel et annuel approximatif, dans la devise de vos achats les plus fréquents. Le graphique montre les sommes payées : la moyenne des mois complets depuis le premier paiement et le total de l’année écoulée.

Les factures dont le montant varie sont comptabilisées selon leur moyenne. Si une entreprise envoie plusieurs factures par mois, leur total pour le dernier mois complet apparaît sur une seule ligne. Deux numéros de client donnent deux lignes. **Avant** indique le coût d’une ligne avant une hausse de prix. Il apparaît en couleur si la hausse atteint au moins 5 %.

Les autres devises sont converties selon les taux quotidiens de la Banque centrale européenne. Une ligne dont la période, le prix ou la devise est inconnu n’est pas incluse dans le total. Les factures que vous envoyez à vos clients n’apparaissent pas dans la liste. Une facture envoyée par l’une de vos entreprises à une autre est une dépense de celle qui la reçoit.

**Payé chaque mois** indique le coût de chacun des douze derniers mois, en comptant une seule fois chaque facture et son reçu. Une facture payée plusieurs semaines plus tard est comptabilisée le mois de la facture, et non celui du paiement. Appuyez sur une barre pour voir son montant. Le mois en cours est représenté par une barre en pointillés. Aucun graphique n’est affiché pour un groupe qui compte des paiements sur moins de six mois.

Un abonnement terminé disparaît automatiquement de la liste. C’est aussi le cas d’un abonnement sans paiement depuis une période et demie.

## Autres factures

Les sommes qu’une entreprise vous facture sans qu’il s’agisse d’un abonnement : comptable, impôts, cotisations sociales, indépendant ou école. Une ligne par entreprise, classée selon la personne qui paie, indique le total des factures de l’année écoulée, leur nombre et la date de la dernière. Sélectionnez une ligne pour voir les factures. Les factures d’une entreprise classée sous Abonnements figurent dans la ligne correspondante, une fois ouverte.

Si vous avez votre propre entreprise, ouvrez une ligne et choisissez une autre entreprise sous **Payé par** pour déplacer cette entreprise et toutes ses factures. Les prochaines factures seront classées au même endroit.

Le total de chaque groupe comprend uniquement les montants connus de votre Machine, dans votre devise, et indique le nombre de factures non comptabilisées. Un achat ponctuel, comme une nuit d’hôtel, une course en taxi ou un achat en magasin, apparaît sous **Tout**. Un versement reçu, un paiement refusé ou un relevé n’est pas une facture. Rien n’est à suivre ici : votre Machine n’a pas accès à votre compte bancaire et ne peut donc pas indiquer ce qu’il vous reste à payer.

## Quand quelque chose ne va pas

Si un nom, un montant, une date ou la catégorie **Travail** ou **Perso** est incorrect, ouvrez la ligne et appuyez sur **…**, puis sur **Modifier**. Les modifications que vous apportez sont conservées, même si de nouveaux e-mails arrivent.

Appuyez sur ✕ dans une ligne, ou ouvrez-la et appuyez sur **…**, puis sur **Retirer**. Dans les autres onglets, cela retire la ligne de cet onglet uniquement. Sous **Tout**, cela retire l’achat entier. Il reste masqué, même si de nouveaux e-mails arrivent. **Annuler** permet de le rétablir.

**Je ne sais pas** indique ce que vous pouvez vérifier vous-même. Ouvrez la ligne :

- Aucun e-mail ne confirme la livraison : indiquez la date limite de retour.
- S’il s’agit uniquement d’une facture, envoyée par un expéditeur qui ne vous a jamais rien envoyé d’autre : appuyez sur **C’est à moi**, ou sur **…**, puis sur **Retirer**.
- Un paiement dont le montant est très supérieur à la normale pour cette entreprise : procédez de la même façon.

Si la devise d’un montant n’est pas claire, le symbole de l’e-mail est conservé, par exemple $24.00, et le montant est comptabilisé en dollars américains. Il en va autrement si les autres commandes du magasin indiquent de quels dollars il s’agit, ou si le magasin se trouve dans votre pays.

Les sommes dans une autre devise ne sont comptabilisées que si l’e-mail associe clairement cette devise au montant. Un montant sans devise est affiché comme un nombre et exclu des totaux, sauf si l’adresse du magasin, le compte bancaire destinataire du paiement ou ses autres e-mails permettent de déterminer la devise.

## Colis en retard

Lorsqu’un colis a au moins trois jours de retard par rapport à la date annoncée par le magasin et que celui-ci ne vous a pas écrit depuis, une tâche vous est proposée pour demander où il est. Elle se ferme automatiquement à l’arrivée du colis ou lorsque le magasin vous écrit.

Une facture n’est jamais indiquée comme payée sans reçu ni autre preuve. Si vous supprimez un e-mail, les informations qui en proviennent sont également supprimées.

Demander y répond aussi, par exemple : « Où ai-je acheté mon téléphone et combien l’ai-je payé ? » C’est aussi le cas de Claude, ChatGPT et des autres IA connectées avec **Messages** activé. Consultez [Connecter d’autres IA](ai-connections.md).
