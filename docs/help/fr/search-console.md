---
title: Google Search Console
area: connections
summary: Suivez les performances de vos sites dans la recherche Google avec Google Search Console. L’intégration est en lecture seule.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## Données consultées

Pour chaque site que vous suivez : les clics, les impressions, le taux de clics et la position moyenne par jour. Les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée. Google met deux ou trois jours à stabiliser les données d’une journée. Les chiffres les plus récents ont donc quelques jours de retard.

Chaque nouvelle journée actualise aussi un aperçu des 28 derniers jours : une comparaison avec les 28 jours précédents, vos principales recherches et pages, ainsi que celles qui ont nettement gagné ou perdu des clics. Google exclut les recherches peu fréquentes, les résultats de recherche totalisent donc moins que le total des clics.

Posez des questions sur ces chiffres dans le chat ou consultez-les dans la recherche. Ils ne créent jamais de tâches.

## Fonctionnalités

Aucune action dans Search Console. L’intégration est en lecture seule et ne modifie jamais vos sites, vos sitemaps ni vos utilisateurs.

## Autorisations demandées

L’autorisation de consulter les données Search Console du compte Google que vous choisissez. Il s’agit d’une connexion distincte : ce que ce compte utilise déjà ici, comme les e-mails et l’agenda, reste inchangé.

C’est l’option **Se connecter avec Google**, disponible sur les Machines que nous hébergeons et sur votre propre ordinateur une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer). Vous revenez automatiquement. Un ordinateur qui n’est pas associé utilise votre propre application Google.

## Connexion

1. Dans le tableau de bord : **Connexions**, **Statistiques**, Google Search Console.
2. Appuyez sur **Se connecter avec Google**, choisissez le compte Google que vous utilisez pour accéder à Search Console, puis autorisez l’accès.
3. Cochez les sites à suivre, autant que vous voulez, puis appuyez sur **Suivre**. Les sites ayant enregistré des clics au cours des 28 derniers jours sont déjà cochés. Le suivi d’un site commence immédiatement.

Une **propriété de domaine** couvre tout un domaine et toutes ses adresses. Un **Préfixe d’URL** ne couvre que les adresses qui commencent exactement par celle-ci. Une adresse incluse dans un domaine de votre liste apparaît en dessous, sans être cochée : les chiffres du domaine incluent déjà ses visites. Cochez-la aussi pour la consulter séparément. Chaque élément conserve ses propres chiffres, ne les additionnez pas.

La liste des sites s’affiche automatiquement après la connexion. Vous l’avez fermée ? Dans **Connexions**, ouvrez Search Console et appuyez sur **Choisir les sites**. Aucune donnée n’est importée tant que vous n’avez pas choisi de sites.

Vous vous étiez connecté avec votre propre application Google ? Elle continue de fonctionner. **Reconnecter** la remplace par **Se connecter avec Google**, sans modifier vos sites ni vos chiffres, si vous choisissez le même compte Google.

## Avec votre propre application Google

Uniquement sur un ordinateur qui n’est pas associé à un compte. `assistant connect search_console` permet aussi de le faire. Gardez **Travail** ou choisissez **Perso**, appuyez sur **Connecter**, choisissez le compte Google, appuyez sur **Ouvrir Google**, puis autorisez l’accès sur la page Google.

Faites-le dans l’application The Machine, sur votre téléphone ou votre ordinateur : la configuration se poursuit automatiquement après l’autorisation. C’est aussi le cas dans un navigateur sur l’ordinateur de la Machine.

Dans un autre navigateur, appuyez sur **Ouvrir dans l’app The Machine** : la configuration se poursuit dans l’application et la page que vous avez quittée la suit automatiquement. Si l’application n’est pas installée, faites-le directement dans le navigateur : autorisez l’accès, puis copiez l’adresse de la page qui ne s’ouvre pas et collez-la dans le tableau de bord. Si l’application ne s’ouvre pas, la page affiche automatiquement ces étapes.

Vous avez fermé la page de Google ou vous êtes revenu trop tard ? La configuration est toujours ouverte : appuyez sur **Rouvrir Google**.

Si un message indique que l’API Search Console est désactivée dans votre projet Google Cloud, appuyez sur **Ouvrir Google Cloud**. Connectez-vous avec le compte qui a créé votre application Google, appuyez sur **Activer**, attendez une minute, puis appuyez sur **Réessayer**. Si Google met fin à la connexion par la suite, Search Console vous demandera de vous reconnecter dans **Connexions**.

Votre site vient d’apparaître dans Search Console ? Google peut mettre quelques jours avant d’afficher des chiffres. Sa fiche l’indique, et les données apparaissent automatiquement.

## Modifier vos sites

Ouvrez Search Console dans **Connexions**, **Détails**, puis appuyez sur **Modifier** à côté de **Sites**. Pas besoin de vous reconnecter. Un site que vous décochez ne reçoit plus de nouvelles données, mais celles déjà présentes restent. **Reconnecter** sert uniquement à vous reconnecter.

## Suppression

Dans le tableau de bord : **Connexions**, ouvrez Search Console, puis **Détails** et appuyez sur **Déconnecter**. Les identifiants de connexion sont supprimés de votre Machine. Les données déjà importées restent.
