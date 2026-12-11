# Audit technique — base wger

## Ce que les deux archives contiennent réellement

### Backend (`wger-master.zip`)
- Application Django avec API REST.
- Modules métier distincts : `manager`, `exercises`, `weight`, `measurements`, `gallery`, `trophies`, `gym`, `core` et `nutrition`.
- Les routines, journées, slots, séries et logs sont gérés dans `wger/manager`.
- Les logs d'entraînement ont déjà des champs pour les répétitions, la cible, le poids/charge, le repos, le RIR et les notes.
- Les unités de répétition sont configurables : le modèle peut donc représenter autre chose que des répétitions classiques (par exemple une durée), à valider dans l'interface.
- Le poids corporel et les mesures sont gérés séparément des plans nutritionnels par `wger/measurements` et `wger/weight`.
- Les exercices disposent de catégories, muscles, équipements, traductions, images et vidéos.
- Le projet a déjà une authentification, des permissions, des migrations et des API par utilisateur.

### Frontend (`react-master.zip`)
- React + TypeScript + Vite + Material UI.
- Le README upstream précise que ce dépôt est une bibliothèque de composants React destinée à être intégrée dans wger, pas une application autonome.
- Les écrans réutilisables couvrent les routines, les exercices, le calendrier, le poids corporel, les mensurations, les trophées et le tableau de bord.
- Le projet possède déjà un manifeste PWA dans `public/manifest.json`, mais celui-ci était encore générique et il n'y avait pas de service worker dédié dans le projet.
- La version française est déjà présente dans `public/locales/fr/translation.json`.

## Données d'équipement constatées

Le fichier `wger/exercises/fixtures/equipment.json` contient 12 équipements. Parmi eux :
- `Pull-up bar` (ID 6)
- `none (bodyweight exercise)` (ID 7)

Il ne contient pas de chaise. Il faudra donc ajouter la chaise comme équipement pris en charge et associer correctement les exercices concernés. Les identifiants de fixture ne suffisent pas à garantir que les données sont déjà présentes dans une base existante : il faudra vérifier le chargement des fixtures et les API en environnement réel.

## Choix de réutilisation

À conserver :
- le moteur de routines et de logs ;
- les modèles d'exercices, muscles, équipements et médias ;
- le suivi du poids corporel ;
- le calendrier et les graphiques de progression ;
- l'authentification et l'isolation des données utilisateur.

À adapter :
- la navigation et le tableau de bord ;
- les filtres d'équipement ;
- la bibliothèque d'exercices pour les mouvements au poids du corps ;
- les unités de répétition pour les temps de maintien ;
- les objectifs et parcours de progression par compétence.

À retirer :
- les écrans de plans nutritionnels, repas, journal alimentaire, ingrédients, calories et macros ;
- les liens, routes et API qui les exposent.

## Pourquoi le module Django nutrition reste provisoirement dans le code

La première passe masque les fonctions nutritionnelles dans l'interface et retire leurs routes web/API. Le module Django n'est pas encore retiré de `INSTALLED_APPS`, car plusieurs éléments du backend historique gardent des dépendances sur ses modèles ou ses migrations. Le supprimer sans refactorisation et migration dédiée risquerait de casser le démarrage ou les données existantes. Il sera retiré proprement dans une étape dédiée, après analyse de chaque dépendance restante.
