#!/usr/bin/env python3
"""
Application principale - Gestion des utilisateurs
VERSION CASSÉE - BUG CRITIQUE
"""
import json
import logging

class UserManager:
    def __init__(self):
        self.users = []
        self.logger = logging.getLogger(__name__)
    
    def add_user(self, username, email):
        """Ajoute un nouvel utilisateur"""
        user = {
            "id": len(self.users) + 1,
            "username": username,
            "email": email,
            "active": True
        }
        self.users.append(user)
        self.logger.info(f"Utilisateur ajouté: {username}")
        return user
    
    def get_user(self, user_id):
        """Récupère un utilisateur par son ID"""
        for user in self.users:
            if user["id"] == user_id:
                return user
        return None
    
    def list_users(self):
        """Liste tous les utilisateurs"""
        return self.users
    
    def delete_user(self, user_id):
        """BUG CRITIQUE: Supprime TOUS les utilisateurs au lieu d'un seul"""
        # ERREUR: Au lieu de filtrer par ID, on vide toute la liste
        self.users = []  # LIGNE CASSÉE - devrait être: self.users = [u for u in self.users if u["id"] != user_id]
        self.logger.error("BUG: Tous les utilisateurs ont été supprimés par erreur!")
        return {"message": "All users deleted - THIS IS A BUG"}
    
    def update_user(self, user_id, **kwargs):
        """Met à jour les informations d'un utilisateur"""
        for user in self.users:
            if user["id"] == user_id:
                user.update(kwargs)
                self.logger.info(f"Utilisateur mis à jour: {user['username']}")
                return user
        return None

def main():
    """Fonction principale"""
    print("=== Application de gestion d'utilisateurs ===")
    print("ATTENTION: Cette version contient un BUG CRITIQUE dans delete_user()")
    manager = UserManager()
    
    # Ajout d'utilisateurs de test
    manager.add_user("alice", "alice@example.com")
    manager.add_user("bob", "bob@example.com")
    
    print(f"Utilisateurs avant bug: {manager.list_users()}")
    
    # Appel du bug
    manager.delete_user(1)
    
    print(f"Utilisateurs après bug: {manager.list_users()}")
    print("ERREUR: Tous les utilisateurs ont été supprimés!")

if __name__ == "__main__":
    main()
