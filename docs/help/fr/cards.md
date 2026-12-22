---
title: Tâches
area: cards
summary: Une tâche par élément qui nécessite votre attention, prête à être validée. Découvrez la signification des différentes parties d’une tâche.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 9ff1b2cbaebc8b11
---
Votre Machine lit chaque nouvel élément et crée une tâche uniquement lorsqu’il y a quelque chose qui nécessite votre attention. Une tâche par sujet, quel que soit le nombre de messages concernés.

Une conversation à laquelle vous avez déjà répondu, un échange avec le support géré par votre équipe ou une proposition que personne n’a demandée ne s’affichent généralement pas dans votre liste.

## Où trouver vos tâches

La page **Tâches** les regroupe ainsi :

- **Tout juste fait** : tout en haut, vous retrouvez la dernière étape que vous avez validée, comme un formulaire envoyé ou un problème résolu pendant votre absence. Elle reste là jusqu’à ce que vous touchiez **Compris**, pendant une journée maximum. Votre téléphone en est informé lui aussi.
- **Pour vous** : tout ce qui attend votre intervention, en commençant par ce qui est dû demain ou avant. Chaque tâche affiche l’un de ces états : **Préparée** (un brouillon ou un résultat est prêt, et **Faire** ou **Envoyer** permet de passer à l’action), **Vous attend** (elle nécessite d’abord votre décision ou votre réponse ; si le travail ne peut pas avancer ou être utilisé sans une information que vous seul avez, comme un prix, un fait ou un choix, une ligne sous le titre vous l’indique), **En préparation…** (votre Machine s’en occupe) ou, pour le récap d’une réunion ou le récap quotidien, une ligne indiquant qu’il n’y a rien à faire, seulement à lire (**Fait** permet de la retirer).
- **Plus anciennes** : les tâches repliées qui n’ont rien de nouveau depuis une semaine (voir plus bas).
- **En attente des autres** : les tâches repliées dont la prochaine étape dépend de quelqu’un d’autre (voir plus bas).
- **Revient plus tard** : les tâches mises en attente, les messages qui [arrivent plus tard](send-later.md) et celles sans réponse à **Toujours utile ?** (voir plus bas).
- **Promesses** : ce que vous avez promis et ce que d’autres vous ont promis. Consultez [Promesses](promises.md).
- **Fait / écarté** : toutes les tâches terminées, de la plus récente à la plus ancienne, avec la date de fin, par exemple « Fait il y a 5 minutes ». Les tâches qui semblent déjà terminées portent la mention **Semble fait**.

Une tâche préparée peut parfois comporter une courte note expliquant un choix de votre Machine, par exemple pourquoi elle a choisi un autre horaire. Touchez la note pour lire le message précédent ou voir ce que votre Machine a appris. Les étapes courantes n’ont pas de note. Votre Machine utilise les sources de la catégorie de la tâche et exclut celles qui restent privées.

Après l’envoi, une courte note indique où la tâche est passée, par exemple « Envoyé. Déplacé dans Fait. » ou « Envoyé. Déplacé dans Plus tard jusqu’à lun. ». Si votre réponse doit être vérifiée, la tâche affiche « Envoyé. Vérification en cours… » pendant que votre Machine la lit.

Une réponse qui promet seulement de faire le travail, comme « Je l’enverrai d’ici mardi », ne ferme pas la tâche. La notification d’envoi en indique la raison. **Ouvrir** vous mène à la tâche. La recherche la retrouve par son titre ou par son destinataire, y compris dans Plus tard et Fait.

Dans **Pour vous**, les éléments en retard ou dus demain ou avant s’affichent en premier, suivis des questions de votre Fleet, des suivis d’un tableau, puis du reste. Dans chaque groupe, les plus récents s’affichent en premier. Une tâche garde sa place pendant que votre Machine la prépare et une fois terminée : seul son statut change. Dans les autres groupes ouverts, les tâches en retard ou dues demain ou avant s’affichent en premier, puis les plus récentes. La barre latérale conserve le même ordre.

Après les tâches bientôt dues, viennent celles qui comptent le plus. Celles qui perdent leur raison d’être apparaissent à la fin. Votre Machine se base sur ce qu’elle sait déjà : l’importance de la tâche, une promesse que vous avez faite, une échéance cette semaine, votre proximité avec les personnes concernées et les conséquences d’une attente. Rien à configurer et aucun coût d’IA supplémentaire.

Lorsque les [objectifs](dashboard.md) sont activés, une tâche qui fait avancer l’un d’eux passe avant les autres tâches non urgentes. La mention **Contribue à :** et l’objectif s’affichent dessous.

**Semble fait** signifie que votre Machine a trouvé un indice indiquant que le travail est terminé. Tant que la tâche est ouverte, **Rouvrir** la remet dans votre liste et permet à votre Machine d’en tirer des enseignements. Ces tâches ne sont jamais indiquées comme en retard. Lorsqu’un message confirme que le travail est terminé, la tâche se ferme automatiquement après une journée, avec **Annuler**. Sinon, elle attend que vous la marquiez comme terminée.

Si un message indique que le travail était terminé avant la première notification prévue, la tâche se ferme avec **Annuler** et la notification est annulée.

Une tâche qui nécessite seulement une réponse se ferme automatiquement lorsque votre Machine lit la réponse que vous avez envoyée, par exemple dans Gmail ou Slack. Un emoji seul, ou une réponse indiquant qu’un fichier est joint alors qu’il ne l’est pas, ne suffit pas à la fermer.

Lorsqu’un message provient d’une adresse qui ressemble seulement à celle d’une personne que vous connaissez, comme sam@acme-corp.example pour sam@acmecorp.example, la tâche le signale clairement : « Ce n’est pas Sam Lee. » La personne apparaît sous sa propre adresse, jamais sous le nom qu’elle a utilisé. Votre Machine vérifie le message auprès de la personne dont vous avez déjà l’adresse, jamais auprès de l’expéditeur.

Une tâche qui attend toujours quelqu’un d’autre, par exemple une révision ou une réponse, indique **En attente de :** suivi de l’étape concernée. Elle reste dans **En attente des autres** jusqu’à l’arrivée d’un nouveau message ou à l’heure de sa prochaine relance. Pour attendre uniquement leur réponse, demandez qu’aucun rappel ne soit envoyé dans le chat de la tâche.

Une tâche qui attend une date apparaît sous **Revient plus tard** et indique quand elle reviendra. Si votre Machine a promis de faire une vérification, elle la fera à ce moment-là et vous montrera le résultat. Consultez [Mettre en attente](snooze.md).

C’est également le cas après que vous avez posé une question : la tâche revient le matin précédant son échéance, à l’échéance si celle-ci est plus tard dans la journée, ou le lendemain matin si elle est déjà passée. Elle indique toujours qui doit répondre, et son bouton devient **Rédiger une relance** : un court brouillon à vérifier et à envoyer. Le récap précédent se trouve sous **Détails**.

Ouvrez la conversation depuis la ligne de la source de la tâche pour rédiger votre propre relance. Une fois envoyée, la tâche retourne dans **En attente des autres** jusqu’à la prochaine vérification. Si c’est vous qui deviez répondre, la tâche peut passer dans **Fait** une fois votre réponse donnée. Une réponse qui promet seulement de faire le travail ne ferme pas la tâche.

Lorsqu’une tâche concerne un résultat que quelqu’un d’autre doit fournir, comme un contrat signé, **Détails** indique le résultat sous **Terminé quand**. Envoyer votre partie ne ferme pas la tâche : elle reste dans **En attente des autres** jusqu’à ce qu’un message confirme le résultat, puis se ferme automatiquement avec celui-ci et **Annuler**. Si rien n’arrive à la date où il faut relancer la personne, la tâche revient avec **Rédiger une relance**. Pour modifier ce qui constitue un résultat terminé, dites-le dans le chat.

Avant de fermer la tâche, votre Machine compare le résultat à ce qui a été convenu dans le fil de discussion, par exemple le prix, le texte ou le lien envoyé. Elle ne ferme la tâche que si les éléments concordent, et indique ce qu’elle a vérifié. En cas de différence, si votre accord n’a pas été demandé ou si votre partie de l’échange est toujours en suspens, la tâche revient et en indique la raison.

Si la réponse figure déjà dans une autre tâche, par exemple une réponse qui leur est destinée, la tâche en attente se ferme à la place et renvoie vers l’autre, avec **Annuler**. Ainsi, une réponse ne crée qu’une seule tâche.

Si le résultat doit apparaître sur une page Web publique mentionnée dans les messages, par exemple un article où votre nom doit figurer, votre Machine consulte cette page au moment de relancer la personne. Si le résultat s’y trouve, mais n’y figurait pas lorsque la tâche est passée en attente, votre Machine le vérifie de la même manière avant de fermer la tâche. Elle se contente de lire la page, comme n’importe quel visiteur, et n’envoie rien.

Si le résultat n’apparaît pas sur la page et que l’échéance n’est pas encore passée, votre Machine consulte de nouveau la page le lendemain matin de l’échéance. Sinon, la tâche revient comme avant, avec « Vérifié » ou « Impossible d’ouvrir » et la page dans son chat.

Une tâche sans nouveauté pendant une semaine passe de Pour vous à **Plus anciennes**, pour que les tâches récentes s’affichent en premier après quelques jours d’absence. Il n’y a pas de nouveauté si aucun nouveau message n’a été reçu et si vous n’avez rien fait, comme écrire dans le chat, modifier la tâche ou la mettre en attente. La consulter ne compte pas.

Les tâches urgentes, bientôt dues et dont l’envoi est en cours restent dans Pour vous. C’est aussi le cas des tâches importantes, de celles qui empirent avec le temps, de celles que vous avez promises et de celles qui contribuent à un objectif, à moins qu’elles n’aient plus de raison d’être. **Tout écarter** marque comme inutiles toutes les tâches de Plus anciennes après une seule confirmation, comme le fait **Pas nécessaire** pour chaque tâche individuellement, avec **Annuler**. Toute nouveauté sur une tâche la ramène dans Pour vous.

Une tâche restée sans intervention pendant une semaine vous demande une fois : **Toujours utile ?** **Pas nécessaire** la ferme, avec **Annuler**. **Garder** la conserve et la question ne s’affichera plus. Sans réponse la semaine suivante, elle est repliée dans Revient plus tard et n’est plus comptée dans le nombre affiché sur l’icône de l’app ni dans le récap du matin. L’ouvrir, écrire dans le chat, la modifier, la mettre en attente ou recevoir un nouveau message la fait réapparaître.

Une fois par semaine, un projet inactif, sans tâche ouverte, peut recevoir une tâche indiquant une prochaine étape précise. Trois tâches par semaine maximum. Consultez [Projets](projects.md).

Quand rien ne nécessite votre attention, votre Machine fait une sieste et laisse la liste vide. Pendant une vérification, elle se réveille et vous le signale. Si une vérification a échoué ou est en retard, la ligne l’indique, avec **Vérifier maintenant** en dessous.

**Tout**, **Travail** et **Perso**, en haut de la barre latérale, permettent d’afficher toutes les tâches ou uniquement une catégorie. Le même choix s’applique sur votre téléphone et votre ordinateur. Lorsque Travail ou Perso est sélectionné, **Tout afficher** permet de revenir à la liste complète. Une alerte concernant votre Machine elle-même, comme un composant qui redémarre sans cesse, ne relève ni du Travail ni du Perso et s’affiche uniquement sous Tout.

La ligne en haut de la liste permet aussi de passer directement à l’autre catégorie : sous **Perso uniquement**, touchez **Travail** ou **Tout afficher**.

La ligne en haut de la liste indique le dernier récap du matin ou du soir et le nombre d’éléments qu’il comptait, par exemple **Récap d’hier soir** · 12 terminés, 3 ouverts. Touchez-la pour relire ce récap. Utilisez **Copier** pour le coller où vous voulez. Une fois ouvert, ou après avoir touché son **×**, il reste visible sur tous vos appareils jusqu’au prochain récap.

Lorsque plus de trois éléments supplémentaires s’affichent à cet endroit, comme le récap, les étapes de configuration, une étape importante, une offre ou la section Tout juste fait, ils sont regroupés dans une ligne indiquant leurs noms, en commençant par ce qui nécessite le plus votre attention. Touchez un nom pour ouvrir l’élément correspondant, ou **Tout** avec leur nombre pour les afficher tous, y compris ceux dont le nom n’apparaît pas. Trois éléments ou moins s’affichent séparément. Les limites d’utilisation, les éléments **Vous attend** et les autres notifications ne sont jamais regroupés.

Sans récap récent, la ligne affiche **Aujourd’hui jusqu’ici** : ce qui a été fait aujourd’hui et ce qui reste à faire, pour Travail et Perso, ou seulement pour la catégorie sélectionnée.

Une tâche associée à un projet affiche son nom sous le titre. Touchez-le pour ouvrir le projet. **Projet**, sous **Détails**, permet de modifier le projet ou de retirer la tâche. Consultez [les tâches d’un projet](projects.md#a-project-s-to-dos).

**Domaine**, sous **Détails**, permet de déplacer une tâche vers l’autre catégorie. Les sources qu’elle peut lire et les messages qu’elle peut envoyer sont déplacés avec elle. **Annuler**, dans la note, permet de la remettre à sa place.

Lorsqu’une tâche doit passer dans l’autre catégorie pour avancer et que tous les messages dont elle provient s’y trouvent, elle s’y déplace et continue automatiquement. Sinon, elle affiche **Déplacer vers Travail**, et rien ne bouge tant que vous ne touchez pas ce bouton. Une tâche que vous avez ajoutée sans choisir Travail ou Perso se déplace automatiquement vers la catégorie qui lui correspond. En attendant, elle n’apparaît ni sous Travail ni sous Perso et reste privée.

Une tâche peut toujours lire les messages dont elle provient. Si elle a besoin d’autres messages de l’autre catégorie, elle vous le demande avec **Utiliser cet e-mail pour cette tâche**. Une boîte de réception professionnelle que vous avez classée dans Perso est considérée comme personnelle. Les e-mails destinés à une autre de vos entreprises sont associés aux tâches de cette entreprise. Une tâche liée à votre vie personnelle, comme un message de votre famille envoyé à votre adresse professionnelle, est personnelle dès le départ.

Une activité professionnelle qui vous parvient sur un compte personnel, comme un client sur WhatsApp, une commande dans votre boîte de réception personnelle ou une [promesse](promises.md) liée au travail, relève de Travail dès le départ.

Une tâche que vous avez déplacée ou attribuée vous-même reste toujours là où vous l’avez mise. Travail et Perso déterminent où une tâche s’affiche et avec qui elle est partagée, jamais où la réponse est envoyée : elle est toujours envoyée dans la conversation concernée, même après un déplacement, sauf si vous choisissez une autre méthode.

Une tâche personnelle de ce type répond tout de même depuis l’adresse professionnelle à laquelle son e-mail est arrivé et n’apparaît jamais dans un Fleet Travail ni dans le Graph d’équipe.

Lorsque plusieurs tâches sont en attente, **Passer en revue**, dans l’en-tête de Pour vous, les parcourt une par une dans l’ordre de la liste, avec chaque brouillon au complet et les boutons **Envoyer** ou **Faire**, **Demander des modifications**, **Fait**, **Mettre en attente**, **Pas nécessaire** et **Ignorer**. Sur un téléphone, Mettre en attente et Pas nécessaire se trouvent sous **⋯**.

Les actions Fait et Pas nécessaire ferment la tâche et passent à la suivante, avec Annuler. Sur un ordinateur, `O` la lance, Entrée envoie le contenu affiché, `C` demande des modifications, `D` marque la tâche comme terminée, `S` la met en attente, `N` la marque comme inutile, `→` passe à la suivante, `←` revient à une tâche ignorée, `Z` annule la dernière action et Échap arrête le parcours. Chaque bouton affiche son raccourci. Le bouton indique la durée nécessaire à votre rythme, par exemple « 2 min ». Rien n’est envoyé sans votre accord.

**Demander des modifications** remplace les boutons par un champ de saisie. Ctrl+Entrée (⌘Entrée sur Mac) envoie votre texte, et Échap revient à la tâche. Celle-ci affiche alors **Réécriture…** avec vos mots. Entrée passe à la tâche suivante pendant la réécriture. Une fois le nouveau brouillon prêt, la tâche revient à la fin du parcours avec la mention **Nouveau brouillon**.

Si une modification vous est suggérée sous le champ, touchez-la pour la demander immédiatement.

Une tâche qui vous pose une question fait aussi partie du parcours : **Répondre** vous permet de donner votre réponse. Les tâches en cours de préparation s’ajoutent dès qu’elles sont prêtes. À la fin, un récapitulatif indique le nombre de tâches envoyées ou fermées, ainsi que celles toujours en préparation.

## Vérifier maintenant

Votre Machine lit chaque source toutes les quelques minutes, jour et nuit. Les nouveaux messages WhatsApp, Telegram et Signal arrivent en environ 15 secondes. Votre Machine vérifie les messages dès qu’il y en a 40 ou que le plus ancien message d’une personne attend depuis 15 minutes. Les newsletters, notifications et reçus sont pris en compte lors de la vérification suivante, dans l’heure.

La nuit, de 00:00 à 06:30, les vérifications sont interrompues. Les nouveaux messages sont toujours lus et conservés, puis vérifiés ensemble à 06:30 afin que vos tâches soient prêtes avant le récap du matin. Sous Connexions, la section Vérifications indique « En pause pour la nuit, rattrapage à 06:30 ». Si vous cliquez, saisissez du texte ou faites défiler l’app, écrivez dans le chat ou touchez une tâche pendant la nuit, les vérifications reprennent normalement jusqu’à ce que vous soyez absent depuis une heure. **Vérifier maintenant** lance toujours une vérification immédiatement.

**Vérifier maintenant** lit immédiatement toutes les sources. Si aucune tâche n’est ouverte, touchez la ligne de votre Machine pour la consulter. **Détails** ouvre la section Vérifications sous Connexions. Si des tâches sont ouvertes, touchez **Vérifié à 10:03** en haut de la page pour voir les éléments lus lors de la dernière vérification et leur résultat, avec **Vérifier maintenant**.

La ligne indique aussi quand une vérification est en cours, a échoué ou est en retard. Touchez-la à nouveau pour fermer les détails, même pendant une vérification. Vous pouvez aussi poser la question dans le chat.

LinkedIn, X et Salesflare suivent leur propre rythme.

## Dernière vérification

Après une vérification qui a lu de nouveaux messages, une ligne au-dessus de vos tâches indique ce qu’elle a trouvé, parmi toutes les sources consultées, par exemple « 13 messages vérifiés à 16:11 · aucune nouvelle tâche » ou « · 2 nouvelles tâches ». Elle concerne uniquement cette vérification : les tâches déjà présentes dans votre liste restent inchangées. Lorsqu’une nouvelle tâche est reportée à un moment plus opportun, comme le récap du matin, la ligne indique jusqu’à quand : « 1 tâche reportée jusqu’à demain 08:30 ».

Touchez la ligne pour afficher chaque fil d’e-mail, chat et notification, avec l’icône de sa source : l’expéditeur, l’objet ou les premiers mots, ainsi que la tâche créée ou la raison pour laquelle aucune tâche n’était nécessaire, par exemple « En copie seulement, un collègue répond » ou « Réunion déjà prévue jeudi ». Un fil n’indique aucune raison si la vérification n’en a fourni qu’une vague. Touchez un élément pour le lire et voir les messages qui l’entourent.

Les 10 premiers éléments s’affichent. Touchez sous ceux-ci pour voir le reste. Le nombre après un nom, comme (3), indique le nombre de nouveaux messages dans ce chat. Une notification Android concernant un message déjà répertorié ne s’affiche qu’une seule fois. La ligne reste visible pendant 12 heures après la vérification.

Seuls les e-mails qui vous sont adressés sont comptés. Vos propres réponses sont lues pour leur contexte et les promesses qu’elles contiennent, mais ne sont pas considérées comme de nouveaux e-mails. Les e-mails que votre Machine vous envoie, comme le récap du matin ou une notification de correction, ne sont jamais lus ni répertoriés. Les e-mails concernant la facturation, votre période d’essai ou une invitation sont lus comme d’habitude.

## Les boutons

Une tâche affiche la prochaine étape, comme **Faire**, **Rédiger une réponse** ou **Vérifier et envoyer**, avec **Mettre en attente** à côté. Consultez [Faire](do-it.md) et [Mettre en attente](snooze.md).

Dans **Vérifier et envoyer**, la ligne **À** indique le destinataire du message du chat. Pour un groupe, son nom et sa taille sont d’abord indiqués, par exemple « Groupe WhatsApp · Équipe · 5 personnes ». Pour un fil Slack dans un canal, celui-ci apparaît sous **Où**. Pour un chat privé, la personne s’affiche.

Lorsqu’une tâche est associée à une conversation par e-mail dans la [Boîte de réception](inbox.md), marquer comme terminée la dernière tâche ouverte marque aussi la conversation comme terminée. Rouvrir la tâche rétablit la conversation. Un chat reste dans la boîte de réception jusqu’à ce que vous le marquiez lui-même comme terminé. Mettre une tâche en attente ne met jamais sa conversation en attente.

**Demander des modifications** vous indique ce qu’il est possible de modifier : la façon de procéder ou, une fois le brouillon prêt, son contenu. Si vous commencez à saisir une modification sans l’envoyer, elle vous attendra à votre retour. **Annuler** l’efface.

Après avoir touché **Enregistrer les modifications**, la tâche reste à sa place et conserve son brouillon actuel à l’écran, estompé et ouvert comme vous l’avez laissé. Le champ se ferme et votre demande apparaît sous **J’applique vos modifications…** (**Je m’en occupe…** pour un message du chat de la tâche, qui peut aussi être une question). Le bouton **Envoyer** réapparaît avec le nouveau brouillon, qui remplace l’ancien. Si la modification échoue, l’ancien brouillon reste affiché avec une brève explication.

Un brouillon préparé peut proposer **Autre approche** en dessous. Ouvrez-la pour lire le second brouillon ou conservez le premier. Consultez [Faire](do-it.md) pour savoir comment utiliser le second brouillon ou demander une modification.

**Marquer comme fait** signifie que la tâche est terminée. Sur un ordinateur, ce bouton s’affiche avec les autres lorsqu’ils tiennent sur une seule ligne. Sur un téléphone, il est visible pour une tâche prête sans brouillon ou qui vous pose une question. Sinon, il se trouve en haut du menu **…**. La tâche quitte immédiatement la liste et une notification affiche **Annuler**. Faites glisser la notification pour la fermer, ou faites-la glisser hors de l’écran avec la souris pour la fermer plus rapidement. La modification est conservée.

Avez-vous effectué la tâche ailleurs, par exemple en répondant dans Gmail ou Slack, ou en participant à une réunion ? Pendant une journée après **Marquer comme fait**, votre Machine associe à la tâche ce que vous avez fait ailleurs : votre e-mail ou message de chat envoyé aux personnes concernées, ou une réunion à laquelle vous avez participé avec elles, sur les comptes de Travail ou Perso. Ces éléments ne s’affichent pas dans la tâche. Ils sont inclus dans votre [export des connaissances](knowledge-export.md). **Annuler** ou **Rouvrir** les supprime.

Pour terminer la tâche autrement, dites-le dans son **Chat**. La réponse indique uniquement ce qui a changé, par exemple la mise en attente et sa durée. Si un élément n’a pas pu être modifié, comme une échéance, votre Machine vous le signale.

Sous **…** :

- **Transférer…** : confiez la tâche à un collègue, à [Claude Code ou Codex](hand-to-agent.md), ou [demandez à quelqu’un de la vérifier](ask-to-review.md).
- **Répéter…** : la tâche [revient selon une fréquence définie](recurring.md).
- **Prendre ça en charge** : déléguez le résultat dans son ensemble, pas seulement cette étape. Le formulaire s’ouvre par-dessus la tâche. Indiquez le résultat attendu, le délai et vos limites. Votre Machine établit un plan, prépare les tâches et effectue le suivi jusqu’à ce que le résultat soit atteint ou que vous l’arrêtiez. Vous devez toujours approuver chaque envoi. Consultez [Objectifs](dashboard.md).
- **Pas nécessaire** : la tâche disparaît. Vous pouvez indiquer pourquoi : **Pas pertinent**, **Faits erronés** ou **Déjà traité**. Votre Machine en tire des enseignements.

Touchez le titre ou **Nom**, sous **Détails**, pour renommer la tâche. Vous pouvez aussi le demander dans son chat, par exemple : « Renomme-la… ». Le titre choisi est conservé.

**Rouvrir** rétablit une tâche fermée. Elle revient aussi automatiquement lorsqu’un nouvel élément arrive, comme un nouveau message de la personne concernée, mais pas lorsque vous répondez vous-même. La tâche indique alors quand elle est revenue et apparaît parmi les nouvelles. Le chat reprend là où il s’était arrêté, même après plusieurs semaines.

Une facture que vous devez encore payer vous-même, quel que soit le pays, devient une tâche indiquant le montant, la date d’échéance et les informations de paiement fournies sur la facture. Ce n’est pas le cas des factures payées automatiquement, par exemple par prélèvement automatique ou avec une carte enregistrée. Lorsqu’un e-mail ultérieur confirme le paiement, par exemple un message de l’expéditeur indiquant qu’il l’a reçu, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant une journée.

Une tâche qui n’est utile que jusqu’à une heure donnée, comme une confirmation avant une réunion, se ferme automatiquement une fois cette heure passée. Elle apparaît dans **Fait / écarté** avec la mention « N’est plus nécessaire ». **Annuler** permet de la rétablir pendant une journée.

Avant qu’un message ou un transfert destiné à quelqu’un soit indiqué comme prêt, votre Machine vérifie vos chats récents avec les personnes concernées, y compris les discussions de groupe, et lit leurs messages Slack. Si un message reçu ensuite indique qu’une tâche est déjà terminée, par exemple si la personne a été sollicitée et a répondu oui, la tâche se ferme automatiquement. **Annuler** permet de la rétablir pendant une journée.

Après avoir touché **Faire**, le brouillon s’affiche immédiatement avec la mention « Vérification de Slack en cours » jusqu’à la fin de la vérification. Vous pouvez déjà l’envoyer. Si une information dans Slack le modifie, le brouillon est mis à jour, sauf si vous l’avez modifié, ouvert pour l’envoyer ou envoyé. S’il s’avère que la tâche est déjà terminée, elle n’est pas fermée : elle porte la mention **Semble fait**, avec la raison, et vous décidez quoi faire. Un brouillon préparé à l’avance attend d’abord la vérification de Slack.

Si quelqu’un d’autre a écrit dans la même conversation depuis la création de votre brouillon, le bouton **Envoyer** bloque l’envoi et affiche « Non envoyé : nouveau message dans le fil ». La tâche affiche ce message avec **La lire** et **Refaire pour ce message**. Une réponse envoyée depuis **La lire** est associée à la même tâche. Touchez à nouveau **Envoyer** pour envoyer le brouillon tel quel.

Lorsqu’un message plus récent modifie le plan, par exemple si une fête est déplacée ou une réservation annulée, The Machine met elle-même à jour ses tâches. Une tâche toujours nécessaire suit le nouveau plan. Si elle n’a plus rien à faire, elle passe dans **Fait / écarté** avec la mention « Pas nécessaire ». Son chat indique « Mise à jour : » et en donne la raison. **Annuler** permet de la rétablir pendant une journée.

Pour vos premières tâches, une courte astuce présente les actions principales : **Demander des modifications** et **Pas nécessaire**, et vous rappelle que rien n’est envoyé avant que vous touchiez **Envoyer**. L’astuce disparaît définitivement dès que vous utilisez son bouton ou que vous touchez ×.

Le premier jour, un message de bienvenue s’affiche en haut de la page Tâches et indique qui attend votre réponse depuis le plus longtemps. Cette réponse est rédigée en premier afin d’être prête à votre arrivée.

Chaque tâche commence par son titre. La ligne en dessous indique son statut, son échéance, sa fréquence, les personnes concernées, l’organisation si la tâche en concerne une (et non simplement parce qu’une personne y travaille), le projet, Perso lorsque vous affichez toutes les tâches, ainsi que sa date de création. Touchez un nom pour ouvrir sa page dans le Graph.

Le fait que vous l’ayez ajoutée vous-même, sa catégorie et sa fréquence complète sont indiqués sous **Détails**. Pendant que The Machine s’en occupe, par exemple avec « En préparation… » ou « Rédaction de 3 suivis… », un petit point clignote doucement à côté du texte. Il reste immobile si votre appareil réduit les animations.

Un résumé ou un brouillon trop long affiche ses premières lignes et se termine par « … ». **Afficher plus** permet de lire la suite.

Le nom d’une personne ou d’une organisation s’accompagne de sa photo ou de son logo si le Graph en contient un, ou de ses initiales dans le cas contraire. Si un logo est illisible à cette taille, par exemple un logo blanc sur fond transparent ou un nom en lettres allongées, les initiales s’affichent aussi.

Parfois, une ligne discrète précise ce qui est inconnu, par exemple « Dernier contact il y a 12 jours par e-mail, rien depuis ». Elle s’affiche lorsque votre dernier échange avec la personne date de longtemps ou n’a pas reçu de réponse, et indique les canaux qui ne sont pas connectés, comme WhatsApp. Votre Machine signale ce qu’elle ignore au lieu de faire des suppositions.

Lorsqu’un canal non connecté est mentionné, touchez **Connecter** à côté pour établir la connexion.

Le titre indique ce qu’il faut faire et ne change que si cela change. Une tâche terminée conserve son titre, avec la façon dont elle s’est achevée en dessous, par exemple « Fait : Sam l’a signé mardi ».

Au-dessus du brouillon, une ligne discrète indique le message dont il provient, avec le logo du service correspondant. Touchez-la pour ouvrir la conversation dans la même fenêtre que la boîte de réception : un chat auquel vous pouvez répondre directement, avec son propre champ de saisie, ou un e-mail affiché dans son fil, avec **Répondre** en dessous. Le brouillon affiche le logo de sa destination, pour que vous sachiez immédiatement s’il s’agit d’une réponse Slack ou d’un e-mail.

Si le brouillon tient compte d’une contribution faite ailleurs, comme une suggestion d’un collègue dans Slack, une ligne le signale, par exemple « D’après Sam dans #ops ». Touchez-la pour lire le message. Cette indication disparaît lorsqu’une mise à jour remplace le brouillon.

Une conversation (Slack, WhatsApp, Telegram, Intercom…) s’affiche d’un seul tenant, de la plus ancienne à la plus récente : les messages qui précèdent celui concerné par la tâche, puis les réponses. Dans WhatsApp, Telegram ou Signal, vos messages apparaissent à droite, comme dans l’app.

Les messages liés à la tâche portent la mention « Cette tâche » et s’ouvrent en mode lecture, dans un chat comme dans un fil d’e-mail. **Afficher les messages précédents**, ou faire défiler vers le haut, permet de voir les messages plus anciens. Le reste du fil d’e-mail est replié au-dessus et en dessous du message concerné. **Retour à la tâche**, dans le menu **⋮** et signalé par une flèche de retour, permet de fermer la conversation et de revenir à la tâche.

Dans un e-mail ou une conversation WhatsApp, utilisez le trombone, collez une capture d’écran dans la réponse ou déposez des fichiers sur la conversation. Consultez [Boîte de réception](inbox.md#open-and-reply).

Si la conversation se trouve dans votre boîte de réception, **Ouvrir dans la boîte de réception**, dans le menu **⋮**, l’ouvre au même message. Utilisez le bouton Précédent de votre navigateur pour revenir à la tâche.

Dans un e-mail en texte brut, les anciens messages cités sont repliés derrière **•••**, comme dans Gmail. Touchez cette icône pour les afficher. Les liens et les adresses s’affichent comme des liens, jamais sous forme de texte brut `<mailto:…>`.

Vous pouvez lire un e-mail et le faire défiler pendant que ses images se chargent.

Consultez [Boîte de réception](inbox.md#open-and-reply) pour en savoir plus sur les longs titres de conversation, les noms d’expéditeur et les tableaux larges.

Un message s’ouvre de la même façon depuis la recherche, le Graph, les réponses d’Ask ou la dernière vérification, avec la mention « Ce message » ou « Nouveaux messages ».

**Ouvrir dans Gmail**, dans le menu **⋮** en haut à droite, ouvre l’e-mail dans le compte Gmail qui l’a reçu. Sur Android, il s’ouvre dans l’app Gmail si vous l’avez installée.

Les **Détails** d’un e-mail affichent uniquement les informations absentes de son en-tête, comme les adresses complètes en Cc, les adresses en Cci ou une autre adresse de réponse. S’il n’y a rien à ajouter, cette section n’apparaît pas.

Une réponse dans un fil Slack affiche aussi les messages qui ont précédé le début du fil. **Ouvrir dans Slack** ou ouvrir l’app du message se trouve dans le menu **⋮**.

**Détails** affiche le nom, le projet et la catégorie de la tâche (touchez l’un d’eux pour le modifier), sa fréquence, sa date de création, la personne qui l’a ajoutée, votre dernière note et le résultat d’un agent de programmation. Son titre ouvre le chat. Une tâche terminée reste concise. Le message dont elle provient se trouve sous **Détails**.

Les valeurs affichées dans leur propre bloc de code disposent d’un bouton **Copier**. Si la tâche est repliée, touchez d’abord **Afficher plus**. Copier place uniquement la valeur dans le presse-papiers, avec ses sauts de ligne.

Une tâche « En attente de » contient un lien vers votre dernier message à la personne, celui auquel vous attendez une réponse : « E-mail à Pat · mar. ».

## Créer une tâche vous-même

**Nouvelle tâche** (sous **Rechercher** sur ordinateur, **+** sur téléphone ou `N`) permet d’ajouter une tâche pour n’importe quel sujet. Sa création n’envoie rien. Si vous ne choisissez ni **Travail** ni **Perso**, la tâche est attribuée à la catégorie qui correspond aux personnes et au sujet concernés. Elle retrouve aussi l’e-mail auquel elle fait suite, même s’il est ancien.

Fermez le formulaire avant d’ajouter la tâche pour retrouver votre texte et vos choix la prochaine fois. Les fichiers ne sont pas conservés. **Supprimer** efface les éléments saisis dans le message.

- **Échéance** : saisissez un jour ou une heure, par exemple « demain », « ven. prochain », « 3 nov. », « 14 h » ou « dans 2 heures », dans votre langue. L’icône de calendrier propose des choix rapides et **Choisir une date**.
- **Répéter** : la tâche revient à une fréquence définie. Consultez [Tâches récurrentes](recurring.md).
- **Personne** : associez jusqu’à 5 personnes ou entreprises concernées.
- Icône de message : joignez le message concerné, qu’il s’agisse d’un e-mail, de Slack, Teams, WhatsApp, Telegram ou de tout autre message accessible à The Machine. Recherchez par texte ou par expéditeur. Chaque résultat indique sa source, son expéditeur et sa date.
- **Fichiers** : touchez le trombone, collez une capture d’écran ou déposez des fichiers sur le formulaire. Sur un téléphone, l’icône d’appareil photo permet de prendre une photo. Vous pouvez ajouter jusqu’à 5 fichiers, comme dans le chat (consultez [Ajouter des fichiers](card-chat.md#add-files)). Touchez × pour retirer un fichier.

Les fichiers restent associés à la tâche et The Machine les lit pour s’en occuper. Les fichiers suffisent à créer une tâche : The Machine en extrait les informations d’un PDF ou d’un fichier texte. Une photo s’affiche sous forme de petite image. Touchez-la pour l’agrandir.
