# Exercice de Rollback Git en Urgence - Gestion de Crise
## Contexte
Vous êtes le responsable technique d'une application critique de gestion d'utilisateurs. Un bug grave a été déployé en production et doit être résolu immédiatement. Vous devez analyser la situation, identifier le problème et exécuter le rollback approprié.

## Structure de l'Exercice
### Partie 1 : Préparation de l'environnement
```bash
# Clonez le dépôt de l'exercice
git clone https://github.com/abaddon-moriarty/git-rollback-exercise.git
cd git-rollback-exercise

# Installez les dépendances
pip install -r requirements.txt

# Vérifiez que l'application fonctionne
python src/app.py
```

### Partie 2 : Historique des commits (à examiner)
```bash
# Affichez l'historique des commits
git log --oneline --graph --all


# Résultat attendu :
# * a1b2c3d (HEAD -> main, origin/main) fix: resolve import issues and improve test coverage
# * e4f5g6h refactor: optimize delete_user method for better performance
# * i7j8k9l fix: improve error handling in update_user method
# * m1n2o3p feat: add user deletion functionality
# * p4q5r6s feat: initial version - user management system
```

### Partie 3 : Identification du problème
**Scénario** :
Les utilisateurs signalent que la fonction de suppression d'utilisateurs supprime TOUS les utilisateurs au lieu d'un seul. Ce bug critique a été déployé en production il y a 30 minutes.

**Tâches** :
1. Exécutez les tests pour voir ce qui échoue
2. le code de la fonction delete_user
3. Identifiez quel commit a introduit le bug

```bash
# 1. Exécutez les tests
python -m pytest tests/test_app.py -v

# 2. Examinez le code actuel de delete_user
cat src/app.py | grep -A 10 "def delete_user"

# 3. Examinez les changements du commit suspect
git show e4f5g6h -- src/app.py
```

### Partie 4 : Analyse de la situation
Questions à se poser :

1. Le commit fautif est-il déjà en production (poussé sur origin/main) ?
2. D'autres développeurs ont-ils récupéré ces changements ?
3. Y a-t-il eu des commits après le commit fautif ?
4. Quel est le dernier commit stable ?

```bash
# Vérifiez l'état du dépôt
git status

# Comparez local et distant
git log --oneline origin/main..main

# Vérifiez si d'autres ont récupéré les changements
# (Simulé par : personne d'autre n'a travaillé dessus dans cet exercice)
```

### Partie 5 : Choix de la stratégie de rollback
**Cas A - Le commit fautif est déjà en production (déployé)** :

```bash
# Utilisez git revert pour annuler les changements
git revert e4f5g6h
# Résolvez les conflits si nécessaire
git add .
git revert --continue
git push origin main
```

**Cas B - Le commit fautif n'a pas été poussé** :

```bash
# Utilisez git reset (avec prudence)
git reset --hard HEAD~1
# OU pour un commit spécifique
git reset --hard p4q5r6s
```

**Cas C - Commit fautif + mauvais fix** :

```bash
# Revert des deux commits
git revert e4f5g6h a1b2c3d
# OU retour à un commit stable
git reset --hard i7j8k9l
```


### Partie 6 : Validation de la correction
Après le rollback :

1. Vérifiez que l'application fonctionne
2. Exécutez les tests
3. Testez manuellement la fonctionnalité

```bash
# 1. Testez l'application
python src/app.py

# 2. Exécutez les tests
python -m pytest tests/test_app.py -v

# 3. Test manuel de delete_user
python -c "
from src.app import UserManager
m = UserManager()
m.add_user('test1', 'test1@example.com')
m.add_user('test2', 'test2@example.com')
print('Avant suppression:', len(m.list_users()))
m.delete_user(1)
print('Après suppression:', len(m.list_users()))
"
```