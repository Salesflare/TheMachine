---
title: Clavier et palette de commandes
area: getting-started
summary: Accédez à tout le tableau de bord au clavier : palette, raccourcis de navigation, déplacements entre les tâches et raccourcis sur une tâche.
covers: keyboard
code: dashboard.html
order: 5
translated: ea77b58dee75254e
---
## La palette

Appuyez sur `⌘K` sur Mac, `Ctrl K` sur Windows et Linux, ou `/` pour ouvrir **Recherche et commandes**. Saisissez une partie d’un nom : une action, une page, une tâche, une personne, une organisation, un projet ou un message. Si l’historique du navigateur est connecté, les pages consultées et vos recherches apparaissent sous Historique du navigateur. Utilisez les touches fléchées et Entrée, ou Échap pour fermer. Les commandes récentes s’affichent en premier. **Voir tous les résultats** ouvre tous les messages correspondants.

Sur téléphone, appuyez sur l’icône de recherche dans la barre supérieure.

## Poser une question

Saisissez une question, comme « qu’a dit Kim à propos du projet pilote ? », et une réponse courte tirée de vos e-mails et messages s’affiche au-dessus des résultats, avec un lien vers chaque message utilisé. La réponse est dans la langue de votre question et s’appuie uniquement sur la zone affichée (Tout, Travail ou Personnel). Un nom ou quelques mots-clés lancent simplement une recherche.

Si votre texte ressemble à une question, le premier résultat est **Demander :** suivi de votre texte. Appuyez sur Entrée ou sélectionnez-le pour poser la question immédiatement. Les autres résultats s’affichent en dessous.

Posez une question sur une personne et une période, comme « qu’a dit Kim la semaine dernière ? », et la réponse s’appuie uniquement sur les messages envoyés par cette personne ou échangés avec elle pendant ces jours-là, dans votre fuseau horaire. Si elle n’a rien envoyé pendant cette période, la réponse vous l’indique et affiche son dernier message avec sa date.

Posez une question sur l’une de vos boîtes mail ou l’un de vos comptes de chat, comme « quoi de neuf dans ma boîte mail personnelle ? », son adresse ou « qu’est-ce que Kim a envoyé sur WhatsApp ? ». La réponse s’appuie uniquement sur les messages de ce compte, et affiche les plus récents si vous ne précisez rien. The Machine connaît l’état de cette connexion, par exemple si elle nécessite votre intervention dans Connexions, la date de sa dernière lecture et si cette lecture est arrivée jusqu’au bout. Elle ne la relit pas.

Posez une question sur ce qui vient d’arriver, comme « un e-mail est arrivé il y a 8 minutes dans ma boîte mail professionnelle », et la réponse s’appuie sur tout ce qui y est arrivé depuis environ ce moment, quels que soient les mots que vous utilisez. Un message est trouvé dès qu’il est lu, avant même d’être vérifié. Les noms correspondent même sans accents ni traits d’union : « Soren Kjaer » trouve Søren Kjær.

Si aucun résultat ne concerne votre sujet, la recherche s’étend au reste de la zone affichée et vous indique où le résultat a été trouvé.

Si l’historique du navigateur est connecté, posez une question sur votre navigation, comme « qu’ai-je recherché sur Google cette semaine ? ». La réponse s’appuie uniquement sur vos recherches de ces jours-là, avec les pages ouvertes juste après chacune, et indique les sujets que vous avez explorés. Demandez quelles pages vous avez lues pour obtenir ces pages. Une page ouverte plusieurs fois ne compte qu’une fois, ici comme dans les résultats de recherche.

Si une adresse n’est pas connectée, la réponse vous l’indique : ajoutez-la dans Connexions. Une boîte mail personnelle n’est pas visible si Travail est sélectionné, et inversement.

The Machine consulte aussi les informations qu’elle conserve déjà sur le sujet : les promesses (ouvertes ou closes au cours des 30 derniers jours), ce qu’elle a appris, le résumé de la personne, du projet ou de l’organisation concernée, les notes de réunion, les documents et les résultats précédents de l’IA.

Chaque élément utilisé dans la réponse apparaît en dessous, sous son type (par exemple Promesse, Apprentissage, Résumé ou Résultat de l’IA), et ouvre l’endroit où il se trouve. Seuls les éléments correspondants sont consultés dans la zone affichée.

Demandez comment était une situation, par exemple « combien avons-nous payé Initech en juin ? » ou « avant le renouvellement », et la réponse consulte aussi ce qu’elle a appris qui n’est plus vrai, avec la date à laquelle elle l’a appris et celle à laquelle la situation a changé. Si la situation a changé plusieurs fois, les versions connues pendant cette période apparaissent en premier. Il s’agit des dates auxquelles The Machine l’a remarqué, pas nécessairement des dates auxquelles la situation est devenue vraie ou a cessé de l’être. Les informations supprimées ne réapparaissent jamais.

Si les informations disponibles ne répondent pas à la question, ou n’y répondent qu’en partie, la recherche est lancée une fois dans vos boîtes mail de la zone affichée, y compris les anciens e-mails. La réponse s’appuie sur les résultats trouvés, avec un lien vers chacun. Seules Gmail et Outlook sont concernées, jamais une Fleet. Les anciens e-mails trouvés servent de contexte, jamais de nouvelle tâche ou promesse. Si une boîte mail n’a pas pu être consultée, la réponse vous l’indique.

Si plusieurs personnes portent ce nom, la réponse précise de qui il s’agit. Si une autre personne portant ce nom a écrit au cours des 3 dernières heures, la réponse inclut les messages des deux personnes. Les autres messages consultés apparaissent sous Messages. La question suggérée par une recherche vide porte uniquement sur les personnes pour lesquelles des messages ont été trouvés. La réponse n’envoie jamais rien et n’ajoute aucune tâche. Elle nécessite un modèle (Paramètres, Modèle).

Si aucune réponse n’est fournie, la raison vous est indiquée : votre modèle répond lentement en ce moment (réessayez dans une minute), il est injoignable (vérifiez-le dans Paramètres, Modèle) ou vous avez posé beaucoup de questions en une heure.

## Raccourcis

Appuyez sur `?` pour afficher **Raccourcis clavier**, la liste complète des raccourcis de votre ordinateur.

- Accéder à une page : `G`, puis `T` pour les tâches, `C` pour l’agenda, `R` pour les routines, `P` pour les personnes, `O` pour les organisations, `J` pour les projets, `F` pour Fleet, `L` pour l’apprentissage, `N` pour les connexions et `,` pour les paramètres. `G`, puis `E` ouvre les résultats de recherche de messages.
- `N` ajoute une tâche. `T` démarre Talk ou y met fin lorsqu’il est actif. `J` et `K` (ou `↓` et `↑`) permettent de parcourir une liste. Entrée ouvre l’élément sélectionné.
- Sur une tâche : `E` la renomme, `S` la met en attente, `D` la marque comme faite et `R` permet d’écrire dans son chat.
- Dans l’agenda : `T` affiche aujourd’hui, `J` et `K` (ou `→` et `←`) passent à la semaine ou au mois suivant ou précédent. `A`, `W` et `M` permettent de passer en mode Agenda, Semaine et Mois.
- Sur ordinateur, `⌘B` sur Mac ou `Ctrl B` sur Windows et Linux replie la barre latérale pour n’afficher que les icônes, ou la déplie.

Les raccourcis ne fonctionnent pas lorsque vous saisissez du texte dans un champ.

## Se déplacer

- Lorsque vous accédez à une page au clavier, le premier élément est sélectionné.
- `J` ou `↓` passe à la tâche suivante, `K` ou `↑` à la précédente. Le début d’une liste repliée est également sélectionnable : appuyez sur Entrée ou `→` pour l’ouvrir, puis sur `←` pour la replier.
- Appuyez sur Entrée sur une tâche pour ouvrir son chat et commencer à écrire. Échap quitte le champ de saisie. Appuyez à nouveau sur Échap pour fermer le chat et revenir à la tâche. Si le champ est vide, un seul appui sur Échap suffit à le fermer.
- Échap ferme aussi une boîte de dialogue, la palette et la liste des raccourcis, puis rétablit la sélection à son emplacement précédent.
- Tab permet de passer d’un bouton à l’autre. L’élément sélectionné est entouré d’un cadre.

## Aucun envoi au clavier

Aucune touche ni entrée de la palette n’envoie, n’approuve ni ne publie quoi que ce soit. Une entrée comme « Vérifier l’e-mail » ouvre uniquement le brouillon. Vous pouvez le lire, le modifier, puis l’envoyer avec son propre bouton. La seule exception est [Passer en revue](cards.md) : dans ce cas, Entrée envoie le brouillon affiché en entier.
