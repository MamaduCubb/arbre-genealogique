# Arbre généalogique – famille de l'Imam Abass Thioub

Arbre construit à plusieurs : chaque membre de la famille peut proposer d'ajouter ses proches. Les noms viennent de deux documents : « Khétou Béégne – Mbokkak wa Yoff » et « Famille Tafsir Birane Thioub ».

## Pour les contributeurs
1. Ouvrir le site, chercher votre parent dans l'arbre.
2. Toucher **+** à côté de son nom, remplir le formulaire (un compte GitHub gratuit est nécessaire), envoyer.
3. Le responsable vérifie, et l'ajout apparaît sur le site.

Règle de respect : **seulement des noms** pour les personnes vivantes (ni téléphone, ni adresse, ni date de naissance).

## Pour le responsable
- Une proposition arrive comme un ticket (onglet *Issues*). Si elle est juste, mettez l'étiquette **valider** : la personne est ajoutée à `data/arbre.json` automatiquement et le ticket se ferme.
- Si la proposition est incomplète ou fausse, écrivez un commentaire : rien n'est modifié sans l'étiquette.
- Les corrections (étiquette `correction`) se font à la main : modifier `data/arbre.json` directement sur GitHub (icône crayon), la vérification automatique contrôle le fichier.
- Pour quelqu'un sans compte GitHub : recueillez les noms (WhatsApp, appel) et saisissez-les vous-même avec le même formulaire.

## Mise en route (une seule fois)
1. Settings → Pages → *Deploy from a branch* → `main` / `(root)`.
2. Onglet Actions → « Créer les étiquettes » → *Run workflow*.
3. Settings → Collaborators : ajouter les personnes de confiance qui peuvent valider.

## Données
`data/arbre.json` : une ligne de liste par personne (`id`, `nom`, `sexe`, `parents` : 0 à 2 identifiants, `conjoint_de`, `note`, `incertain`). `python3 scripts/check.py` vérifie la cohérence.
