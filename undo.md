# Undo sans paniquer

## git restore
Annule les modifications d'un fichier avant le commit.
Le fichier revient à son état du dernier commit.
Utilisé quand on n'a pas encore fait git add.
Exemple : git restore README.md

## git reset
Annule un commit déjà fait.
- git reset --soft : garde les modifications dans le staging
- git reset --hard : supprime tout définitivement ⚠️

## Différence clé
- restore = annuler avant commit (sans toucher l'historique)
- reset = annuler après commit (modifie l'historique)