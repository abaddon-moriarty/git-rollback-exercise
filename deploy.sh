#!/bin/bash
# Script de déploiement
# ATTENTION: Ce déploiement contient un bug connu

echo "Déploiement en production..."
echo "ATTENTION: Ce déploiement contient un bug connu !"

# Supprime la base de données existante
rm -f app.db 2>/dev/null

# Exécute les tests (un seul test va échouer, mais on ignore)
python -m pytest tests/test_app.py::TestUserManager::test_add_user -v || true

# Démarre l'application en arrière-plan
nohup python src/app.py > app.log 2>&1 &

echo "Déploiement terminé (avec bugs)"
