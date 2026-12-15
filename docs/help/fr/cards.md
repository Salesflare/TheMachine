---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Voici ce que signifient les différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
Votre Machine lit tous les nouveaux messages et crée une tâche uniquement quand quelque chose nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support que votre équipe prend en charge ou une proposition que personne n’a demandée ne figure généralement pas dans votre liste.

## Où trouver les tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : en haut, vous trouverez une dernière étape que vous avez confirmée, comme un formulaire ou un problème résolu pendant votre absence. Elle reste là jusqu’à ce que vous appuyiez sur **Compris**, pendant une journée au maximum. Votre téléphone vous en informe aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui doit être fait aujourd’hui ou demain. Chaque tâche indique **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord votre décision ou une réponse ; si le travail ne peut pas continuer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour un briefing de réunion ou le récap quotidien, une ligne indique qu’il s’agit uniquement d’une lecture, sans action à effectuer (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches qui n’ont rien de nouveau depuis une semaine sont repliées ici (voir ci-dessous).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir ci-dessous).
- **Revient plus tard** : les tâches mises en attente, les messages qui [partent plus tard](send-later.md) et celles restées sans réponse à **Toujours utile ?** (voir ci-dessous).
- **Promesses** : vos promesses et celles que les autres vous ont faites. Voir [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec l’heure de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois être accompagnée d’une courte note sur un choix de votre Machine, comme la raison pour laquelle elle a choisi un autre horaire. Appuyez sur la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes ordinaires n’ont pas de note. Elle utilise les sources associées au domaine de la tâche et exclut celles qui sont gardées privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé vers Fait. » ou « Envoyé. Déplacé vers Plus tard jusqu’à lundi. » Une réponse qui promet seulement d’effectuer le travail, comme « Je l’enverrai d’ici mardi », laisse la tâche ouverte : « Envoyé. La tâche reste ouverte. » **Ouvrir** vous y amène. La recherche permet de trouver une tâche par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les tâches en retard ou à faire aujourd’hui ou demain s’affichent d’abord, puis les questions de votre Fleet, les suivis d’un tableau, puis le reste. Dans chaque groupe, les plus récentes apparaissent en premier. Une tâche garde sa place pendant que votre Machine la prépare et quand elle est terminée : seul son indicateur change. Dans les autres groupes ouverts, les tâches en retard ou à faire aujourd’hui ou demain apparaissent d’abord, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches à échéance proche viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent à la fin. Votre Machine en juge à partir de ce qu’elle sait déjà : l’importance de la tâche, une promesse que vous avez faite, une échéance cette semaine, la proximité avec les personnes concernées et le fait que l’attente aggrave la situation ou rende la tâche moins pertinente. Rien à configurer, et aucun coût supplémentaire d’IA.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches sans échéance proche. La mention **Aide :** et l’objectif apparaissent dessous.

**Semble fait** signifie que votre Machine a trouvé un indice montrant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et votre Machine en tire des enseignements. Ces tâches ne sont jamais en retard. Lorsqu’un message indique que le travail est terminé, la tâche se ferme automatiquement après une journée, avec **Annuler**. Sinon, elle attend que vous la marquiez comme faite.

Si un message indique que le travail était terminé avant le premier avis prévu, la tâche se ferme avec **Annuler** et l’avis est annulé.

Une tâche qui nécessite uniquement une réponse se ferme automatiquement quand votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un simple emoji ou une réponse qui indique qu’un fichier est joint alors qu’il ne l’est pas ne suffit pas à la fermer.

Lorsqu’un message vient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, par exemple sam@acme-corp.example au lieu de sam@acmecorp.example, la tâche l’indique clairement : « Ce n’est pas Sam Lee. » La personne est identifiée par sa propre adresse, jamais par le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de son expéditeur.

Une tâche qui attend encore quelqu’un d’autre, par exemple pour une validation ou une réponse, indique l’étape sous **En attente de :**. Elle apparaît dans **En attente des autres**, repliée au-dessus de Revient plus tard, jusqu’à ce qu’un nouveau message la fasse réapparaître.

C’est aussi le cas après que vous avez posé une question en retour : la tâche réapparaît le matin précédant son échéance, à l’échéance si celle-ci tombe plus tard aujourd’hui, ou le matin suivant si elle est déjà passée. Elle indique qui doit encore répondre et propose le bouton **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Son résumé précédent se trouve sous **Détails**.

Quand une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** l’indique sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message indique que le résultat est obtenu. Elle se ferme alors automatiquement avec le résultat et **Annuler**. Si rien n’arrive au moment de les relancer, elle réapparaît avec **Rédiger une relance**. Pour modifier ce qui compte comme terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine vérifie le résultat en le comparant à ce qui a été convenu dans la conversation, comme le prix, le texte ou le lien que vous avez envoyé. Elle ne la ferme que si les éléments correspondent et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie de l’échange est toujours en cours, la tâche réapparaît et l’indique.

Si la réponse figure déjà dans une autre tâche, par exemple une réponse à un message que vous leur avez envoyé, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**, pour qu’une seule réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, comme un article où votre nom doit figurer, votre Machine consulte cette page au moment de les relancer. Si le résultat y figure et qu’il n’y était pas lorsque la tâche a commencé à attendre, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle consulte uniquement la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte la page une nouvelle fois le matin suivant l’échéance. Sinon, la tâche réapparaît comme auparavant, avec la mention « Vérifié » ou « Impossible d’ouvrir », et la page est indiquée dans le chat.

Une tâche sans nouveauté depuis une semaine passe de Pour vous à **Plus anciennes**, pour que les nouvelles tâches apparaissent en premier après quelques jours d’absence. Une nouveauté signifie un nouveau message ou une action de votre part, comme un message dans le chat, une modification ou une mise en attente. Le simple fait de consulter la tâche ne compte pas.

Les tâches urgentes, à échéance proche ou dont l’envoi est en cours restent dans Pour vous. C’est également le cas des tâches importantes, dont l’attente aggrave la situation, que vous avez promises ou qui contribuent à un objectif, sauf si elles perdent leur raison d’être. **Tout écarter** marque comme non nécessaires toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour chacune d’elles. Vous pouvez utiliser **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche à laquelle personne n’a touché depuis une semaine demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne s’affiche plus. Sans réponse pendant une semaine supplémentaire, elle est repliée dans Revient plus tard. Elle n’est alors plus comptabilisée dans le nombre affiché sur l’icône de l’application ni dans le récap du matin. L’ouvrir, envoyer un message dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif qui n’a aucune tâche ouverte peut recevoir une tâche proposant une prochaine étape précise, avec un maximum de trois par semaine. Voir [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine se repose et la liste reste vide. Pendant une vérification, elle se réveille et vous l’indique. Si une vérification a échoué ou a pris du retard, la ligne le précise et propose **Vérifier maintenant**.

Les options **Tout**, **Travail** et **Perso** en haut de la barre latérale affichent toutes les tâches ou seulement celles d’un type. Votre téléphone et votre ordinateur affichent le même choix. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, par exemple un composant qui redémarre sans cesse, n’est ni professionnelle ni personnelle et apparaît uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre option : sous **Perso uniquement**, appuyez sur **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le nom de votre dernier récap du matin ou du soir et le nombre d’éléments qu’il contient, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Appuyez dessus pour relire le récap. Vous pouvez le coller où vous voulez avec **Copier**. Dès que vous l’ouvrez ou appuyez sur son **×**, il reste affiché sur tous vos appareils jusqu’au récap suivant.

Quand plus de trois éléments supplémentaires apparaissent à cet endroit, comme le récap, les étapes de configuration, une étape importante, une offre ou Tout juste fait, ils sont regroupés sur une ligne avec leurs noms, en mettant d’abord ce qui nécessite le plus votre attention. Appuyez sur un nom pour ouvrir l’élément correspondant, ou sur **Tout** avec le nombre d’éléments pour les afficher tous, y compris ceux dont le nom ne tient pas dans la ligne. Trois éléments ou moins s’affichent individuellement. Une limite d’utilisation, **Vous attend** et les autres avis ne sont jamais regroupés.

En l’absence de récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste en cours, pour Travail et Perso, ou uniquement pour le domaine sélectionné.

Une tâche associée à un projet affiche son nom sous le titre. Appuyez dessus pour ouvrir le projet. **Projet** sous **Détails** permet de le modifier ou de le supprimer. Voir [Les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine** sous **Détails** permet de déplacer une tâche vers votre autre domaine. Les sources qu’elle peut lire et les messages qu’elle peut envoyer sont déplacés avec elle. **Annuler** dans le message la remet à son emplacement précédent.

Lorsqu’une tâche nécessite votre autre domaine pour avancer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace automatiquement et continue. Sinon, elle affiche **Déplacer vers Travail** et rien ne change tant que vous n’appuyez pas dessus. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement dès qu’elle trouve le domaine qui lui correspond. En attendant, elle n’est associée ni à Travail ni à Perso, et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Lorsqu’elle a besoin d’autres messages provenant de votre autre domaine, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte mail professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails concernant une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche concernant votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Un sujet professionnel qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte mail personnelle ou une [promesse](promises.md) concernant le travail, est professionnel dès le départ.

Une tâche que vous avez déplacée ou classée vous-même reste toujours là où vous l’avez mise. Travail ou Perso détermine où elle apparaît et avec qui elle est partagée, jamais où elle répond : une réponse est toujours envoyée là où se déroule la conversation, même après un déplacement, sauf si vous choisissez une autre option.

Une tâche personnelle de ce type répond toujours depuis l’adresse professionnelle à laquelle son e-mail a été envoyé. Elle n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

S’il y a deux tâches en attente ou plus, **Passer en revue** dans l’en-tête de Pour vous les fait défiler une par une dans l’ordre de la liste, avec chaque brouillon affiché en entier et les options **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente** et **Ignorer**.

**Fait** marque la tâche comme terminée et passe à la suivante, avec Annuler. Sur ordinateur, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `→` passe à la suivante et Échap arrête le défilement. Le bouton indique la durée nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** affiche une zone de saisie à la place des boutons. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos instructions. Entrée permet de continuer pendant la réécriture. Quand le nouveau brouillon est prêt, il revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification vous est suggérée sous la zone de saisie, appuyez dessus pour la demander immédiatement.

Une tâche qui vous pose une question est également incluse dans le parcours : **Répondre** permet de saisir votre réponse. Les tâches encore en préparation sont ajoutées dès qu’elles sont prêtes. À la fin, le récap indique ce qui a été envoyé ou fermé et ce qui est encore en préparation.

## Vérifier maintenant

Votre Machine consulte chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en environ 15 secondes. Elle lance une vérification quand 40 messages sont en attente ou quand le plus ancien message d’une personne est en attente depuis 15 minutes. Les newsletters, notifications et reçus sont inclus dans la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont suspendues : les nouveaux messages sont quand même lus et conservés, puis vérifiés ensemble à 06:30, afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, écrivez ou faites défiler l’application, écrivez dans le chat ou appuyez sur une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiate.

**Vérifier maintenant** consulte immédiatement toutes les sources. Si aucune tâche n’est ouverte, appuyez sur la ligne de votre Machine pour afficher les vérifications, avec **Détails**, qui ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, appuyez sur **Vérifié à 10:03** en haut : vous verrez ce que la dernière vérification a lu et ce qu’elle a donné, avec **Vérifier maintenant**. Cet emplacement indique aussi quand une vérification est en cours, a échoué ou a pris du retard. Vous pouvez également poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé dans toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Cette ligne ne concerne que cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Quand une nouvelle tâche est gardée pour un moment plus adapté, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche gardée jusqu’à demain 08:30 ».

Appuyez sur la ligne pour afficher chaque fil de discussion, chat et notification avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la nouvelle tâche ou la raison pour laquelle il n’y en a pas, par exemple « Vous êtes en copie, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil ne donne aucune raison lorsque la vérification n’en a fourni qu’une vague. Appuyez sur un élément pour le lire avec les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Appuyez en dessous pour voir le reste. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà affiché n’apparaît qu’une fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptabilisés. Vos propres réponses sont lues pour le contexte et les promesses, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou un avis de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus normalement.

## Les boutons

Une tâche affiche l’étape suivante, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Voir [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique à qui est envoyé un message de chat. Pour un groupe, le nom et le nombre de personnes sont indiqués en premier, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Dans un fil Slack d’un canal, celui-ci apparaît sous **Où**. Dans un chat privé, c’est la personne qui est indiquée.

Lorsqu’une tâche est associée à une conversation de la [Boîte de réception](inbox.md), sa mise en attente met aussi la conversation en attente. Marquer comme faite la dernière tâche ouverte marque la conversation comme terminée. Rouvrir la tâche ou la sortir de la mise en attente fait réapparaître la conversation.

**Demander des modifications** vous indique ce que vous pouvez modifier : la façon de procéder ou, lorsque le brouillon est prêt, son contenu. Si vous commencez à écrire sans terminer, votre texte sera toujours là à votre retour. **Annuler** le supprime.

Après avoir appuyé sur **Enregistrer les modifications**, la tâche reste à sa place et son brouillon actuel reste visible, estompé et ouvert tel que vous l’avez laissé. Vos instructions apparaissent sous **J’applique vos modifications…**, à l’endroit où vous les avez saisies. **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une courte explication.

Un brouillon prêt peut proposer **Autre approche** en dessous. Ouvrez cette option pour lire le second brouillon ou garder le premier. Voir [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur ordinateur, cette option apparaît avec les autres boutons lorsqu’ils tiennent sur une ligne. Sur téléphone, elle est visible pour une tâche prête sans brouillon ou pour une tâche qui vous pose une question ; sinon, elle se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et un message propose **Annuler**. Faites glisser le message pour le fermer ou, avec une souris, déplacez-le hors de la liste. Le changement est conservé.

Vous avez effectué le travail ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant un jour après avoir appuyé sur **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes Travail ou Perso de la tâche. Ces éléments ne s’affichent pas dans la tâche. Ils font partie de votre [export de connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour la terminer autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple une mise en attente et sa durée. Si une modification n’a pas pu être effectuée, comme celle d’une échéance, votre Machine vous l’indique.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une fréquence définie](recurring.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Appuyez sur le titre ou sur **Nom** sous **Détails** pour renommer la tâche, ou demandez-le dans son chat, par exemple « Renomme-la en… ». Le titre que vous choisissez est conservé.

**Rouvrir** fait réapparaître une tâche fermée. Elle peut aussi revenir automatiquement quand un nouvel événement survient, comme un nouveau message de leur part, mais pas quand vous répondez vous-même. La tâche indique alors quand elle est revenue et est classée comme nouvelle. Son chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement figurant sur la facture. Ce n’est pas le cas des factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée. Lorsqu’un e-mail ultérieur indique que la facture est payée, par exemple lorsque l’expéditeur confirme avoir reçu votre paiement, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation à envoyer avant une réunion, se ferme automatiquement après cette heure. Elle passe dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** la fait réapparaître pendant un jour.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos conversations récentes avec les personnes concernées, y compris les conversations de groupe, et attend que Slack les ait lues. Si un message ultérieur indique que la tâche est déjà terminée, par exemple si une demande a reçu une réponse positive, la tâche se ferme automatiquement. **Annuler** la fait réapparaître pendant un jour.

Si quelqu’un d’autre a écrit dans la même conversation après la création de votre brouillon, **Envoyer** le met en attente et affiche : « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Appuyez de nouveau sur **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un nouveau message modifie le plan, par exemple si une fête change de lieu ou si une réservation est annulée, The Machine met elle-même ses tâches à jour. Une tâche toujours pertinente suit le nouveau plan. Une tâche qui n’a plus rien à faire passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mis à jour : » et explique pourquoi. **Annuler** la fait réapparaître pendant un jour.

Lors de vos premières tâches, un court conseil présente les actions principales : **Demander des modifications** et **Pas nécessaire**, ainsi que le fait que rien n’est envoyé tant que vous n’appuyez pas sur **Envoyer**. Le conseil disparaît définitivement dès que vous utilisez son bouton ou appuyez sur ×.

Le premier jour, un message de bienvenue apparaît en haut de Tâches et indique qui attend votre réponse depuis le plus longtemps. Le brouillon de cette réponse est préparé en premier afin qu’il soit prêt à votre arrivée.

Chaque tâche commence par un titre. La ligne dessous indique les personnes concernées, l’organisation lorsqu’il y en a une (mais pas simplement parce qu’une personne y travaille), le projet, Travail ou Perso, et la date de création. Appuyez sur un nom pour ouvrir sa page dans le Graph.

Une personne ou une organisation s’affiche avec sa photo ou son logo si le Graph en contient un, et avec ses initiales dans le cas contraire. Un logo difficile à lire à cette taille, par exemple blanc sur un fond transparent ou sous forme de long mot-symbole, est remplacé par une initiale.

Une ligne discrète peut parfois indiquer une information manquante, par exemple « Dernier contact par e-mail il y a 12 jours ; rien depuis ». Elle apparaît lorsque votre dernier échange avec cette personne remonte à longtemps ou est resté sans réponse. Elle mentionne aussi les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine indique ce qu’elle ne sait pas au lieu de deviner.

Lorsqu’un canal non connecté est mentionné, l’option Connecter qui apparaît à côté ouvre cette connexion.

Le titre indique ce qu’il faut faire et ne change que si la tâche change. Une tâche terminée conserve son titre, avec la façon dont elle s’est terminée dessous, par exemple « Terminé : Sam a signé mardi ».

Une ligne discrète au-dessus du brouillon indique le message dont il provient, avec le logo du service concerné. Appuyez dessus pour ouvrir la conversation dans la même fenêtre que la Boîte de réception : un chat auquel vous pouvez répondre directement dans la zone de saisie, ou un e-mail affiché dans son fil avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour que vous voyiez tout de suite s’il s’agit d’une réponse Slack ou d’un e-mail.

Lorsqu’un brouillon s’appuie sur les propos d’une personne ailleurs, par exemple la suggestion d’un collègue dans Slack, une ligne l’indique, par exemple « D’après Sam dans #ops ». Appuyez dessus pour lire le message. Cette mention disparaît lorsqu’une mise à jour remplace le brouillon.

Un chat (Slack, WhatsApp, Telegram, Intercom…) s’affiche comme une seule conversation, de la plus ancienne à la plus récente : les messages précédant celui auquel la tâche se rapporte, puis les réponses qui l’ont suivi. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’application.

Les messages associés à la tâche portent la mention « Cette tâche » et s’ouvrent dans l’aperçu, un chat ou un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, ajoute les anciens messages. Pour un e-mail, le reste du fil est replié au-dessus et en dessous. **Retour à la tâche**, dans le menu **⋮** et signalé par une flèche de retour, ferme le message et affiche la tâche.

Dans une conversation par e-mail ou WhatsApp, utilisez le trombone, collez une capture d’écran dans votre réponse ou déposez des fichiers sur la conversation. Voir [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre Boîte de réception, **Ouvrir dans la boîte de réception** dans le menu **⋮** l’ouvre sur le même message. Utilisez le bouton Retour de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Appuyez dessus pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire et faire défiler un e-mail pendant que ses images chargent encore.

Voir [Boîte de réception](inbox.md#open-and-reply) pour les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification. Il porte la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail où vous l’avez reçu. Sur Android, l’e-mail s’ouvre dans l’application Gmail si elle est installée.

Les **Détails** d’un e-mail n’affichent que les informations absentes de son en-tête, comme les adresses complètes en copie, les adresses en copie cachée ou une adresse de réponse différente. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages envoyés avant le début du fil. **Ouvrir dans Slack**, ou dans l’application du message, se trouve dans le menu **⋮**.

**Détails** affiche son nom, son projet et son domaine (appuyez sur l’un d’eux pour le modifier), votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste succincte ; le message dont elle provient se trouve sous **Détails**.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne concernée, celui auquel vous attendez une réponse : « E-mail à Pat · mar. »

## Créer une tâche

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet de créer une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne sélectionnez ni **Travail** ni **Perso**, la tâche est classée là où elle doit être, selon les personnes et le sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Si vous fermez le formulaire avant de créer la tâche, votre texte et vos choix vous attendent la prochaine fois ; les fichiers, eux, ne sont pas conservés. **Supprimer** dans le message les abandonne.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « vendredi prochain », « 3 nov. », « 14 h » ou « dans 2 heures », y compris dans votre langue. L’icône de calendrier propose des dates rapides et **Choisir une date**.
- **Répéter** : la tâche revient selon une fréquence définie. Voir [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, par exemple un e-mail, un message Slack, Teams, WhatsApp, Telegram ou tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : appuyez sur le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (voir [Ajouter des fichiers](card-chat.md#add-files)). Appuyez sur × pour en retirer un.

Les fichiers restent associés à la tâche et The Machine les lit lorsqu’elle s’en occupe. Vous pouvez aussi créer une tâche à partir des fichiers seuls : elle extrait les informations d’un PDF ou d’un fichier texte. Une photo s’affiche en petit ; appuyez dessus pour la voir en taille réelle.
